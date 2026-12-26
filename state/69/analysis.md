## 문제

컬럼 테스트 케이스의 결과를 `POST /v1/dataQuality/testCases/testCaseResults/{fqn}` 으로 저장할 때, 테이블에 붙은 배타적 분류 태그(`Data Security.Internal`)와 컬럼에 붙은 용어가 가진 태그(`Data Security.Confidential`)가 충돌하면 400 `Tag labels ... are mutually exclusive ...` 이 나온다. 테스트 케이스에는 태그를 건드리는 요청이 없는데도 결과 저장이 거절된다. 기대 동작은 결과와 테스트 케이스 상태가 저장되고, 이때 테스트 케이스의 태그는 검사도 변경도 하지 않는 것이다.

## 문제 원인

원인은 "결과 저장 후 테스트 케이스 상태를 동기화하는 단계"가 태그까지 읽어서 일반 엔티티 갱신 경로(태그 검증 포함)를 태운다는 점이다. 아래 단계가 순서대로 이어진다.

1. `TestCaseResultRepository.addTestCaseResult` 가 결과를 시계열 테이블에 insert 한 뒤 `postCreate` → `updateTestCaseStatus` → `syncTestCaseStatus` 를 부른다 (`TestCaseResultRepository.java:143-145`, `:226-230`, `:322-337`).
2. `syncTestCaseStatus` 는 테스트 케이스를 `TEST_CASE_INDEX_FIELDS`(`"testDefinition,testSuite,testSuites,owners,tags,followers"`, `:66-67`)로 읽는다. 검색 문서를 갱신하려고 `tags` 를 포함한 것이다 (`:344-346`).
3. `tags` 필드를 읽으면 `TestCaseRepository.setInheritedFields` → `inheritTags` 가 테이블 태그와 컬럼 태그를 테스트 케이스의 `tags` 에 합친다 (`TestCaseRepository.java:712-730`, `:819-838`). 이때 `filterMutuallyExclusiveConflicts` 는 **태그 FQN 의 부모가 같은 경우만** 걸러낸다 (`:844-870`). 컬럼에 붙은 것은 용어 `Glossary.X` 라서 부모가 `Data Security` 가 아니므로 걸러지지 않고, 용어가 가진 태그 `Data Security.Confidential` 은 이 단계에서 보이지 않는다.
4. 그 결과를 deep copy 한 `updated` 에 `testCaseResult`, `testCaseStatus` 만 바꾸고 `getUpdater(original, updated, PATCH, null, optimistic)` 로 `EntityUpdater` 를 만들어 `update()` 또는 `updateWithOptimisticLocking()` 을 실행한다 (`TestCaseResultRepository.java:360-371`).
5. `EntityUpdater.updateInternal` 은 `patchedFields` 가 null 이라 `shouldCompare` 가 항상 true 여서 **모든 필드를 비교**한다. 그래서 `tags` 도 `updateTags(...)` 가 실행된다 (`EntityRepository.java:12309-12312`, `:13009-13017`). `patchedFields` 는 `getUpdater` 경로에서 설정되지 않는다 (`:12256`).
6. `updateTags` 는 PATCH 분기에서 `checkMutuallyExclusiveForUserAppliedTags(updatedTags)` 를 호출한다 (`EntityRepository.java:13310`). 이 함수는 DERIVED 가 아닌 라벨만 모아 `addDerivedTagsWithPreFetched` 로 용어가 가진 태그를 다시 풀어 붙인 뒤 `checkMutuallyExclusive` 를 한다 (`TagLabelUtil.java:511-516`). 테이블 태그 `Internal`(Manual)과 컬럼 용어에서 풀어낸 `Confidential` 이 같은 배타적 부모를 가져 `IllegalArgumentException` 이 나고 (`TagLabelUtil.java:518-529`), 400 으로 응답된다.

즉 (a) 상태 동기화가 태그를 읽어 상속 태그를 `tags` 에 넣는 것과 (b) 갱신기가 `tags` 를 항상 검증하는 것이 겹쳐서 생긴다. 상속된 태그는 읽기 경로에서만 합쳐지고 정상 쓰기 경로에서는 검증된 적이 없는 조합이므로 (`EntityRepository.java` 의 `inheritance runs on the read path` 주석, `:11163`), 쓰기 검증이 이를 잘못 거절한다. 2.1.0 에서 테스트 케이스 상태 동기화가 이 경로를 쓰도록 바뀐 것으로 보이나 이력은 확인하지 못했다 (추정).

## 결과

