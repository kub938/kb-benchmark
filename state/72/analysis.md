## 문제

`autoCreateEntities`를 켜고 OpenLineage 이벤트를 `POST /api/v1/openlineage/lineage`로 보낼 때, 출력 테이블 `catalog_b.first_schema.table`이 아직 없고 스키마·테이블 이름이 같은 `catalog_a.first_schema.table`이 있으면 출력이 `catalog_a` 쪽 테이블로 해석된다. 그 결과 입력 테이블이 자기 자신과 연결되는 lineage가 생기고, `catalog_b` 테이블은 만들어지지 않는다. 두 테이블이 모두 없을 때도 같다. 입력이 먼저 만들어진 뒤 출력이 그 입력으로 해석되기 때문이다.

## 문제 원인

`OpenLineageEntityResolver.resolveCandidateFqn`(`OpenLineageEntityResolver.java:452-475`)은 후보 이름 하나를 FQN으로 바꿀 때 여러 조회를 차례로 시도한다. 앞 조회가 `null`이면 다음 조회로 넘어간다. 3단 이름(`catalog.schema.table`)이면 `database = catalog_b`가 정해지는데도, 뒤쪽 조회 두 곳이 `database`를 버리고 `schema.table`만으로 찾는다. 두 원인은 서로 독립이다. 둘 중 하나만 고쳐도 다른 하나가 같은 증상을 만든다.

1. **네임스페이스 매핑의 와일드카드 패턴에 점이 빠져 있다.** `resolveViaNamespaceMapping`(`OpenLineageEntityResolver.java:487-508`)에서 `database`로 정확히 찾지 못하면(493-495) 497행이 `mappedService + ".%.%" + schema + "." + table`로 다시 찾는다. 이 패턴은 `trino_svc.%.%first_schema.table`이다. `%`와 `schema` 사이에 `.`이 없어서 `%first_schema`가 앞부분을 무엇이든 받는다. 이 패턴은 `trino_svc.catalog_a.first_schema.table`과 맞는다. 이슈의 재현 조건(네임스페이스 `trino://trino:8080`을 서비스에 연결)에서 증상이 나는 직접 경로다.
2. **마지막 fallback이 `database`를 무시한다.** 471-473행의 `searchTableByFqnSuffix(schema + "." + table)`는 `%first_schema.table`로 LIKE 검색한다. 어떤 서비스나 카탈로그든 맞는 테이블을 찾는다. 469행의 `datasourceName + ".%." + schema + "." + table`도 `database`를 쓰지 않는다. 다만 이쪽은 datasource facet이 있을 때만 동작한다.

여러 건이 맞아도 `searchTableByFilter`(522-530)는 DB가 먼저 돌려준 한 건(`tables.getFirst()`)을 고르고, `warnOnAmbiguousMatch`는 경고 로그만 남긴다. 그래서 `resolveExisting`(175-178)이 `null`이 아닌 값을 돌려주고, `createMissingTable`(180-197)은 호출되지 않는다. `OpenLineageEntityCreator.createTable`도 실행되지 않아 `catalog_b` 테이블이 만들어지지 않는다.

## 결과

출력 테이블이 입력과 같은 테이블로 해석되어 `OpenLineageMapper.buildEdges`가 자기 자신으로 가는 `AddLineage` 엣지를 만든다. 올바른 `catalog_a → catalog_b` lineage는 저장되지 않는다. `catalog_b` 테이블도 만들어지지 않는다. 카탈로그만 다른 테이블이 있는 환경에서는 어떤 데이터셋이든 엉뚱한 카탈로그의 테이블로 연결될 수 있다. 이 연결은 경고 로그 외에 사용자에게 알려지지 않는다.

## 모듈 관계

