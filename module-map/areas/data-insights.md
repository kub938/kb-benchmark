# 영역: data-insights

Data insights, KPIs, report data, web analytics.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:apps/bundles/insights
데이터 인사이트 앱. DataInsightsApp 이 데이터 스트림과 백필 워크플로를 실행하고, DataInsightsReportApp 이 KPI 결과와 소유권·설명·티어 리포트를 보낸다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataInsightsApp.java); 새 이름: getDataAssetTypes, isAliasedFromLiveIndex
- 이어진 모듈: service:jdbi3, service:apps/scheduler, service:exception, service:search

## service:apps/bundles/insights/processors
CreateReportDataProcessor. 데이터 인사이트 리포트 데이터를 생성하는 처리 단계로 통계를 갱신한다.
- 파일 1개
- 이어진 모듈: schema:system, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/webAnalytics, service:exception

## service:apps/bundles/insights/search
데이터 인사이트 검색 설정. DataInsightsSearchInterface 가 인덱스 매핑과 템플릿을 읽어 만들고 EntityIndexMap, IndexTemplate 이 구성을 담는다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(DataInsightsSearchConfiguration.java, DataInsightsSearchInterface.java, EntityIndexMap.java, IndexTemplate.java); 새 이름: MappingFields, prepareDataAssetTemplates, updateDataAssetsDataStream, isMappingConflict, forDataStream
- 이어진 모듈: service:apps/bundles/insights/search/opensearch, service:apps/bundles/insights/workflows/dataAssets, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:dataInsight/custom

## service:apps/bundles/insights/search/elasticsearch
ElasticSearchDataInsightsClient. Elasticsearch 에 컴포넌트·인덱스 템플릿과 데이터 자산 데이터 스트림을 만들고 삭제한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ElasticSearchDataInsightsClient.java); 새 이름: getResourcePath, putWriteIndexMapping, rolloverDataStream
- 이어진 모듈: service:apps/bundles/insights, service:apps/bundles/insights/search, service:apps/bundles/insights/search/opensearch, openmetadata-spec/src/main/java/org/openmetadata/search

## service:apps/bundles/insights/search/opensearch
OpenSearchDataInsightsClient. OpenSearch 에 컴포넌트·인덱스 템플릿과 데이터 자산 데이터 스트림을 만들고 삭제한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(OpenSearchDataInsightsClient.java); 새 이름: getResourcePath, putWriteIndexMapping, rolloverDataStream
- 이어진 모듈: service:apps/bundles/insights/search, service:apps/bundles/insights, service:apps/bundles/insights/search/elasticsearch, service:search/opensearch

## service:apps/bundles/insights/sinks
ReportDataSink. 처리된 데이터 인사이트 결과를 리포트 데이터 레코드로 변환해 저장한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:system, service:, service:apps/bundles/insights/workflows/costAnalysis

## service:apps/bundles/insights/utils
TimestampUtils. 하루의 시작·끝 타임스탬프 계산과 날짜 문자열 변환, 일수 더하기·빼기를 제공한다.
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher, service:apps/bundles/insights, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/costAnalysis/processors

## service:apps/bundles/insights/workflows
데이터 인사이트 워크플로 공통 기반. DataInsightsWorkflow 인터페이스와 WorkflowStats 가 전체 건수와 실패, 단계별 통계를 집계한다.
- 파일 2개
- 이어진 모듈: service:apps/bundles/insights, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/dataAssets, service:apps/bundles/insights/workflows/webAnalytics

## service:apps/bundles/insights/workflows/costAnalysis
CostAnalysisWorkflow. 데이터베이스 서비스의 테이블 비용 분석 원본·집계 리포트 데이터를 만들고 기존 날짜의 기록을 삭제한다.
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/costAnalysis/processors, service:jdbi3, service:apps/bundles/insights, service:apps/bundles/insights/workflows

## service:apps/bundles/insights/workflows/costAnalysis/processors
비용 분석 처리기. DatabaseServiceTablesProcessor 가 테이블을 읽고 RawCostAnalysis 와 AggregatedCostAnalysis 처리기·집계기가 리포트 데이터를 만든다.
- 파일 4개
- 이어진 모듈: service:apps/bundles/insights/workflows/costAnalysis, schema:system, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:exception

## service:apps/bundles/insights/workflows/dataAssets
데이터 인사이트의 데이터 자산 워크플로. DataAssetsWorkflow 가 엔티티 버전별 스냅샷을 만들어 색인하고 DataInsightsExtensions 로 실행 단위 확장을 적용한다.
- 파일 3개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors, service:workflows/interfaces, service:, service:jdbi3