결과 `POST` 가 400 을 반환한다. 시계열 insert 는 `postCreate` 앞에서 이미 끝나 있어서 결과 행은 저장될 수 있지만 (추정: 트랜잭션 경계는 확인하지 못함), 테스트 케이스의 `testCaseResult`, `testCaseStatus` 와 검색 색인은 갱신되지 않는다. 클라이언트(테스트 스위트 실행)에는 오류로 보여 스위트 실행 전체가 실패한다.

## 모듈 관계

- TestCaseResultResource.addTestCaseResult → TestCaseResultRepository.addTestCaseResult: 권한 확인 후 결과 저장을 위임 (`TestCaseResultResource.java:127-158`)
- TestCaseResultRepository.addTestCaseResult → TestCaseResultRepository.postCreate → updateTestCaseStatus → syncTestCaseStatus: 결과 저장 후 테스트 케이스 상태 동기화 [이슈 지점]
- TestCaseResultRepository.syncTestCaseStatus → Entity.getEntityByName(TEST_CASE, ..., TEST_CASE_INDEX_FIELDS): `tags` 를 포함해 테스트 케이스 읽기 [이슈 지점]
- Entity.getEntityByName → TestCaseRepository.setInheritedFields → inheritTags: 테이블·컬럼 태그를 테스트 케이스 `tags` 에 합침 [이슈 지점]
- TestCaseResultRepository.syncTestCaseStatus → TestCaseRepository.getUpdater → TestCaseRepository.TestUpdater (EntityRepository.EntityUpdater): PATCH 갱신기 생성
- EntityRepository.EntityUpdater.updateInternal → EntityUpdater.updateTags: `tags` 를 항상 비교·검증 [이슈 지점]
- EntityRepository.EntityUpdater.updateTags → TagLabelUtil.checkMutuallyExclusiveForUserAppliedTags → TagLabelUtil.checkMutuallyExclusive: 용어가 가진 태그까지 풀어 배타 검사, 예외 발생 [이슈 지점]
- TagLabelUtil.checkMutuallyExclusive → CatalogExceptionMessage.mutuallyExclusiveLabels: 400 응답 문구 생성 (`CatalogExceptionMessage.java:445`)
- TestCaseRepository.inheritTags → TagLabelUtil.mutuallyExclusive: 부모 기준 충돌 필터에서 사용

## 동작 흐름

1. 테이블에 `Data Security.Internal` 이 붙어 있고, 컬럼에는 `Data Security.Confidential` 태그를 가진 용어가 붙어 있다. 이 컬럼에 대한 테스트 케이스가 있다.
2. 클라이언트가 `POST /v1/dataQuality/testCases/testCaseResults/{fqn}` 을 호출한다. `TestCaseResultResource.addTestCaseResult` 가 권한을 확인하고 `repository.addTestCaseResult` 를 부른다.
3. `addTestCaseResult` 가 incident 처리 후 결과를 시계열 DAO 에 insert 하고 `postCreate` 를 부른다.
4. `postCreate` → `updateTestCaseStatus` → `syncTestCaseStatus` 가 테스트 케이스를 `tags` 포함 필드로 읽는다.
5. `inheritTags` 가 테이블 태그 `Internal` 과 컬럼 태그(용어 `Glossary.X`)를 테스트 케이스 `tags` 에 합친다. 부모 FQN 이 달라 충돌로 걸러지지 않는다.
6. `original` 을 deep copy 해 `updated` 를 만들고 `testCaseResult`, `testCaseStatus` 만 바꾼다. `EntityUpdater.update()` 가 실행된다.
7. `updateInternal` 이 `tags` 필드도 비교하며 `updateTags` 를 부른다.
8. `checkMutuallyExclusiveForUserAppliedTags` 가 용어 `Glossary.X` 에서 `Confidential` 을 풀어 `Internal` 과 함께 검사한다. [증상 발생]
9. `IllegalArgumentException` 이 400 `Tag labels Data Security.Internal and Data Security.Confidential are mutually exclusive ...` 로 응답된다. 상태 동기화는 반영되지 않는다.

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/resources/dqtests/TestCaseResultResource.java

- 종류: REST 리소스
- 역할: 테스트 케이스 결과 추가 API. 권한(`EDIT_TESTS` on table 또는 `EDIT_ALL` on test case)을 확인하고 저장소에 위임한다.
- 입력: 경로의 `fqn`, 본문 `CreateTestCaseResult`
- 동작: `mapper.createToEntity` 로 `TestCaseResult` 를 만들어 `repository.addTestCaseResult` 호출 (`:127-158`)
- 출력: 201 과 저장된 결과. 저장소에서 예외가 나면 그대로 400 이 된다.
- 이슈 관계: 입구일 뿐 직접 고칠 곳은 아니다.

