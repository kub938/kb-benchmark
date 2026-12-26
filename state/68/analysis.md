## 문제

태그(`tags`)를 포함해 파이프라인을 읽으면 태스크 수만큼 태그 조회 쿼리(`tag_usage` SELECT)가 따로 실행된다. 태스크가 아주 많은 파이프라인(예: 50,000개)은 읽기와 서비스 삭제가 매우 느리다. 기대 동작은 테이블 컬럼처럼 모든 태스크의 태그를 한 번(또는 청크 단위)의 조회로 읽고, 태그를 요청하지 않으면 조회하지 않는 것이다.

## 문제 원인

원인은 `PipelineRepository.getTaskTags` 하나이고, 이 함수가 두 읽기 경로에서 모두 불린다.

1. `PipelineRepository.java:836-842` 의 `getTaskTags(boolean setTags, List<Task> tasks)` 가 태스크마다 반복문 안에서 `getTags(t.getFullyQualifiedName())` 를 부른다 (`:839`). 이 호출은 `EntityRepository.getTags(String fqn)` (`EntityRepository.java:9195-9213`) → `tagUsageDAO().getTags(fqn)` (`ClassificationTagDAOs.java:303-307`) → `getTagsInternal` (`:331-335`, `WHERE targetFQNHash = :targetFQNHash`) 로 이어져 **태스크 1개당 SELECT 1회**다. `setTags` 가 false 이면 조회하지 않으므로 "태그를 요청하지 않으면 조회하지 않음" 은 지금도 지켜진다.
2. 단건 읽기 경로: `setFields` (`PipelineRepository.java:138-152`) 가 `getTaskTags(fields.contains(FIELD_TAGS), pipeline.getTasks())` 를 부른다 (`:140`).
3. 목록·일괄 읽기 경로: `setFieldsInBulk` (`:154-166`) → `fetchAndSetPipelineSpecificFields` (`:168-184`) → `fetchAndSetTaskFieldsInBulk` (`:186-214`). 여기서 파이프라인 자체의 태그는 `batchFetchTags` 로 한 번에 읽지만 (`:192-200`), 태스크 태그는 `:209` 에서 다시 `getTaskTags` 를 부른다. 주석(`:207`)도 "tasks don't have bulk fetching pattern" 이라고 적고 있다 → 일괄 경로라도 태스크 수만큼 쿼리가 나간다.
4. 비교 대상(테이블 컬럼): `Entity.populateEntityFieldTags` (`Entity.java:1026-1054`)는 `repository.getTagsByPrefix(fqnPrefix, "%")` 로 접두사에 속한 모든 태그를 한 번에 읽고, 파생 태그도 한 번에 미리 읽은 뒤(`:1041-1046`) 필드마다 메모리에서 `setFieldTags` (`:1076-1086`)로 채운다.
5. 삭제가 느린 이유는 `deleteChildren` (`EntityRepository.java:6747-6777`) 쪽 읽기 경로 때문일 수 있으나, 삭제 중 파이프라인을 태그 포함으로 읽는 정확한 호출 경로는 확인하지 못했다 (추정). 이슈는 같은 `getTaskTags` 가 원인이라고 전제한다.

`getTaskTags` 의 조건(`t.getTags() == null || t.getTags().isEmpty()`) 때문에, 이미 태그가 채워진 태스크는 조회하지 않는다. 이 동작은 일괄 조회로 바꿔도 유지해야 한다 ("각 태스크에 붙는 태그는 지금과 같아야 함").

## 결과

태스크가 N개인 파이프라인을 태그 포함으로 읽으면 DB 왕복이 N회 늘어나, N=50,000 이면 MySQL 에서 서비스 삭제가 2분 넘게 끝나지 않는다. 데이터는 틀리지 않고 성능만 나빠진다.

## 모듈 관계

