## 문제

데이터 품질 대시보드에서 데이터 제품(Data Product)으로 필터를 걸면 "Test Case Status" 섹션(상태별 영역 차트 패널)이 성공·중단·실패 모두 0으로 나온다. "Test Case Results" 파이 카드를 포함한 다른 패널은 같은 필터에서도 값이 나오고, 필터를 지우면 "Test Case Status"도 정상 값이 나온다. 색인을 다시 만들어도 같다.

## 문제 원인

UI 는 데이터 제품 필터를 위젯마다 다른 검색 인덱스와 다른 필드 경로로 보낸다. 서버는 그중 한 인덱스(`testCaseResult`)의 문서에 데이터 제품 정보를 아예 넣지 않는다. 두 단계가 이어진 원인이다.

1. **UI 쿼리 (필드 경로가 인덱스마다 다름)**
   - "Test Case Results" 파이 카드(`TestCaseStatusPieChartWidget`)는 `fetchTestCaseSummary` → `buildDataQualityDashboardFilters` 로 `testCase` 인덱스를 조회하고 필터 필드는 `dataProducts.fullyQualifiedName` 이다 (`DataQualityPureUtils.ts:466-480`, `:634-636`, `dataQualityDashboardAPI.ts:78-96`).
   - "Test Case Status" 의 영역 차트(`TestCaseStatusAreaChartWidget`)는 `fetchTestCaseStatusMetricsByDays` 로 `testCaseResult` 인덱스를 조회하고 필터 필드는 `testCase.dataProducts.fullyQualifiedName` 이다 (`dataQualityDashboardAPI.ts:243-296`, 특히 `:257-261`, `:291`).
2. **서버 색인 (`testCaseResult` 문서에 dataProducts 없음) [이슈 지점]**
   - `TestCaseResultIndex.buildSearchIndexDocInternal` 은 테스트 케이스를 `"testSuites,testSuite,testDefinition,entityLink,owners,tags,domains"` 필드로만 읽는다. `dataProducts` 가 없다 (`TestCaseResultIndex.java:56-61`).
   - 부모 테이블도 `"database,databaseSchema,service,certification,tags,domains"` 로만 읽고, 문서에 복사하는 `parentFields` 에도 dataProducts 가 없다 (`TestCaseResultIndex.java:118-122`, `:156-167`).
   - 그래서 `testCase` 맵에는 `dataProducts` 가 없고, `testCase.dataProducts.fullyQualifiedName` 조건은 어떤 결과 문서와도 맞지 않는다. 매핑 `test_case_result_index_mapping.json` 의 `testCase` 객체에도 `dataProducts` 속성이 없다 (`:189-` 이후 `owners`, `domains`, `tags` 만 있음).
   - 반면 `testCase` 인덱스는 `TestCaseIndex.setParentRelationships` 가 연결된 테이블의 dataProducts 를 문서에 넣고 (`TestCaseIndex.java:151-156`), 매핑에도 `dataProducts` 가 있다 (`test_case_index_mapping.json:401-448`). 그래서 파이 카드는 정상이다.
   - 색인을 다시 만들어도 같은 `buildSearchIndexDocInternal` 이 문서를 만들기 때문에 고쳐지지 않는다.

## 결과

데이터 제품으로 필터를 건 대시보드(`/data-quality/dashboard`, 데이터 제품의 Data Observability 탭)에서 "Test Case Status" 의 성공·실패·중단 영역 차트가 항상 0(또는 빈 차트)으로 표시되어, 같은 화면의 "Test Case Results" 카드 수치와 모순된다. 데이터 제품 단위의 품질 추이를 볼 수 없다. 도메인 등 다른 필터는 `testCase.domains` 가 색인돼 있어 영향이 없다.

## 모듈 관계

