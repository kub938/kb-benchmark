## 문제

Data Insights 에서 팀 필터를 고르고 "Most Viewed Data Assets" 차트(`MostViewedEntities`)를 조회하면 항상 빈 결과가 나온다. `GET /api/v1/analytics/dataInsights/charts/aggregate?dataInsightChartName=MostViewedEntities&team=sales` 는 200 으로 응답하지만 집계 버킷이 없다. Elasticsearch, OpenSearch 모두 같다. 팀 필터를 쓰는 `MostActiveUsers` 는 정상이다.

## 문제 원인

원인은 한 곳이다. 팀 필터가 모든 차트에 같은 필드(`data.team`)로 걸린다.

1. `DataInsightChartRepository.SUPPORTS_TEAM_FILTER` 에 `MostViewedEntities` 가 들어 있어 팀 필터가 적용된다 (`DataInsightChartRepository.java:49-57`).
2. `buildSearchRequest` 는 차트 종류와 관계없이 `terms` 쿼리를 `DATA_TEAM`(`"data.team"`) 필드에 `must` 로 건다 (`ElasticSearchDataInsightAggregatorManager.java:379-393`, `OpenSearchDataInsightAggregatorManager.java:372-386`).
3. 그런데 `MostViewedEntities` 가 집계하는 문서는 `WebAnalyticEntityViewReportData` 이고, 이 스키마에는 `team` 필드가 없다. `owner`, `ownerId`, `entityFqn`, `views` 등만 있다 (`webAnalyticEntityViewReportData.json:8-44`). `team` 은 `WebAnalyticUserActivityReportData`(`MostActiveUsers` 가 쓰는 문서)에만 있다 (`webAnalyticUserActivityReportData.json:17-20`).
4. 따라서 `data.team` 조건에 맞는 문서가 없고, `must` 이므로 결과가 전부 사라진다. 오류가 아니라 빈 집계다.
5. 이 상황을 다루려던 흔적으로 `USES_OWNER_FIELD_FOR_TEAM_FILTER = ["MostViewedEntities", "PageViewsByEntities"]` 상수가 있지만, 코드 어디에서도 참조되지 않는다 (`DataInsightChartRepository.java:59-60`, 전체 검색 결과 정의 1건뿐). 즉 소유자 필드(`data.owner`)로 필터하는 분기가 없다.

참고로 소유자 값은 `WebAnalyticsEntityViewProcessor` 가 엔티티의 첫 번째 소유자 이름만 `owner` 에 넣는다 (`WebAnalyticsEntityViewProcessor.java:111-126`). 소유자가 팀이면 `owner` 에 팀 이름이 들어가므로 `data.owner` 로 필터하면 "팀이 직접 소유한 자산" 이라는 기대 동작과 맞는다. 소유자가 여럿이면 첫 번째만 저장된다 (한계).

## 결과

팀 필터를 선택한 사용자는 소유 자산의 조회 데이터가 있어도 항상 빈 차트를 보게 되고, 데이터가 없다고 오해한다. 에러가 없어 발견하기 어렵다. `PageViewsByEntities` 는 `SUPPORTS_TEAM_FILTER` 에 없어서 팀 필터가 무시된다 (이슈 범위 밖).

## 모듈 관계

- DataInsightChartResource.listDataInsightChartResult → SearchRepository.listDataInsightChartResult: `team` 쿼리 파라미터를 그대로 전달 (`DataInsightChartResource.java:531-597`, `SearchRepository.java:7467-7481`)
- SearchRepository → ElasticSearchClient / OpenSearchClient: `searchClient.listDataInsightChartResult` 로 위임 (`ElasticSearchClient.java:843-854`, `OpenSearchClient.java:839-850`)
- ElasticSearchClient → ElasticSearchDataInsightAggregatorManager.buildSearchRequest: `team` 필터 쿼리 생성 [이슈 지점]
- OpenSearchClient → OpenSearchDataInsightAggregatorManager.buildSearchRequest: 같은 로직 복제 [이슈 지점]
- ElasticSearchDataInsightAggregatorManager.buildSearchRequest → DataInsightChartRepository: `SUPPORTS_TEAM_FILTER`, `DATA_TEAM`, `DATA_OWNER` 상수 참조 [이슈 지점]
- ElasticSearchDataInsightAggregatorManager → ElasticSearchMostViewedEntitiesAggregator → MostViewedEntitiesAggregator: 집계 결과를 `MostViewedEntities` 로 변환 (OpenSearch 도 대응하는 `OpenSearchMostViewedEntitiesAggregator`)
- WebAnalyticsEntityViewProcessor → (di-data-assets 계열 report data 인덱스): `WebAnalyticEntityViewReportData` 를 만들어 저장, `team` 필드는 채우지 않음
- webAnalyticEntityViewReportData.json → WebAnalyticEntityViewReportData: 문서 스키마 (`team` 없음)

