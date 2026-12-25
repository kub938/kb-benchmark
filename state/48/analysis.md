## 문제

`POST /api/v1/openlineage/lineage` 로 받은 OpenLineage 이벤트의 컬럼 이름이 카탈로그에 저장된 컬럼 이름과 대소문자만 달라도(`UserUUID` ↔ `useruuid`) 컬럼 lineage 항목이 버려진다. 기대 동작은 대소문자만 다른 저장 컬럼에 연결하는 것이다. 정확히 같은 이름이 있으면 그쪽이 우선이고, 대소문자만 다른 컬럼이 둘 이상이면서 정확히 같은 것이 없으면 연결하지 않아야 한다. 실제로는 요청이 성공하고 테이블 간 edge만 저장된다.

## 문제 원인

원인은 서버가 필드 이름을 저장된 컬럼에 대소문자 구분으로만 찾는다는 한 가지다. 아래 단계로 이어진다.

1. `OpenLineageMapper.DatasetColumns.columnFqn` 이 `fqnsByFieldPath` 맵에서 `getOrDefault(field, get(toStoredName(field)))` 로 찾는다 (`OpenLineageMapper.java:73-79`). 맵은 `HashMap<String,String>` 이고 키는 저장된 컬럼 이름(`Column.getName()`)의 점 경로다 (`OpenLineageColumnMapper.java:143-156`). 즉 정확히 같은 철자와 예약어 변환 철자만 찾는다. `toStoredName` 은 `::`, `>`, `"`, 제어문자만 바꾸고 대소문자는 건드리지 않는다 (`OpenLineageColumnMapper.java:119-136`).
2. 못 찾으면 `datasetFqn + "." + field` (이벤트 철자 그대로)로 대체한다 (`OpenLineageMapper.java:78`). 주석은 "lineage write 가 버린다"고 적고 있다 (`OpenLineageMapper.java:70-71`).
3. `LineageRepository.validateLineageDetails` 가 `getChildrenNames(from/to)` 로 얻은 실제 컬럼 이름 집합에 `Set.contains` (대소문자 구분)로 `toColumn`/`fromColumn` 을 확인한다. 없으면 `LOG.debug` 만 남기고 그 항목이나 fromColumn 을 제거한다 (`LineageRepository.java:986-1022`). 응답에도 경고가 없다.
4. 출력 컬럼과 입력 컬럼에 같은 조회 함수를 쓰므로 양쪽 모두 영향을 받는다. `toColumn` 이 안 맞으면 항목 전체가 사라지고, `fromColumns` 가 모두 안 맞아도 항목이 사라진다 (`OpenLineageMapper.java:391-399`).

Python 커넥터(`OpenlineageSource._match_column_fqn`, `ingestion/.../openlineage/metadata.py:615-628`)는 이미 `lower()` 로 비교하는데, ADR 에는 서버가 대소문자를 구분하는지 적혀 있지 않다. 서버 쪽만 빠져 있다.

## 결과

Athena/Glue 커넥터가 컬럼을 소문자로 저장한 Iceberg 테이블에 Spark 가 `UserUUID` 같은 철자로 이벤트를 보내면, 컬럼 lineage 가 소리 없이 사라지고 테이블 수준 lineage 만 남는다. 이슈의 사례에서는 27개 컬럼 중 원래 소문자였던 1개만 연결됐다. 사용자는 오류 없이 성공 응답을 받아 누락을 알 수 없다.

## 모듈 관계

- OpenLineageResource → OpenLineageMapper: 이벤트를 받아 `mapRunEvent` 로 edge 계획을 만든다 (추정: 호출 위치는 이번에 직접 읽지 않음)
- OpenLineageMapper → OpenLineageEntityResolver: `resolveDataset` 로 데이터셋을 테이블에 연결하고 `storedColumns` 로 저장된 컬럼을 읽는다
- OpenLineageMapper → OpenLineageColumnMapper: `fqnsByFieldPath` 와 `toStoredName` 으로 필드 경로와 FQN 을 잇는다
- OpenLineageMapper.DatasetColumns.columnFqn → 필드 이름을 저장 컬럼 FQN 으로 바꾼다 [이슈 지점]
- OpenLineageColumnMapper.fqnsByFieldPath → 저장 컬럼 이름을 키로 한 대소문자 구분 `HashMap` 을 만든다 [이슈 지점]
- OpenLineageMapper → LineageRepository: `AddLineage` 요청에 `columnsLineage` 를 실어 보낸다 (`validateLineageDetails` 로 이어지는 것은 ADR 설명과 `LineageRepository.java:986` 로 확인)
- LineageRepository.validateLineageDetails → LineageRepository.getChildrenNames: 실제 컬럼 이름 집합과 대소문자 구분으로 비교해 일치하지 않는 컬럼 lineage 를 제거한다
- OpenLineageEntityCreator → OpenLineageColumnMapper.toColumns: 없는 테이블을 만들 때 이벤트 스키마에서 컬럼을 만든다 (원래 철자 유지)
- OpenLineageSource._match_column_fqn(Python) → 같은 매칭을 대소문자 무시로 이미 수행한다 (참고용, 서버와 철자 정책이 갈림)