- DataQualityProvider.tsx / useDataQualityDashboardFilters.ts → DqDashboardSectionContent.component.tsx: URL 의 `dataProductFqn` 을 `dataProductFqns` 필터로 바꿔 섹션에 전달
- DqDashboardSectionContent.component.tsx → TestCaseStatusPieChartWidget.component.tsx: "Test Case Results" 파이 카드 렌더 (정상)
- DqDashboardSectionContent.component.tsx → TestCaseStatusAreaChartWidget.component.tsx: "Test Case Status" 섹션의 상태별 영역 차트 렌더
- TestCaseStatusPieChartWidget.component.tsx → dataQualityDashboardAPI.ts `fetchTestCaseSummary`: `testCase` 인덱스 집계 호출
- TestCaseStatusAreaChartWidget.component.tsx → dataQualityDashboardAPI.ts `fetchTestCaseStatusMetricsByDays`: `testCaseResult` 인덱스 집계 호출
- dataQualityDashboardAPI.ts → DataQualityPureUtils.ts `buildMustEsFilterForDataProducts`: 필드 접두어(`''` 또는 `'testCase.'`)로 데이터 제품 term 필터 생성
- dataQualityDashboardAPI.ts → testAPI.ts `getDataQualityReport` (dataQualityReportBatcher 경유): `/dataQuality/testSuites/dataQualityReport` 로 집계 요청 (추정: 서버 리소스 경로는 읽지 않음)
- SearchRepository(색인 쓰기) → TestCaseResultIndex.java: `testCaseResult` 문서 생성 [이슈 지점]
- TestCaseIndex.java → TestSuiteIndex.addTestSuiteParentEntityRelations: 연결된 테이블을 `domains,certification,dataProducts` 로 읽어 dataProducts 를 `testCase` 문서에 복사 (정상 비교 대상)
- TestCaseResultIndex.java → TestCaseResultDomains.java: 테이블·테스트 케이스 변경 시 결과 문서의 `domains`, 부모 필드를 update-by-query 로 재조정 (dataProducts 는 대상 아님)

## 동작 흐름

1. 사용자가 대시보드에서 데이터 제품 필터를 건다. `DataQualityProvider`/`useDataQualityDashboardFilters` 가 `dataProductFqns: [fqn]` 을 만든다 (`DataQualityProvider.tsx:128-130`).
2. `DqDashboardSectionContent` 가 각 위젯에 `chartFilter` 를 내려 보낸다.
3. "Test Case Results" 파이 카드: `fetchTestCaseSummary` → `testCase` 인덱스에 `dataProducts.fullyQualifiedName = fqn` 조건 → `TestCaseIndex` 가 넣어 둔 dataProducts 와 맞아 결과가 나온다.
4. "Test Case Status" 영역 차트: `fetchTestCaseStatusMetricsByDays` → `testCaseResult` 인덱스에 `testCase.dataProducts.fullyQualifiedName = fqn` 조건을 `must` 에 넣는다.
5. `testCaseResult` 문서는 `TestCaseResultIndex` 가 만들었고 `testCase.dataProducts` 가 없다. [증상 발생] 조건에 맞는 문서가 0건이라 `date_histogram` 버킷이 비어 위젯이 `[]` → 최신 값 0 을 그린다 (`TestCaseStatusAreaChartWidget.component.tsx:61-76`).
6. 필터를 지우면 4번의 데이터 제품 조건이 빠져 전체 문서가 집계되므로 실제 값이 나온다.

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/search/indexes/TestCaseResultIndex.java
- 종류: 검색 문서 빌더(record, `SearchIndex` 구현)
- 역할: 테스트 케이스 결과 한 건을 `testCaseResult` 인덱스 문서로 바꾼다. 결과 문서 안에 `testCase` 객체, 테이블의 `domains`, `database`, `service`, `certification` 등 부모 정보를 비정규화해 넣는다.
- 입력: `TestCaseResult` (testCaseFQN, 타임스탬프, 상태)
- 동작: 테스트 케이스를 읽어(필드 목록 고정) `testCase` 맵으로 넣고, 부모 테이블을 읽어 `parentFields` 와 `domains` 를 붙인다.
- 출력: ES/OS 문서 맵
- 이슈 관계: **고칠 곳.** 테스트 케이스와 테이블을 읽을 때 `dataProducts` 를 요청하지 않아 `testCase.dataProducts` 가 문서에 없다.

```java
56    TestCase testCase =
57        Entity.getEntityByName(
58            Entity.TEST_CASE,
59            testCaseResult.getTestCaseFQN(),
60            "testSuites,testSuite,testDefinition,entityLink,owners,tags,domains",   // dataProducts 없음
61            Include.ALL);
...
118    return Entity.getEntityByName(
119        Entity.TABLE,
120        entityLink.getEntityFQN(),
121        "database,databaseSchema,service,certification,tags,domains",             // dataProducts 없음
122        Include.ALL);
```