## service:apps/bundles/insights/workflows/dataAssets/processors
데이터 자산 처리기. DataInsightsEntityEnricherProcessor 가 엔티티를 보강하고 ElasticSearch·OpenSearch 처리기가 벌크 색인 작업을 만든다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataInsightsEntityEnricherProcessor.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps, service:apps/bundles/insights/workflows/dataAssets/processors/enricher, schema:system, service:apps/bundles/insights/workflows/dataAssets

## service:apps/bundles/insights/workflows/dataAssets/processors/enricher
데이터 인사이트 스냅샷 보강 파이프라인. EnrichmentPipeline 이 단계를 실행하고 VersionResolver, SnapshotMaterializer 가 버전 이력을 일별 스냅샷으로 펼친다.
- 파일 11개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps, service:apps/bundles/insights/workflows/dataAssets/processors, openmetadata-spec/src/main/java/org/openmetadata/schema, schema:type

## service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps
데이터 인사이트 스냅샷의 보강 단계 구현. 설명 통계, 소유자 이름과 팀, 태그·티어 출처, 커스텀 속성, 엔티티 상태 같은 필드를 스냅샷에 채운다.
- 파일 10개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher, service:apps/bundles/insights/workflows/dataAssets/processors, openmetadata-spec/src/main/java/org/openmetadata/schema, service:search

## service:apps/bundles/insights/workflows/webAnalytics
WebAnalyticsWorkflow. 웹 분석 이벤트를 읽어 엔티티 조회와 사용자 활동 리포트 데이터로 만들고 오래된 이벤트를 정리한다.
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/webAnalytics/processors, schema:analytics, service:apps/bundles/insights, service:apps/bundles/insights/workflows

## service:apps/bundles/insights/workflows/webAnalytics/processors
웹 분석 처리기. WebAnalyticsEntityViewProcessor 는 URL 별 엔티티 조회를, 사용자 활동 Processor 와 Aggregator 는 사용자별 활동을 집계한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WebAnalyticsUserActivityAggregator.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/insights/workflows/webAnalytics, schema:system, service:exception, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:apps/bundles/insights/workflows/webAnalytics/sources
PaginatedWebAnalyticEventDataSource. 웹 분석 이벤트를 커서와 keyset 방식으로 페이지 단위로 읽는 소스.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:analytics, schema:system, service:

## service:dataInsight
Data Insight 차트용 검색 집계기. 미사용 자산, 일간 활성 사용자, 가장 많이 본 엔티티, 페이지 조회수 등을 시간 버킷으로 집계한다.
- 파일 10개
- 이어진 모듈: service:search/elasticsearch/dataInsightAggregators, service:search/opensearch/dataInsightAggregator, schema:dataInsight/type, schema:dataInsight

## service:events/scheduled/template
Data Insight 이메일 보고서 템플릿 모델. 전체 자산 수 변화를 담는 DataInsightTotalAssetTemplate 과 설명, 소유자 KPI 를 담는 DataInsightDescriptionAndOwnerTemplate.
- 파일 2개
- 이어진 모듈: service:apps/bundles/insights, service:util/email

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 5개 (폴더 전체 175개): DataInsightChartRepository.java, DataInsightSystemChartRepository.java, KpiRepository.java, ReportDataRepository.java, WebAnalyticEventRepository.java
- 이어진 모듈: service:util, schema:type, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:dataInsight/custom

## service:resources/analytics
웹 분석 이벤트(WebAnalyticEventResource)와 리포트 데이터(ReportDataResource)를 저장하고 조회하는 REST API. 목록 조회, 생성, 이전 데이터 삭제를 제공한다.
- 파일 3개
- 이어진 모듈: service:jdbi3, schema:analytics, service:resources, service:security/policyevaluator

## service:resources/datainsight
데이터 인사이트 차트 REST API. DataInsightChartResource 가 차트 정의의 목록·생성·수정·삭제와 결과 조회를 처리하고 DataInsightChartMapper 가 변환한다.
- 파일 2개
- 이어진 모듈: service:jdbi3, schema:dataInsight, service:, service:resources

## service:resources/datainsight/system
DataInsightSystemChartResource 가 시스템 차트 데이터를 제공한다. 차트 이름으로 데이터를 조회하고 목록을 반환하며 차트 데이터 스트리밍을 시작하고 멈춘다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:resources, schema:dataInsight/custom

## service:resources/kpi
KPI REST API. KpiResource 가 KPI 의 목록·조회·생성·수정·삭제와 KPI 결과 조회를 처리하고 KpiMapper 가 생성 요청을 Kpi 엔티티로 변환한다.
- 파일 2개
- 이어진 모듈: service:jdbi3, schema:dataInsight/kpi, service:, service:resources