## 동작 흐름

1. Athena/Glue 커넥터가 Iceberg 테이블을 수집해 컬럼을 `useruuid` 로 저장한다.
2. Spark 가 `UserUUID` 컬럼이 든 입력·출력 데이터셋과 `columnLineage` facet 이 있는 이벤트를 `POST /api/v1/openlineage/lineage` 로 보낸다.
3. `OpenLineageMapper.planEvent` 가 입력·출력을 테이블에 연결한다 (`OpenLineageMapper.java:130-153`).
4. `buildEdges` → `extractColumnLineage` 가 출력 데이터셋의 저장 컬럼을 읽어 `DatasetColumns` 를 만들고(`readColumns`), facet 의 각 필드를 처리한다 (`OpenLineageMapper.java:352-410`).
5. 각 입력 필드와 출력 필드에 `columnFqn("UserUUID")` 를 부른다. 맵 키는 `useruuid` 이므로 `getOrDefault` 도 `toStoredName` 결과도 모두 null → `datasetFqn.UserUUID` 로 대체된다. [증상 발생]
6. `buildEdge` 가 이 값으로 `columnsLineage` 를 담은 `AddLineage` 를 만든다.
7. `LineageRepository.validateLineageDetails` 가 `toColumns.contains("UserUUID")` 에서 실패해 항목을 버린다. fromColumns 가 모두 실패해도 항목을 버린다. `LOG.debug` 만 남는다. [증상 발생]
8. 테이블 edge 만 저장되고 응답은 성공이다. lineage 화면이나 `GET /api/v1/lineage/table/name/<FQN>` 에 컬럼 연결이 없다.

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageMapper.java
- 종류: 서비스(변환기)
- 역할: OpenLineage 실행 이벤트를 `AddLineage` edge 목록으로 바꾼다. 컬럼 lineage 의 필드 이름을 저장 컬럼 FQN 으로 해석한다.
- 입력: `OpenLineageRunEvent`, `updatedBy`
- 동작: `extractColumnLineage` 가 출력 컬럼을 `readColumns(outputRef)` 로, 입력 컬럼을 `inputColumns` 캐시를 거쳐 읽고 `DatasetColumns.columnFqn` 으로 FQN 을 만든다.
- 출력: `columnsLineage` 가 담긴 `AddLineage`
- 이슈 관계: **고칠 곳.** 조회가 정확 일치뿐이다.

```java
73   private record DatasetColumns(String datasetFqn, Map<String, String> fqnsByFieldPath) {
74     String columnFqn(String field) {
75       String storedFqn =
76           fqnsByFieldPath.getOrDefault(
77               field, fqnsByFieldPath.get(OpenLineageColumnMapper.toStoredName(field)));
78       return storedFqn != null ? storedFqn : datasetFqn + "." + field;
79     }
80   }
```
75-78줄이 대소문자 구분 조회와 이벤트 철자로의 대체다. 대소문자 무시 단계가 없다.

```java
391           DatasetColumns input =
392               inputColumns.computeIfAbsent(inputOlName, name -> readColumns(inputRef));
...
395               .add(input.columnFqn(inputField.getField()));
...
399       String toColumn = outputColumns.columnFqn(outputColumnName);
```
입력과 출력 모두 같은 `columnFqn` 을 쓴다.

### openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageColumnMapper.java
- 종류: 유틸(정적 변환기)
- 역할: 스키마 facet 을 `Column` 으로 바꾸고, 저장 컬럼의 점 경로 → FQN 맵을 만든다.
- 입력: `List<Column>`(저장 컬럼), 필드 이름
- 동작: `addFqnsByFieldPath` 가 컬럼과 자식을 재귀하며 `path = parentPath + column.getName()` 을 키로 FQN 을 넣는다. 같은 철자의 키는 나중 것이 덮어쓴다.
- 출력: `Map<String,String>`
- 이슈 관계: **고칠 곳 후보.** 대소문자 무시 색인, 그리고 대소문자만 다른 컬럼이 여럿일 때의 모호성 판단을 여기에 둘 수 있다.