```java
153    return repository.addTestCaseResult(
154        securityContext.getUserPrincipal().getName(),
155        uriInfo,
156        fqn,
157        mapper.createToEntity(createTestCaseResults, securityContext.getUserPrincipal().getName()));
```

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/TestCaseResultRepository.java

- 종류: 시계열 저장소(서비스 로직)
- 역할: 결과를 저장하고 테스트 케이스의 비정규화된 상태(`testCaseResult`, `testCaseStatus`)와 검색 문서를 최신 결과에 맞춘다.
- 입력: `fqn`, `TestCaseResult`
- 동작: insert 후 `postCreate` 에서 `syncTestCaseStatus` 가 `tags` 포함 필드로 테스트 케이스를 읽고 `EntityUpdater` 로 PATCH 한다. 낙관적 잠금 충돌이면 3회 재시도 후 마지막에는 `update()` 로 덮어쓴다 (`:323-337`).
- 출력: 201 응답과 갱신된 테스트 케이스 상태
- 이슈 관계: **고칠 곳 1순위**. 상태 동기화는 `testCaseResult`, `testCaseStatus` 만 바꾸는데 `tags` 를 읽고 갱신기 전체 비교를 태운다. 검색 색인에 필요한 필드와 갱신기가 비교할 필드를 분리해야 한다.

```java
66  public static final String TEST_CASE_INDEX_FIELDS =
67      "testDefinition,testSuite,testSuites,owners,tags,followers";
...
344    TestCase original =
345        Entity.getEntityByName(
346            TEST_CASE, changed.getTestCaseFQN(), TEST_CASE_INDEX_FIELDS, Include.ALL);
...
360    TestCase updated = JsonUtils.deepCopy(original, TestCase.class);
361    updated.setTestCaseResult(latest);
362    updated.setTestCaseStatus(latest == null ? null : latest.getTestCaseStatus());
364    EntityRepository.EntityUpdater entityUpdater =
365        testCaseRepository.getUpdater(
366            original, updated, EntityRepository.Operation.PATCH, null, optimistic);
367    if (optimistic) {
368      entityUpdater.updateWithOptimisticLocking();
```

문제가 되는 줄은 `:66-67`(tags 포함 읽기)과 `:364-371`(patchedFields 없이 전체 비교로 갱신)이다.

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/TestCaseRepository.java

- 종류: 엔티티 저장소
- 역할: 테스트 케이스를 읽을 때 테이블의 owners, domains, tags, followers 를 상속시키고, `TestUpdater` 로 갱신한다.
- 입력: 테스트 케이스와 요청 `Fields`
- 동작: `inheritTags` 가 테스트 케이스 자체 태그에 테이블 태그와 컬럼 태그를 `mergeTags` 로 합친다. `filterMutuallyExclusiveConflicts` 는 부모 FQN 이 같고 기존 태그가 배타적일 때만 들어오는 태그를 버린다 (`:819-870`). `TestUpdater` 는 `getUpdater` 4-arg 로 만들어진다 (`:2105-2108`, `:2186`).
- 출력: `tags` 가 상속 태그를 포함한 테스트 케이스
- 이슈 관계: 상속 태그가 `tags` 에 들어가는 곳이므로, 쓰기용 갱신기가 이를 "사용자 태그"로 오해하게 만드는 전제 지점. 충돌 필터가 용어가 가진 태그를 고려하지 않는다. 고치는 방향에 따라 함께 바뀔 수 있다.

```java
819  private void inheritTags(TestCase testCase, Fields fields, Table table) {
820    if (fields.contains(FIELD_TAGS)) {
...
826      EntityUtil.mergeTags(testCaseTags, filterMutuallyExclusiveConflicts(testCaseTags, tableTags));
827      if (entityLink.getFieldName() != null && entityLink.getFieldName().equals("columns")) {
...
832                    EntityUtil.mergeTags(
833                        testCaseTags,
834                        filterMutuallyExclusiveConflicts(testCaseTags, column.getTags())));
```

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/EntityRepository.java

- 종류: 엔티티 저장소 기반 클래스(내부 `EntityUpdater`)
- 역할: 모든 엔티티의 PUT/PATCH 갱신 공통 로직. 필드별 변경 비교, 태그 검증과 저장, 버전 기록.
- 입력: `original`, `updated`, `Operation`, `patchedFields`(null 이면 전체 비교)
- 동작: `updateInternal` 이 `compareAndUpdate(FIELD_TAGS, ...)` 로 `updateTags` 를 부르고, `updateTags` 는 PATCH 에서 `checkMutuallyExclusiveForUserAppliedTags(updatedTags)` 로 검증한다. `shouldCompare` 는 `patchedFields == null` 이면 true.
- 출력: 갱신된 태그 목록, 변경 기록. 충돌이면 예외.
- 이슈 관계: 예외가 나는 곳. 원본과 갱신본의 태그가 같아도 검증이 돈다. 고칠 때는 변경이 없으면 검증을 건너뛰는 방식이나 `patchedFields` 로 `tags` 를 제외하는 방식이 가능하나, 다른 엔티티의 PATCH 동작에 영향이 크므로 신중해야 한다.