## 동작 흐름

1. 사용자가 Data Insights 화면에서 팀 `sales` 를 선택한다.
2. 화면이 `dataInsightChartName=MostViewedEntities&team=sales` 로 API 를 호출한다.
3. `DataInsightChartResource.listDataInsightChartResult` 가 권한을 확인하고 `searchRepository.listDataInsightChartResult` 를 호출한다.
4. 검색 클라이언트(ES/OS)의 `dataInsightAggregatorManager.listDataInsightChartResult` 가 `buildSearchRequest` 를 호출한다.
5. `SUPPORTS_TEAM_FILTER.contains("MostViewedEntities")` 가 true 이므로 `terms(data.team in [sales])` 를 `must` 에 추가한다. [증상 발생]
6. 대상 인덱스(entity view report data) 문서에는 `data.team` 이 없어 매칭 0건이다.
7. `entityFqn` terms 집계(size 10)의 버킷이 비어 `MostViewedEntitiesAggregator.aggregate()` 가 빈 리스트를 반환한다.
8. 200 응답과 빈 차트가 표시된다. [증상 발생]

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/search/elasticsearch/ElasticSearchDataInsightAggregatorManager.java

- 종류: 서비스(검색 클라이언트 매니저)
- 역할: Data Insight 차트용 ES 쿼리를 만들고 실행해 결과를 변환한다.
- 입력: `team`, `tier`, `startTs`, `endTs`, `dataInsightChartName`, `queryFilter`, `dataReportIndex`
- 동작: 차트가 `SUPPORTS_TEAM_FILTER` 에 있으면 `data.team` 에 terms 쿼리를 건다. 쉼표로 나눈 여러 팀을 `terms` 로 넣으므로 OR 의미다. `MOST_VIEWED_ENTITIES` 는 `data.entityFqn` terms 집계 + `data.owner` 등 하위 집계다.
- 출력: `SearchRequest`, 이후 `DataInsightChartResult`
- 이슈 관계: 고칠 곳. 차트별로 팀 필터 필드를 달리해야 한다.

```java
379    if (team != null
380        && DataInsightChartRepository.SUPPORTS_TEAM_FILTER.contains(dataInsightChartName.value())) {
381      List<String> teamArray = Arrays.asList(team.split("\\s*,\\s*"));
...
385      Query teamQuery =
386          Query.of(
387              q ->
388                  q.terms(
389                      t ->
390                          t.field(DataInsightChartRepository.DATA_TEAM)
391                              .terms(tv -> tv.value(teamValues))));
392      boolQueryBuilder.must(teamQuery);
```
390행이 `MostViewedEntities` 에도 `data.team` 을 쓰는 문제 줄이다.

### openmetadata-service/src/main/java/org/openmetadata/service/search/opensearch/OpenSearchDataInsightAggregatorManager.java

- 종류: 서비스. ES 매니저와 같은 구조의 복제본.
- 이슈 관계: 고칠 곳. 372-386행에 같은 `data.team` 필터가 있다. 두 파일을 함께 고쳐야 한다.

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/DataInsightChartRepository.java

- 종류: 리포지토리(필드 이름과 차트별 지원 필터 상수)
- 역할: 차트 집계에서 쓰는 필드 이름 상수와 차트별 필터 지원 목록.
- 이슈 관계: 고칠 곳(또는 상수 활용). `USES_OWNER_FIELD_FOR_TEAM_FILTER` 가 정의만 있고 사용되지 않는다.

```java
49  public static final List<String> SUPPORTS_TEAM_FILTER =
50      Arrays.asList(..., "MostActiveUsers", "MostViewedEntities");
59  public static final List<String> USES_OWNER_FIELD_FOR_TEAM_FILTER =
60      Arrays.asList("MostViewedEntities", "PageViewsByEntities");
```

### openmetadata-service/src/main/java/org/openmetadata/service/dataInsight/MostViewedEntitiesAggregator.java