```java
143   static Map<String, String> fqnsByFieldPath(List<Column> columns) {
144     Map<String, String> fqnsByFieldPath = new HashMap<>();
145     addFqnsByFieldPath(columns, "", fqnsByFieldPath);
146     return fqnsByFieldPath;
147   }
...
151     for (Column column : listOrEmpty(columns)) {
152       String path = parentPath + column.getName();
153       fqnsByFieldPath.put(path, column.getFullyQualifiedName());
154       addFqnsByFieldPath(column.getChildren(), path + ".", fqnsByFieldPath);
```
`toStoredName`(119-136)은 대소문자를 바꾸지 않는다. 이 함수는 컬럼을 새로 만들 때(`toColumn`)도 쓰므로 거기에 소문자 변환을 넣으면 안 된다(생성 컬럼 이름이 원래 철자여야 함, 추정).

### openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageEntityResolver.java
- 종류: 서비스
- 역할: 데이터셋을 테이블·컨테이너에 연결하고, 매핑에 쓸 저장 컬럼을 읽는다.
- 동작: `storedColumns` 는 데이터셋이 TABLE 일 때만 `Entity.getEntity(TABLE, id, columns, NON_DELETED)` 로 컬럼을 읽는다 (`:129-138`). 다른 타입은 빈 목록이다.
- 이슈 관계: 전제. 컬럼 목록 제공자이고 수정 대상은 아니다.

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/LineageRepository.java
- 종류: 저장소
- 역할: lineage edge 를 저장하기 전에 컬럼 lineage 를 검증한다.
- 입력: `from`, `to` 참조, `LineageDetails`
- 동작: 저장된 컬럼 이름 집합을 `Set.contains` 로 비교한다. 없으면 debug 로그만 남기고 제거한다.
- 이슈 관계: **증상이 최종 발생하는 곳이지만 서버 전체의 엄격한 검증이라 고치지 않는 편이 안전하다(추정).** 이 검증은 다른 REST 경로도 쓴다.

```java
997         if (!toColumns.contains(
998             columnLineage.getToColumn().replace(to.getFullyQualifiedName() + ".", ""))) {
999           LOG.debug("Invalid toColumn: {}", columnLineage.getToColumn());
1000          continue;
...
1005          if (!fromColumns.contains(fromColumn.replace(from.getFullyQualifiedName() + ".", ""))) {
```
다른 REST 호출자도 이 검증을 쓰므로 여기서 대소문자를 무시하면 영향 범위가 넓어진다.

### ingestion/src/metadata/ingestion/source/pipeline/openlineage/metadata.py
- 종류: Python 커넥터
- 역할: 같은 이벤트를 커넥터 방식으로 처리한다.
- 이슈 관계: `_match_column_fqn` 은 `lower()` 로 대소문자 무시 비교를 이미 한다 (`:615-628`). 서버 매핑과 정책을 맞출 때의 참고용이다. 첫 일치를 반환하므로 모호성 처리는 서버 요구와 다르다.

### docs/decisions/2026-11-01-openlineage-fields-resolve-against-stored-columns.md
- 종류: ADR
- 이슈 관계: 서버 매칭 규칙(정확 일치 → 예약어 → `<datasetFqn>.<field>`)을 정의한다. 규칙을 바꾸면 Decision 절을 함께 고쳐야 한다. "Guard" 목록의 테스트가 동작을 고정한다.

## 추가로 확인할 점

- `OpenLineageResource` 가 `OpenLineageMapper.mapRunEvent` 를 부르는 코드와 `AddLineage` 를 `LineageRepository` 로 넘기는 경로는 직접 읽지 않았다.
- `OpenLineageMapperTest`, `OpenLineageLineageResolutionIT` 의 기존 케이스가 대소문자 동작을 고정하는지는 확인하지 못했다.
- 점이 든 이름과 구조체 자식이 같은 경로를 공유하는 기존 제약(ADR Consequences)과 대소문자 무시 매칭이 겹칠 때의 우선순위.
- Athena/Glue 외 저장소에서 대소문자가 섞인 컬럼이 저장되는 경우의 영향.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageMapper.java: 컬럼 FQN 조회와 대체 (`DatasetColumns.columnFqn`)
- openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageColumnMapper.java: 저장 컬럼 → 필드 경로 맵 (`fqnsByFieldPath`), `toStoredName`
- openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageEntityResolver.java: `storedColumns`
- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/LineageRepository.java: `validateLineageDetails` 가 컬럼 lineage 를 걸러냄
- ingestion/src/metadata/ingestion/source/pipeline/openlineage/metadata.py: 대소문자 무시 매칭의 기존 구현
- docs/decisions/2026-11-01-openlineage-fields-resolve-against-stored-columns.md: 매칭 규칙을 기록한 ADR
- openmetadata-service/src/test/java/org/openmetadata/service/openlineage/OpenLineageMapperTest.java: 매퍼 단위 테스트
- openmetadata-service/src/test/java/org/openmetadata/service/openlineage/OpenLineageColumnMapperTest.java: 컬럼 매퍼 단위 테스트
- openmetadata-integration-tests/src/test/java/org/openmetadata/it/tests/OpenLineageLineageResolutionIT.java: 컬럼 lineage 통합 테스트