- PipelineResource → PipelineRepository: 파이프라인 조회·목록 API 가 저장소의 `setFields`/`setFieldsInBulk` 를 거쳐 호출 (추정, 이번에 파일을 읽지 않음)
- PipelineRepository.setFields → PipelineRepository.getTaskTags: 단건 읽기에서 태스크 태그 채움 [이슈 지점]
- PipelineRepository.setFieldsInBulk → fetchAndSetPipelineSpecificFields → fetchAndSetTaskFieldsInBulk → getTaskTags: 일괄 읽기에서 태스크마다 호출 [이슈 지점]
- PipelineRepository.getTaskTags → EntityRepository.getTags(String): 태스크 FQN 하나당 태그 조회
- EntityRepository.getTags(String) → ClassificationTagDAOs.TagUsageDAO.getTags → getTagsInternal: `tag_usage` 에서 `targetFQNHash` 하나로 SELECT
- PipelineRepository.fetchAndSetTaskFieldsInBulk → EntityRepository.batchFetchTags → TagUsageDAO.getTagsInternalBatch: 파이프라인 자체 태그는 이미 일괄 조회 (재사용할 패턴)
- TableRepository → Entity.populateEntityFieldTags → EntityRepository.getTagsByPrefix → TagUsageDAO.getTagsByPrefix: 컬럼 태그를 한 번에 읽는 기준 패턴
- PipelineRepository.setTaskFQN: 태스크 FQN(`파이프라인FQN.태스크이름`) 을 만들어 태그 조회 키로 쓰게 함

## 동작 흐름

1. 클라이언트가 `fields=tags,tasks` 로 파이프라인을 읽거나(또는 서비스 삭제가 파이프라인을 읽음) 요청한다.
2. 저장소가 파이프라인 JSON 을 읽고, 태스크 FQN 은 `setTaskFQN` (`PipelineRepository.java:879-888`) 으로 `파이프라인FQN.태스크이름` 이 된다.
3. 단건이면 `setFields` (`:138`), 일괄이면 `fetchAndSetTaskFieldsInBulk` (`:186`)가 실행된다.
4. 파이프라인 자체 태그는 `batchFetchTags` 로 1회 조회한다 (일괄 경로, `:192-200`).
5. `getTaskTags(true, tasks)` 가 호출된다 (`:140` 또는 `:209`).
6. 태스크 N개를 반복하며, 태그가 비어 있는 태스크마다 `getTags(fqn)` → `getTagsInternal` SELECT 를 1회 실행한다. [증상 발생]
7. 50,000개 태스크면 50,000회 쿼리가 직렬로 실행되어 읽기·삭제가 매우 느리다. [증상 발생]
8. `clearFields` (`:236-241`) 가 `tasks` 를 요청하지 않았으면 태스크를 지우므로, 그 경우에도 6번 쿼리는 이미 실행된 뒤다 (단건 `setFields` 는 `tasks` 요청 여부를 확인하지 않고 항상 `getTaskTags` 를 부른다).

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/PipelineRepository.java

- 종류: 저장소(Repository)
- 역할: 파이프라인 엔티티의 저장·조회와 필드 채움. 태스크 태그·소유자 로딩이 여기에 있다.
- 입력: `Pipeline`, `Fields`(요청 필드), 태스크 목록
- 동작: `setFields` 는 단건에서 `getTaskTags` 를 부른다. `fetchAndSetTaskFieldsInBulk` 는 파이프라인 태그는 일괄로, 태스크 태그는 태스크 단위로 읽는다. `getTaskTags` 가 태스크마다 `getTags(fqn)` 을 부른다.
- 출력: 태스크의 `tags` 가 채워진 `Pipeline`
- 이슈 관계: **고칠 곳** (`getTaskTags`, `fetchAndSetTaskFieldsInBulk`, `setFields`)

```java
836  private void getTaskTags(boolean setTags, List<Task> tasks) {
837    for (Task t : listOrEmpty(tasks)) {
838      if (t.getTags() == null || t.getTags().isEmpty()) {
839        t.setTags(setTags ? getTags(t.getFullyQualifiedName()) : t.getTags());   // ← 태스크마다 SELECT 1회
840      }
841    }
842  }
```

```java
203    if (fields.contains("tasks")) {
204      // Use bulk tag and owner fetching for all pipeline tasks
205      for (Pipeline pipeline : pipelines) {
206        if (pipeline.getTasks() != null) {
207          // Still need individual calls here as tasks don't have bulk fetching pattern
208          // This is better than the original N+N pattern we had
209          getTaskTags(fields.contains(FIELD_TAGS), pipeline.getTasks());   // ← 일괄 경로도 태스크별 조회
```

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/EntityRepository.java