- OpenLineageResource → OpenLineageEntityResolver: `createMapper`가 `autoCreateEntities`, `namespaceToServiceMapping`, 생성 권한 검사 콜백(`OpenLineageEntityCreator`)을 넣어 resolver를 만든다 (`OpenLineageResource.java:90-113`)
- OpenLineageResource → OpenLineageMapper: 만든 resolver로 mapper를 만들어 이벤트를 넘긴다
- OpenLineageMapper → OpenLineageEntityResolver: `planEvent`가 입력과 출력마다 `resolveDataset(dataset, updatedBy)`를 호출한다 (`OpenLineageMapper.java:130-144`)
- OpenLineageEntityResolver → OpenLineageDatasetNameNormalizer: `extractCandidates`로 `catalog.schema.table` 같은 후보 목록을 얻는다
- OpenLineageEntityResolver → OpenLineageNamespaceMapping: `serviceFor(namespace)`로 네임스페이스에 연결된 서비스 이름을 찾는다
- OpenLineageEntityResolver.resolveViaNamespaceMapping → ListFilterByFqnPattern → Table 저장소: `.%.%schema.table` 패턴으로 LIKE 조회한다. [이슈 지점]
- OpenLineageEntityResolver.resolveCandidateFqn → ListFilterByFqnSuffix → Table 저장소: `schema.table`만으로 접미사 LIKE 조회한다. [이슈 지점]
- OpenLineageEntityResolver → OpenLineageEntityCreator: 기존 테이블이 없을 때만 `createTable`로 테이블을 만든다 (이 경로가 건너뛰어진다)
- OpenLineageMapper.buildEdges → AddLineage: 입력과 출력의 EntityReference로 엣지를 만든다. 입력과 출력이 같은 테이블이면 자기 자신으로 가는 엣지가 된다

## 동작 흐름

1. 클라이언트가 `catalog_a.first_schema.table`(입력)에서 `catalog_b.first_schema.table`(출력)로 가는 이벤트를 `POST /api/v1/openlineage/lineage`로 보낸다. 네임스페이스는 `trino://trino:8080`이고 서비스에 매핑되어 있다. `OpenLineageResource.createMapper`가 resolver와 mapper를 만든다.
2. `OpenLineageMapper.planEvent`가 입력 데이터셋을 `resolveDataset`으로 풀고, 이어서 출력 데이터셋을 푼다.
3. `resolveTableOrContainer`가 `resolveExisting` → `resolveTableInternal` → `resolveTableFqn` → `resolveCandidateFqn`을 부른다. 후보는 `catalog_b.first_schema.table`이고 `database=catalog_b`, `schema=first_schema`, `table=table`이다.
4. `resolveViaNamespaceMapping`이 정확한 패턴 `svc.catalog_b.first_schema.table`로 찾는다. 없어서 `null`이다.
5. 같은 메서드가 497행에서 `svc.%.%first_schema.table`로 다시 찾는다. 점이 빠진 패턴이 `svc.catalog_a.first_schema.table`과 맞는다. [증상 발생]
6. 5단계에서도 못 찾으면 `resolveViaDatasource`와 `database.schema.table` 접미사 조회가 `null`이고, 마지막 `schema.table` 접미사 조회(472행)가 `catalog_a` 테이블을 찾는다. [증상 발생]
7. `resolveTableInternal`이 `Entity.getEntityReferenceByName`으로 `catalog_a` 테이블의 참조를 얻고, 이 참조를 캐시 키 `namespace/name`(`catalog_b...`)에 저장한다.
8. `resolveExisting`이 `null`이 아닌 값을 돌려주므로 `createMissingTable`이 실행되지 않는다. `catalog_b` 테이블은 만들어지지 않는다.
9. `buildEdges`가 입력 `catalog_a`에서 출력 `catalog_a`로 가는 엣지를 만든다. 입력이 자기 자신과 연결된다. [증상 발생]
10. 두 테이블이 모두 없는 경우: 입력은 `createMissingTable`로 `catalog_a` 테이블이 만들어진다. 출력은 4~6단계에서 방금 만든 `catalog_a` 테이블로 해석된다. 같은 증상이다. [증상 발생]

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageEntityResolver.java

- 종류: 서비스 클래스
- 역할: OpenLineage 데이터셋(namespace, name, facets)을 OpenMetadata 테이블이나 컨테이너, 토픽의 EntityReference로 바꾼다. 없으면 `autoCreateEntities` 설정에 따라 `OpenLineageEntityCreator`로 테이블을 만든다.
- 입력: 데이터셋의 `namespace`, `name`, `DatasetFacets`(symlinks, datasource 등), `updatedBy`
- 동작: 후보 이름을 뽑고, 후보마다 `resolveCandidateFqn`의 조회 순서(네임스페이스 매핑 → datasource → `database.schema.table` 접미사 → datasource 패턴 → `schema.table` 접미사)를 따라 FQN을 찾는다. 첫 번째로 맞은 것을 쓴다. 맞는 것이 여러 개여도 `tables.getFirst()`를 고르고 경고 로그만 남긴다.
- 출력: `OpenLineageResolution`(`Resolved` 또는 `Unresolved`)
- 이슈 관계: 고칠 곳. `database`가 있는 3단 이름인데 `database`를 버리는 두 조회 때문에 다른 카탈로그의 테이블이 선택된다.

