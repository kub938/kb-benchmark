# 영역: data-insights

Data insights, KPIs, report data, web analytics.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:apps/bundles/insights
(설명 없음)
- 파일 2개
- 이어진 모듈: service:jdbi3, service:apps/scheduler, service:exception, service:search

## service:apps/bundles/insights/processors
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:system, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/webAnalytics, service:exception

## service:apps/bundles/insights/search
(설명 없음)
- 파일 5개
- 이어진 모듈: service:apps/bundles/insights/search/opensearch, service:apps/bundles/insights/search/elasticsearch, service:apps/bundles/insights/workflows/dataAssets, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:apps/bundles/insights/search/elasticsearch
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/search, service:apps/bundles/insights, service:apps/bundles/insights/search/opensearch, openmetadata-spec/src/main/java/org/openmetadata/search

## service:apps/bundles/insights/search/opensearch
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/search, service:apps/bundles/insights, service:apps/bundles/insights/search/elasticsearch, service:search/opensearch

## service:apps/bundles/insights/sinks
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:system, service:, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/webAnalytics

## service:apps/bundles/insights/utils
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher, service:apps/bundles/insights, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/costAnalysis/processors

## service:apps/bundles/insights/workflows
(설명 없음)
- 파일 2개
- 이어진 모듈: service:apps/bundles/insights, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/dataAssets, service:apps/bundles/insights/workflows/webAnalytics

## service:apps/bundles/insights/workflows/costAnalysis
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/costAnalysis/processors, service:jdbi3, service:apps/bundles/insights, service:apps/bundles/insights/workflows

## service:apps/bundles/insights/workflows/costAnalysis/processors
(설명 없음)
- 파일 4개
- 이어진 모듈: service:apps/bundles/insights/workflows/costAnalysis, schema:system, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:exception

## service:apps/bundles/insights/workflows/dataAssets
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors, service:workflows/interfaces, service:, service:apps/bundles/insights

## service:apps/bundles/insights/workflows/dataAssets/processors
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps, service:apps/bundles/insights/workflows/dataAssets/processors/enricher, schema:system, service:apps/bundles/insights/workflows/dataAssets

## service:apps/bundles/insights/workflows/dataAssets/processors/enricher
(설명 없음)
- 파일 10개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps, service:apps/bundles/insights/workflows/dataAssets/processors, service:apps/bundles/insights/utils, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps
(설명 없음)
- 파일 9개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher, service:apps/bundles/insights/workflows/dataAssets/processors, service:search, schema:type

## service:apps/bundles/insights/workflows/webAnalytics
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/webAnalytics/processors, schema:analytics, service:apps/bundles/insights, service:apps/bundles/insights/workflows

## service:apps/bundles/insights/workflows/webAnalytics/processors
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps/bundles/insights/workflows/webAnalytics, schema:system, service:exception, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:apps/bundles/insights/workflows/webAnalytics/sources
(설명 없음)
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:analytics, schema:system, service:

## service:dataInsight
(설명 없음)
- 파일 10개
- 이어진 모듈: service:search/elasticsearch/dataInsightAggregators, service:search/opensearch/dataInsightAggregator, schema:dataInsight/type, schema:dataInsight

## service:events/scheduled/template
(설명 없음)
- 파일 2개
- 이어진 모듈: service:apps/bundles/insights, service:util/email

## service:jdbi3
(설명 없음)
- 이 영역의 파일 5개 (폴더 전체 142개): DataInsightChartRepository.java, DataInsightSystemChartRepository.java, KpiRepository.java, ReportDataRepository.java, WebAnalyticEventRepository.java
- 이어진 모듈: service:util, schema:type, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:

## service:resources/analytics
(설명 없음)
- 파일 3개
- 이어진 모듈: service:jdbi3, schema:analytics, service:resources, service:security/policyevaluator

## service:resources/datainsight
(설명 없음)
- 파일 2개
- 이어진 모듈: service:jdbi3, schema:dataInsight, service:, service:resources

## service:resources/datainsight/system
(설명 없음)
- 파일 1개
- 이어진 모듈: service:, service:jdbi3, service:resources, schema:dataInsight/custom

## service:resources/kpi
(설명 없음)
- 파일 2개
- 이어진 모듈: service:jdbi3, schema:dataInsight/kpi, service:, service:resources

## service:search
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 51개): DataInsightAggregatorClient.java
- 이어진 모듈: schema:dataInsight/custom, service:search/elasticsearch, service:search/opensearch, schema:dataInsight

## service:search/elasticsearch
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 19개): ElasticSearchDataInsightAggregatorManager.java
- 이어진 모듈: service:search/elasticsearch/dataInsightAggregators, schema:dataInsight/custom, service:jdbi3, common/src/main/java/org/openmetadata/common/utils

## service:search/opensearch
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 20개): OpenSearchDataInsightAggregatorManager.java
- 이어진 모듈: service:search/opensearch/dataInsightAggregator, schema:dataInsight/custom, service:jdbi3, common/src/main/java/org/openmetadata/common/utils

## service:util
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 85개): DataInsightFormulaEvaluator.java
- 이어진 모듈: service:jdbi3, service:search/elasticsearch/dataInsightAggregators, service:search/opensearch/dataInsightAggregator

## ui:components/DataInsight
(설명 없음)
- 파일 13개
- 이어진 모듈: ui:utils, ui:constants, schema:dataInsight, ui:rest

## ui:components/DataInsight/AppAnalyticsTab
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/DataInsight, ui:pages/DataInsightPage

## ui:components/DataInsight/DataAssetsTab
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:pages/DataInsightPage, ui:components/DataInsight, ui:components/common/Loader, ui:enums

## ui:components/WebAnalytics
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/AppRouter, ui:hooks

## ui:pages/DataInsightPage
(설명 없음)
- 파일 5개
- 이어진 모듈: ui:utils, ui:enums, ui:constants, ui:rest

## ui:pages/DataInsightPage/DataInsightHeader
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:pages/DataInsightPage, ui:utils, ui:components/DataInsight, ui:context/PermissionProvider

## ui:pages/DataInsightPage/DataInsightLeftPanel
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:pages/DataInsightPage, ui:utils, ui:components/common/LeftPanelCard, ui:interface

## ui:pages/KPIPage
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, ui:constants, schema:api/dataInsight/kpi, schema:dataInsight/kpi