### openmetadata-service/src/main/java/org/openmetadata/service/search/indexes/TestCaseIndex.java
- 종류: 검색 문서 빌더
- 역할: `testCase` 인덱스 문서를 만든다.
- 동작: 테스트 케이스 자신에게 dataProducts 가 없고 연결 테이블에 있으면 테이블 것을 문서에 복사한다.
- 이슈 관계: 정상 동작하는 비교 대상. 같은 방식이 `TestCaseResultIndex` 에는 없다.

```java
151    if (nullOrEmpty(testCase.getDataProducts())
152        && linkedTable != null
153        && !nullOrEmpty(linkedTable.getDataProducts())) {
154      doc.put(
155          Entity.FIELD_DATA_PRODUCTS, getEntitiesWithDisplayName(linkedTable.getDataProducts()));
156    }
```

### openmetadata-spec/src/main/resources/elasticsearch/en/test_case_result_index_mapping.json (ko, jp, ru, zh 동일 구조)
- 종류: 검색 인덱스 매핑
- 역할: `testCaseResult` 인덱스 필드 타입 정의. `testCase` 객체 아래 `owners`(nested), `domains`, `tags`(nested) 등이 정의돼 있다 (`:189-`).
- 이슈 관계: **고칠 곳.** `testCase.dataProducts.fullyQualifiedName` 을 keyword 로 정의한 속성이 없다. 새 속성을 넣으면 기존 인덱스에는 매핑 버전 갱신과 재색인이 필요하다 (추정).

### openmetadata-ui/src/main/resources/ui/src/rest/dataQualityDashboardAPI.ts
- 종류: REST 클라이언트
- 역할: 대시보드 위젯별 집계 요청(`getDataQualityReport`)을 만든다.
- 동작: `fetchTestCaseStatusMetricsByDays` 는 `testCaseResult` 인덱스에 `testCase.` 접두어를 붙여 데이터 제품 필터를 만든다. 이 UI 코드는 의도한 대로 동작하며, 인덱스에 필드가 없는 것이 원인이다.

```ts
257  if (filters?.dataProductFqns && filters.dataProductFqns.length > 0) {
258    mustFilter.push(
259      buildMustEsFilterForDataProducts(filters.dataProductFqns, 'testCase.')
260    );
261  }
...
291    index: 'testCaseResult',
```

### openmetadata-ui/src/main/resources/ui/src/utils/DataQuality/DataQualityPureUtils.ts
- 종류: 유틸
- 역할: ES 필터 절 생성. `buildMustEsFilterForDataProducts(fqns, prefix)` 가 `${prefix}dataProducts.fullyQualifiedName` 에 `term` 을 만든다.
- 이슈 관계: 쓰는 쪽. 서버 필드가 생기면 그대로 동작한다.

```ts
466 export const buildMustEsFilterForDataProducts = (
467   dataProductFqns: string[],
468   testCaseFieldPrefix = ''
469 ) => {
470   const field = `${testCaseFieldPrefix}dataProducts.fullyQualifiedName`;
```

### openmetadata-service/src/main/java/org/openmetadata/service/search/TestCaseResultDomains.java
- 종류: 검색 색인 동기화 서비스
- 역할: 테이블·테스트 케이스·스키마·DB·서비스의 도메인이나 위치가 바뀌면 결과 문서의 `domains`, `testCase.domains`, `entityFQN`, 부모 필드를 update-by-query 로 다시 맞춘다 (`REPLACE_SCOPE` 스크립트, `:56-90`).
- 이슈 관계: 고칠 때 함께 볼 곳. 문서에 `testCase.dataProducts` 를 새로 넣는다면, 데이터 제품 할당이 바뀔 때 기존 결과 문서도 갱신되도록 `Scope` 에 포함해야 한다 (추정).

### openmetadata-service/src/main/java/org/openmetadata/service/search/SearchRepository.java
- 종류: 검색 색인 저장소
- 이슈 관계: 데이터 제품 삭제 시 `dataProducts.id` 로 최상위 필드만 정리한다 (`:6343-6348`). `testCase.dataProducts` 처럼 중첩 경로는 대상이 아니다 (추정).

### openmetadata-ui/src/main/resources/ui/src/components/DataQuality/ChartWidgets/TestCaseStatusAreaChartWidget/TestCaseStatusAreaChartWidget.component.tsx
- 종류: 컴포넌트
- 역할: 상태 하나(성공/실패/중단)의 일별 건수를 영역 차트와 최신 값으로 보여준다.
- 동작: 응답 `data` 를 `timestamp`, `count`(`testCase.fullyQualifiedName` cardinality)로 바꾼다. 결과가 비면 최신 값 0.
- 이슈 관계: 증상이 보이는 곳. 코드는 정상이다.