## service:search
검색 계층 공통부. SearchRepository, SearchClient 인터페이스와 컬럼 집계(ColumnAggregator), 쿼리 필터 파서, 인덱스 재생성(DefaultRecreateHandler), 매핑 버전 추적을 둔다.
- 이 영역의 파일 2개 (폴더 전체 61개): DataInsightAggregatorClient.java, DataInsightMetricFilter.java
- 이어진 모듈: schema:dataInsight/custom, service:search/elasticsearch, service:search/elasticsearch/dataInsightAggregators, service:search/opensearch

## service:search/elasticsearch
Elasticsearch 구현. ElasticSearchClient 와 Search/Entity/Index/Aggregation 매니저, 리니지 그래프 빌더, 소스 빌더 팩토리가 색인과 검색, 집계를 수행한다.
- 이 영역의 파일 1개 (폴더 전체 21개): ElasticSearchDataInsightAggregatorManager.java
- 이어진 모듈: service:search/elasticsearch/dataInsightAggregators, schema:dataInsight/custom, service:jdbi3, common/src/main/java/org/openmetadata/common/utils

## service:search/opensearch
OpenSearch 구현. OpenSearchClient 와 Search/Entity/Index/Aggregation 매니저, 리니지 그래프 빌더, 소스 빌더 팩토리가 색인과 검색, 집계를 수행한다.
- 이 영역의 파일 1개 (폴더 전체 22개): OpenSearchDataInsightAggregatorManager.java
- 이어진 모듈: service:search/opensearch/dataInsightAggregator, schema:dataInsight/custom, service:jdbi3, common/src/main/java/org/openmetadata/common/utils

## service:util
서버 공용 유틸리티 모음. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, 고아 관계 정리, CSV 가져오기·내보내기 메시지, 외부 URL 정책 등이 있다.
- 이 영역의 파일 1개 (폴더 전체 90개): DataInsightFormulaEvaluator.java
- 이어진 모듈: service:jdbi3, service:search/elasticsearch/dataInsightAggregators, service:search/opensearch/dataInsightAggregator

## ui:components/DataInsight
데이터 인사이트의 차트와 요약 컴포넌트 모음. KPIChart, DailyActiveUsersChart, TopViewEntities, TopActiveUsers, PageViewsByEntitiesChart 등을 포함한다.
- 파일 13개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(DailyActiveUsersChart.tsx, DataInsightChartCard.tsx, DataInsightProgressBar.tsx, EmptyGraphPlaceholder.tsx, KPIChart.tsx, KPILatestResultsV1.tsx 외 3개); 이름은 그대로
- 이어진 모듈: ui:utils, schema:dataInsight, ui:constants, ui:rest

## ui:components/DataInsight/AppAnalyticsTab
데이터 인사이트의 앱 사용 분석 탭 AppAnalyticsTab.
- 파일 1개
- 이어진 모듈: ui:components/DataInsight, ui:pages/DataInsightPage

## ui:components/DataInsight/DataAssetsTab
데이터 인사이트의 데이터 자산 분석 탭 DataAssetsTab.
- 파일 1개
- 이어진 모듈: ui:pages/DataInsightPage, ui:components/DataInsight, ui:components/common/Loader, ui:enums

## ui:components/WebAnalytics
웹 분석 이벤트를 수집해 보내는 WebAnalyticsProvider 와 그 페이로드 타입(Payload, AnalyticsData).
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/AppRouter, ui:hooks

## ui:pages/DataInsightPage
데이터 인사이트 페이지. DataInsightProvider 와 useDataInsightProvider 가 팀·티어 필터 상태를 공유하고, KPIList 가 KPI 목록을 보여준다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DataInsightClassBase.ts, DataInsightPage.component.tsx, KPIList.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:utils, ui:constants, ui:rest

## ui:pages/DataInsightPage/DataInsightHeader
데이터 인사이트 페이지 상단 헤더. DataInsightHeader 가 DataInsightHeaderProps 로 받은 필터와 조작 버튼을 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataInsightHeader.component.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:pages/DataInsightPage, ui:utils, ui:components/DataInsight

## ui:pages/DataInsightPage/DataInsightLeftPanel
데이터 인사이트 페이지의 왼쪽 메뉴 패널. DataInsightLeftPanel 이 인사이트 하위 화면으로 이동하는 메뉴를 보여준다.
- 파일 1개
- 이어진 모듈: ui:pages/DataInsightPage, ui:utils, ui:components/common/LeftPanelCard, ui:interface

## ui:pages/KPIPage
KPI 추가·수정 페이지. AddKPIPage 와 EditKPIPage 가 KPIFormValues 폼으로 KPI 목표를 만들고 고친다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:constants, schema:api/dataInsight/kpi, schema:dataInsight/kpi