- 종류: 저장소 기반 클래스
- 역할: 태그 조회 공통 로직. 단건 `getTags(String)`, 일괄 `batchFetchTags`, 접두사 `getTagsByPrefix` 를 제공한다.
- 입력: FQN 또는 FQN 목록 / 접두사
- 동작: `getTags(String fqn)` (`:9195-9213`)은 DAO 단건 조회 후 파생 태그를 붙이고 인증(certification) 분류 태그를 제거한다. `batchFetchTags` (`:16025-`)는 `getTagsInternalBatch` 로 한 번에 읽고 같은 인증 태그 제거를 한다. `getTagsByPrefix` (`:9215-`)는 접두사 일괄 조회다.
- 출력: 태그 라벨 목록 / FQN→태그 맵
- 이슈 관계: 새 일괄 조회에 재사용할 곳. `batchFetchTags` 는 `protected` 라 `PipelineRepository` 에서 쓸 수 있고, 같은 certification 필터와 파생 태그 처리를 해야 "태그가 지금과 같음" 이 지켜진다. 단, 단건 `getTags(String)` 은 `addDerivedTagsGracefully` 를 거치지만 `batchFetchTags` 는 파생 태그를 붙이지 않는다 (확인함). 일괄화 시 파생 태그 처리를 별도로 맞춰야 한다.

```java
16030    Map<String, List<TagLabel>> targetHashToTagLabel =
16031        populateTagLabel(listOrEmpty(daoCollection.tagUsageDAO().getTagsInternalBatch(entityFQNs)));
```

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/ClassificationTagDAOs.java

- 종류: DAO
- 역할: `tag_usage` 테이블 조회·갱신
- 입력: `targetFQNHash` 하나 / 목록 / 접두사
- 동작: `getTags` (`:303-307`)은 단건 SELECT 후 라벨 보정. `getTagsInternalBatch` (`:347-349`)는 `IN (...)` 쿼리를 청크로 나눠 실행한다 (`EntityDAO.queryInChunks`). `getTagsByPrefix` (`:309-329`)는 접두사로 읽어 해시별 맵을 만든다.
- 출력: 태그 라벨(들)
- 이슈 관계: 전제가 되는 곳. 일괄 조회 API 가 이미 있어 DAO 변경은 필요 없을 가능성이 높다.

### openmetadata-service/src/main/java/org/openmetadata/service/Entity.java

- 종류: 엔티티 레지스트리·공용 유틸
- 역할: `populateEntityFieldTags` 가 테이블 컬럼 등 하위 필드의 태그를 한 번에 채운다.
- 동작: 접두사로 모든 태그를 1회 읽고 (`:1035`), 파생 태그를 1회 미리 읽은 뒤 (`:1041-1046`), 필드마다 메모리에서 합친다 (`:1047-1053`, `setFieldTags` `:1076-1086`).
- 이슈 관계: 기대 결과가 가리키는 "테이블 컬럼처럼" 의 참조 구현. 단, 이 함수는 부모 용어집 용어를 필드에 상속시키므로(`inheritedParentTerms`) 그대로 쓰면 태스크 태그가 지금과 달라질 수 있다. 재사용 시 이 차이를 확인해야 한다 (추정).

```java
1035    Map<String, List<TagLabel>> prefixTags = repository.getTagsByPrefix(fqnPrefix, "%");
```

## 추가로 확인할 점

- 서비스 삭제 시 파이프라인이 `tags` 필드로 읽히는 정확한 호출 경로 (`deleteChildren` → `bulkHardDeleteSubtree` 쪽 확인 안 함).
- `PipelineResource` 가 `setFields`/`setFieldsInBulk` 를 어떤 필드 조합으로 부르는지 (이번에 읽지 않음).
- `batchFetchTags` 와 `getTags(String)` 의 결과 차이(파생 태그, 캐시)가 태스크 태그에서 실제로 문제인지, `Entity.populateEntityFieldTags` 를 쓰면 상속 용어가 추가되는지.
- 기존 테스트(예: 파이프라인 리소스 테스트)의 위치와 태스크 태그 기대값.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/PipelineRepository.java: 태스크마다 태그를 조회하는 `getTaskTags` 와 읽기 경로
- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/EntityRepository.java: `getTags`, `batchFetchTags`, `getTagsByPrefix` 공통 태그 조회
- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/ClassificationTagDAOs.java: `tag_usage` 단건·일괄·접두사 조회 DAO
- openmetadata-service/src/main/java/org/openmetadata/service/Entity.java: 컬럼 태그를 한 번에 채우는 `populateEntityFieldTags`