### openmetadata-ui/src/main/resources/ui/src/components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget/TestCaseStatusPieChartWidget.component.tsx
- 종류: 컴포넌트
- 역할: 상태별 비율 파이 차트("Test Case Results"). `testCase` 인덱스를 쓰므로 데이터 제품 필터에서도 정상이다.
- 이슈 관계: 비교 대상.

## 추가로 확인할 점

- 라이브 인덱스에서 `testCaseResult` 문서의 `testCase.dataProducts` 가 실제로 비어 있는지, `testCaseResult` 매핑이 `dynamic` 인지 `strict` 인지는 코드만으로 확인하지 못했다 (추정).
- 대시보드 위젯이 부르는 서버 집계 엔드포인트(`dataQualityReport`)가 `testCaseResult` 인덱스 집계에서 별도의 필드 변환을 하는지 읽지 않았다.
- 데이터 제품 할당·해제 이벤트가 `testCaseResult` 문서를 갱신하는 경로가 있는지(`SearchRepository`, `TestCaseResultDomains`) 정확한 호출 지점을 확인하지 못했다.
- 대안으로 UI 에서 `testCaseResult` 인덱스 쿼리에 맞는 필드(예: 문서 최상위 필드 추가)를 쓰는 방법도 있으나, 서버 문서에 필드가 없다는 점은 같다.
- `testCaseResult` 를 같은 필드 경로로 쓰는 다른 호출처(`fetchCountOfIncidentStatusTypeByDays`, `fetchIncidentTimeMetrics` 는 `testCaseResolutionStatus` 인덱스)도 `testCase.dataProducts` 를 쓴다. `TestCaseResolutionStatusIndex` 가 dataProducts 를 넣는지는 읽지 않았다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/search/indexes/TestCaseResultIndex.java — 결과 문서 생성, dataProducts 누락 지점
- openmetadata-service/src/main/java/org/openmetadata/service/search/indexes/TestCaseIndex.java — dataProducts 를 테이블에서 상속해 넣는 정상 예
- openmetadata-service/src/main/java/org/openmetadata/service/search/indexes/TestSuiteIndex.java — `addTestSuiteParentEntityRelations` 가 테이블을 dataProducts 포함해 읽음 (`:88`)
- openmetadata-service/src/main/java/org/openmetadata/service/search/TestCaseResultDomains.java — 결과 문서의 도메인·부모 필드 재조정
- openmetadata-service/src/main/java/org/openmetadata/service/search/SearchRepository.java — 데이터 제품 참조 정리 (`:6343`)
- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/TestCaseRepository.java — 테이블을 `dataProducts` 포함 필드로 일괄 로드 (`:354-365`)
- openmetadata-spec/src/main/resources/elasticsearch/en/test_case_result_index_mapping.json — `testCase.dataProducts` 매핑 없음
- openmetadata-spec/src/main/resources/elasticsearch/en/test_case_index_mapping.json — `dataProducts` 매핑 있음 (`:401-448`)
- openmetadata-ui/src/main/resources/ui/src/rest/dataQualityDashboardAPI.ts — 위젯별 집계 요청과 필터 구성
- openmetadata-ui/src/main/resources/ui/src/utils/DataQuality/DataQualityPureUtils.ts — `buildMustEsFilterForDataProducts`, `buildDataQualityDashboardFilters`
- openmetadata-ui/src/main/resources/ui/src/pages/DataQuality/DataQualityProvider.tsx — URL 의 데이터 제품을 `dataProductFqns` 로 변환 (`:128-130`)
- openmetadata-ui/src/main/resources/ui/src/components/DataQuality/ChartWidgets/TestCaseStatusAreaChartWidget/TestCaseStatusAreaChartWidget.component.tsx — 증상이 보이는 영역 차트
- openmetadata-ui/src/main/resources/ui/src/components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget/TestCaseStatusPieChartWidget.component.tsx — 정상 동작하는 파이 카드
- openmetadata-ui/src/main/resources/ui/src/components/DataQuality/DataQualityDashboard/DqDashboardSectionContent.component.tsx — 위젯을 섹션에 배치
