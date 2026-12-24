# openmetadata-service/src/main/java/org/openmetadata/service/workflows/interfaces

검색 인덱싱·재인덱싱 워크플로의 공통 인터페이스. Source, Processor, Sink, Stats, TaggedOperation으로 읽기, 처리, 저장 단계를 정의한다.

## Processor.java
- 이 파일을 씀 (16): service:apps/bundles/insights/processors/ CreateReportDataProcessor.java; service:apps/bundles/insights/workflows/costAnalysis/processors/ AggregatedCostAnalysisReportDataAggregator.java, AggregatedCostAnalysisReportDataProcessor.java, DatabaseServiceTablesProcessor.java, RawCostAnalysisReportDataProcessor.java; service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java; service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsElasticSearchProcessor.java, DataInsightsEntityEnricherProcessor.java, DataInsightsOpenSearchProcessor.java; service:apps/bundles/insights/workflows/webAnalytics/processors/ WebAnalyticsEntityViewProcessor.java, WebAnalyticsUserActivityAggregator.java, WebAnalyticsUserActivityProcessor.java; service:search/elasticsearch/ ElasticSearchEntitiesProcessor.java, ElasticSearchEntityTimeSeriesProcessor.java; service:search/opensearch/ OpenSearchEntitiesProcessor.java, OpenSearchEntityTimeSeriesProcessor.java
- 이 파일이 씀 (2): service:exception/ SearchIndexException.java; service:workflows/interfaces/ Stats.java

## Sink.java
- 이 파일을 씀 (4): service:apps/bundles/insights/sinks/ ReportDataSink.java; service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java; service:search/elasticsearch/ ElasticSearchIndexSink.java; service:search/opensearch/ OpenSearchIndexSink.java
- 이 파일이 씀 (2): service:exception/ SearchIndexException.java; service:workflows/interfaces/ Stats.java

## Source.java
- 이 파일을 씀 (4): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java; service:apps/bundles/insights/workflows/webAnalytics/sources/ PaginatedWebAnalyticEventDataSource.java; service:workflows/searchIndex/ PaginatedEntitiesSource.java, PaginatedEntityTimeSeriesSource.java
- 이 파일이 씀 (3): service:exception/ SearchIndexException.java; service:jdbi3/ ListFilter.java; service:workflows/interfaces/ Stats.java

## Stats.java
- 이 파일을 씀 (6): service:apps/bundles/insights/workflows/costAnalysis/ CostAnalysisWorkflow.java; service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java; service:apps/bundles/insights/workflows/webAnalytics/ WebAnalyticsWorkflow.java; service:workflows/interfaces/ Processor.java, Sink.java, Source.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## TaggedOperation.java
- 이 파일을 씀 (3): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java; service:search/elasticsearch/ ElasticSearchIndexSink.java; service:search/opensearch/ OpenSearchIndexSink.java
- 쓰는 스키마 (1): schema:type/ entityReference.json