```java
12309  protected boolean shouldCompare(String fieldName) {
12310    if (patchedFields == null || fieldName == null) {
12311      return true;
12312    }
...
13009        compareAndUpdate(
13010            FIELD_TAGS,
13011            () ->
13012                updated.setTags(
13013                    updateTags(
13014                        updated.getFullyQualifiedName(),
13015                        FIELD_TAGS,
13016                        original.getTags(),
13017                        updated.getTags())));
...
13310        checkMutuallyExclusiveForUserAppliedTags(updatedTags);
```

### openmetadata-service/src/main/java/org/openmetadata/service/resources/tags/TagLabelUtil.java

- 종류: 태그 유틸
- 역할: 태그 라벨 보강, 파생 태그 계산, 배타 검사.
- 입력: `List<TagLabel>`
- 동작: `checkMutuallyExclusiveForUserAppliedTags` 는 DERIVED 를 빼고 남은 라벨에서 용어가 가진 분류 태그를 다시 풀어(`addDerivedTagsWithPreFetched`) 검사한다. `checkMutuallyExclusive` 는 같은 부모를 가진 두 번째 태그가 배타적이면 `IllegalArgumentException` 을 던진다.
- 출력: 없음. 충돌 시 예외.
- 이슈 관계: 예외를 만드는 검증 자체는 올바른 동작이고 보통 고칠 곳이 아니다. 테스트 케이스에서는 이 검증이 불필요하게 호출되는 것이 문제다.

```java
511  public static void checkMutuallyExclusiveForUserAppliedTags(List<TagLabel> tagLabels) {
512    List<TagLabel> userApplied =
513        listOrEmpty(tagLabels).stream().filter(tag -> !isSystemGenerated(tag)).toList();
514    checkMutuallyExclusive(
515        addDerivedTagsWithPreFetched(userApplied, batchFetchDerivedTags(userApplied, true)));
516  }
518  public static void checkMutuallyExclusive(List<TagLabel> tagLabels) {
...
523      TagLabel stored = map.put(parentFqn, tagLabel);
524      if (stored != null && TagLabelUtil.mutuallyExclusive(tagLabel)) {
525        throw new IllegalArgumentException(
```

## 추가로 확인할 점

- 상속된 테이블 태그의 `labelType` 이 `Manual` 로 유지되어 `isSystemGenerated` 에서 걸러지지 않는다고 보았다. 읽기 경로에서 DERIVED 로 표시되는지는 `inheritTags` 와 `EntityUtil.mergeTags` 만 읽어서는 확정하지 못했다 (추정).
- 2.0.9 에서는 되고 2.1.0 에서 깨진 정확한 커밋은 확인하지 않았다. `syncTestCaseStatus` 가 `EntityUpdater` 를 쓰기 시작한 시점이 후보이다 (추정).
- 결과 insert 와 상태 동기화가 같은 트랜잭션인지 확인하지 못했다. 400 이후 결과 행이 남는지는 재현이 필요하다.
- 이 경로가 `PATCH /testCases/{id}` 등 사용자가 직접 테스트 케이스를 고치는 경우에도 같은 오류를 내는지(그 경우는 의도된 검증일 수 있음) 확인하지 않았다.
- `TestCaseResultRepository` 의 다른 호출 경로(삭제 시 `postDelete` → `updateTestCaseStatus`)도 같은 동기화를 타므로 함께 확인이 필요하다.

## 참고 파일

- `openmetadata-service/src/main/java/org/openmetadata/service/resources/dqtests/TestCaseResultResource.java`: 결과 추가 API 입구
- `openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/TestCaseResultRepository.java`: 결과 저장과 테스트 케이스 상태 동기화(`syncTestCaseStatus`)
- `openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/TestCaseRepository.java`: 상속 태그(`inheritTags`)와 `TestUpdater`
- `openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/EntityRepository.java`: `EntityUpdater.updateInternal`, `updateTags`, `shouldCompare`
- `openmetadata-service/src/main/java/org/openmetadata/service/resources/tags/TagLabelUtil.java`: 배타 태그 검증
- `openmetadata-service/src/main/java/org/openmetadata/service/exception/CatalogExceptionMessage.java`: 400 오류 문구