- 종류: 집계 결과 변환기(추상 클래스)
- 역할: `entityFqn` 버킷에서 `pageViews`, `owners`, `entityType`, `entityHref` 를 읽어 `MostViewedEntities` 목록을 만든다.
- 이슈 관계: 전제. 필터 때문에 버킷이 비면 빈 리스트가 된다. 고칠 필요는 없다. ES/OS 구현체는 `ElasticSearchMostViewedEntitiesAggregator`, `OpenSearchMostViewedEntitiesAggregator`.

### openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/insights/workflows/webAnalytics/processors/WebAnalyticsEntityViewProcessor.java

- 종류: 앱 워크플로 프로세서
- 역할: 조회 이벤트를 엔티티별 `WebAnalyticEntityViewReportData` 로 집계한다.
- 동작: 엔티티의 `getOwners()` 첫 항목의 이름을 `owner`, id 를 `ownerId` 에 설정한다. 조회자가 소유자 본인이면 이벤트를 건너뛴다.
- 이슈 관계: 전제. 이 문서에는 `team` 이 없고 `owner` 만 있다.

```java
111          Optional<List<EntityReference>> oEntityOwners = Optional.ofNullable(entity.getOwners());
114          if (oEntityOwners.isPresent() && !oEntityOwners.get().isEmpty()) {
115            EntityReference entityOwner = oEntityOwners.get().get(0);
124            webAnalyticEntityViewReportData.setOwnerId(entityOwner.getId().toString());
125            webAnalyticEntityViewReportData.setOwner(entityOwner.getName());
```

### openmetadata-spec/src/main/resources/json/schema/analytics/reportDataType/webAnalyticEntityViewReportData.json

- 종류: JSON 스키마
- 역할: 엔티티 조회 리포트 문서 형태. `owner`, `ownerId`, `views`, `entityFqn`, `entityHref`, `entityTier` 등.
- 이슈 관계: 전제. `team` 필드가 없다는 것이 원인의 근거.

## 추가로 확인할 점

- 실제 인덱스 매핑에서 `data.owner` 가 keyword 로 매핑되어 terms 쿼리가 정확히 일치하는지 (매핑 파일은 읽지 않음, 추정).
- 소유자가 여러 명인 자산은 첫 소유자만 `owner` 에 저장되므로, "그중 하나라도 소유한 자산" 기대가 여러 소유자 케이스까지 충족하는지. `ownerId` 를 쓸지 여부는 결정 필요.
- 필터를 owner 로 바꿀 때 소유자가 팀인 경우만 의도되는지(사용자 소유 자산 제외 여부).
- 프론트엔드가 팀 필터에 어떤 값(이름 vs FQN)을 보내는지 확인하지 않았다 (이름이라고 추정).
- `PageViewsByEntities` 는 `SUPPORTS_TEAM_FILTER` 에 없어 팀 필터가 무시된다. 이슈 범위 밖.
- 기존 테스트: `DataInsightReportAccessTest`, `DataInsightSnapshotAccessIT` 에 `MostViewedEntities` 언급이 있으나 팀 필터 테스트 여부는 읽지 않았다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/search/elasticsearch/ElasticSearchDataInsightAggregatorManager.java: ES 쿼리 빌더, 팀 필터 적용 지점
- openmetadata-service/src/main/java/org/openmetadata/service/search/opensearch/OpenSearchDataInsightAggregatorManager.java: OS 쪽 같은 로직
- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/DataInsightChartRepository.java: 필드 상수, `SUPPORTS_TEAM_FILTER`, 미사용 `USES_OWNER_FIELD_FOR_TEAM_FILTER`
- openmetadata-service/src/main/java/org/openmetadata/service/dataInsight/MostViewedEntitiesAggregator.java: 결과 변환
- openmetadata-service/src/main/java/org/openmetadata/service/search/elasticsearch/dataInsightAggregators/ElasticSearchMostViewedEntitiesAggregator.java: ES 버킷 접근 구현
- openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/insights/workflows/webAnalytics/processors/WebAnalyticsEntityViewProcessor.java: 조회 문서 생성, owner 채움
- openmetadata-service/src/main/java/org/openmetadata/service/resources/datainsight/DataInsightChartResource.java: REST 진입점
- openmetadata-spec/src/main/resources/json/schema/analytics/reportDataType/webAnalyticEntityViewReportData.json: `team` 없는 스키마
- openmetadata-spec/src/main/resources/json/schema/analytics/reportDataType/webAnalyticUserActivityReportData.json: `team` 이 있는 스키마(MostActiveUsers)