```java
487  private String resolveViaNamespaceMapping(
488      String namespace, String database, String schema, String table) {
...
493        result =
494            searchTableByFqnPattern(mappedService + "." + database + "." + schema + "." + table);
...
496      if (result == null) {
497        result = searchTableByFqnPattern(mappedService + ".%.%" + schema + "." + table);   // '.' 이 빠짐, database 무시
498      }
```

```java
465    if (result == null && database != null) {
466      result = searchTableByFqnSuffix(database + "." + schema + "." + table);
467    }
468    if (result == null && datasourceName != null) {
469      result = searchTableByFqnPattern(datasourceName + ".%." + schema + "." + table);   // database 무시
470    }
471    if (result == null) {
472      result = searchTableByFqnSuffix(schema + "." + table);   // database 무시, 어느 카탈로그든 맞음
473    }
```

### openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageDatasetNameNormalizer.java

- 종류: 유틸리티 클래스
- 역할: Glue, Hive, Unity Catalog, 슬래시 형식의 데이터셋 이름을 `[catalog.]schema.table` 후보(`DatasetCandidate`)로 바꾼다.
- 입력: 데이터셋 namespace, name, facets(symlinks)
- 동작: `extractCandidates`가 symlink 후보를 먼저, 데이터셋 이름 후보를 나중에 넣는다. 3단 이상의 점 이름은 그대로 후보가 된다 (`isDotForm`, 207-214행).
- 출력: 중복을 뺀 후보 목록. 카탈로그 정보는 이름 문자열 안에만 있다.
- 이슈 관계: 전제가 되는 곳. 3단 이름이면 resolver가 `parts[length-3]`에서 `database`를 얻는다. 여기는 고칠 필요가 없을 가능성이 높다.

### openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageEntityCreator.java

- 종류: 서비스 클래스
- 역할: 기존 테이블이 없을 때 네임스페이스에 매핑된 서비스 아래에 database, schema, table을 권한 검사 후 만든다. 컬럼이 없으면 만들지 않고, 실패하면 이미 만든 것을 되돌린다.
- 입력: `TableLocation(service, database, schema, table)`, facets, `createdBy`
- 동작: `createUnderService` → `createUnderDatabase` → `createValidated`에서 `findOrCreateDatabase`, `findOrCreateSchema`, `findOrCreateTable`을 부른다 (`OpenLineageEntityCreator.java:154-251`).
- 출력: `Resolved(table ref)` 또는 `Unresolved(reason)`
- 이슈 관계: 고치면 영향을 받는 곳. resolver가 잘못된 테이블을 찾으면 여기에 도달하지 못한다. 고친 뒤에는 `catalog_b` 테이블이 이 경로로 만들어진다. `tableLocation`(`OpenLineageEntityResolver.java:253-260`)이 3단 이름에서 `catalog_b`를 database로 넘기므로 그대로 만들 수 있다.

### openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageMapper.java

- 종류: 서비스 클래스
- 역할: OpenLineage 실행 이벤트를 `AddLineage` 엣지 목록으로 바꾼다. 풀리지 않은 데이터셋과 job은 응답용으로 모은다.
- 입력: `OpenLineageRunEvent`, `updatedBy`
- 동작: `planEvent`가 입력과 출력을 `resolveDataset`으로 풀고, `buildEdges`가 출력 × 입력의 모든 쌍에 대해 엣지를 만든다 (`OpenLineageMapper.java:174-192`). 입력과 출력이 같은 엔티티인지 검사하지 않는다.
- 출력: `OpenLineageEventPlan`
- 이슈 관계: 증상이 드러나는 곳. 자기 자신으로 가는 엣지를 그대로 만든다. 원인은 resolver에 있다.

### openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageNamespaceMapping.java

- 종류: 설정 조회 클래스
- 역할: `namespaceToServiceMapping` 설정에서 네임스페이스에 연결된 서비스 이름을 찾는다. 정확히 같은 키를 먼저 보고, 없으면 가장 긴 접두사를 쓴다.
- 입력: namespace 문자열
- 동작: `serviceFor(namespace)`가 `Optional<String>`을 돌려준다.
- 이슈 관계: 전제가 되는 곳. 재현 조건에서 이 매핑이 있어서 `resolveViaNamespaceMapping`의 와일드카드 조회가 실행된다.

### openmetadata-service/src/main/java/org/openmetadata/service/resources/lineage/OpenLineageResource.java

- 종류: REST 리소스
- 역할: `POST /api/v1/openlineage/lineage` 진입점이다. 설정을 읽고 resolver와 mapper를 만든 뒤 이벤트를 처리한다.
- 이슈 관계: 진입점. 고칠 필요는 없다.

### openmetadata-service/src/test/java/org/openmetadata/service/openlineage/OpenLineageEntityResolverTest.java

- 종류: 단위 테스트
- 역할: resolver의 조회 순서, 모호한 일치 경고, 3단 이름 우선순위를 검증한다. 예: `resolveTable_threePartSymlink_prefersDatabaseQualifiedMatch`(1179행), `resolveTable_glueSymlinkNoAccountScopedTable_fallsBackToSuffixMatch`(1551행), `resolveTable_multipleSuffixMatches_logsAmbiguityWarning`(1618행).
- 이슈 관계: 함께 고칠 곳. 고칠 때 database가 있는 이름의 fallback 동작을 기대하는 기존 테스트가 달라질 수 있고, 카탈로그가 다른 경우를 검증하는 새 테스트가 필요하다. 이 테스트는 이번 분석에서 일부만 읽었다.

## 추가로 확인할 점

- `resolveTable_glueSymlinkNoAccountScopedTable_fallsBackToSuffixMatch` 등 기존 테스트가 `database`가 있는데도 `schema.table` 접미사 fallback을 기대하는지 확인하지 못했다. Glue ARN의 계정 ID 같은 database는 실제 database와 다를 수 있어서, fallback을 완전히 없애면 이 경우가 깨질 수 있다 (추정).
- 이슈가 말한 "두 테이블이 모두 없을 때"가 입력이 먼저 만들어진 뒤 출력이 그 테이블로 해석되는 흐름이라는 점은 코드에서 따라가 확인했다. 실제로 실행해 보지는 않았다.
- 이슈 5단계는 `.%.%`와 `schema` 사이에 `.`이 빠진 것이 의도인지 오타인지 알 수 없다 (추정: 오타 가능성이 높다). 이 패턴을 고쳐도 마지막 `schema.table` 접미사 fallback이 같은 증상을 만들 수 있다.
- `tableCache`가 `namespace/name` 키에 잘못 해석된 참조를 저장하므로, 같은 resolver 인스턴스 안에서는 이후 같은 이름 조회도 같은 잘못된 테이블을 돌려준다. resolver는 요청마다 새로 만들어진다 (`createMapper`).
- `OpenLineageMapper.buildEdges`에서 입력과 출력이 같은 엔티티일 때 엣지를 건너뛰는 방어 로직의 필요 여부는 결정하지 않았다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageEntityResolver.java: 데이터셋을 테이블로 해석하는 핵심 클래스. 이슈 원인이 있는 곳
- openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageDatasetNameNormalizer.java: 데이터셋 이름을 `[catalog.]schema.table` 후보로 바꾼다
- openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageEntityCreator.java: 없는 테이블, 스키마, database를 만든다
- openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageMapper.java: 이벤트를 lineage 엣지로 바꾼다
- openmetadata-service/src/main/java/org/openmetadata/service/openlineage/OpenLineageNamespaceMapping.java: 네임스페이스에서 서비스 이름을 찾는다
- openmetadata-service/src/main/java/org/openmetadata/service/resources/lineage/OpenLineageResource.java: REST 진입점
- openmetadata-service/src/test/java/org/openmetadata/service/openlineage/OpenLineageEntityResolverTest.java: resolver 단위 테스트
- openmetadata-service/src/test/java/org/openmetadata/service/openlineage/OpenLineageMapperTest.java: mapper 단위 테스트
