# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/insights/workflows/dataAssets

데이터 인사이트의 데이터 자산 워크플로. DataAssetsWorkflow 가 엔티티 버전별 스냅샷을 만들어 색인하고 DataInsightsExtensions 로 실행 단위 확장을 적용한다.

## DataAssetsWorkflow.java
- 이 파일을 씀 (4): service:apps/bundles/insights/ DataInsightsApp.java; service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsElasticSearchProcessor.java, DataInsightsOpenSearchProcessor.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentContext.java
- 이 파일이 씀 (29): service:/ Entity.java, OpenMetadataApplicationConfigHolder.java, OpenMetadataApplicationConfig.java; service:apps/bundles/insights/ DataInsightsApp.java; service:apps/bundles/insights/search/ DataInsightsSearchConfiguration.java, DataInsightsSearchInterface.java; service:apps/bundles/insights/utils/ TimestampUtils.java; service:apps/bundles/insights/workflows/ DataInsightsWorkflow.java, WorkflowStats.java; service:apps/bundles/insights/workflows/dataAssets/ DataInsightsExtension.java, DataInsightsExtensions.java; service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsElasticSearchProcessor.java, DataInsightsEntityEnricherProcessor.java, DataInsightsOpenSearchProcessor.java; service:exception/ SearchIndexException.java; service:jdbi3/ CollectionDAO.java, ListFilter.java; service:search/ SearchRepository.java; service:search/elasticsearch/ ElasticSearchIndexSink.java; service:search/opensearch/ OpenSearchIndexSink.java; service:workflows/interfaces/ Processor.java, Sink.java, TaggedOperation.java, Source.java, Stats.java; service:workflows/searchIndex/ PaginatedEntitiesSource.java, ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (6): schema:configuration/ elasticSearchConfiguration.json; schema:entity/applications/configuration/internal/ dataInsightsAppConfig.json; schema:system/ eventPublisherJob.json, indexingError.json; schema:type/ entityReference.json, include.json

## DataInsightsExtension.java
- 이 파일을 씀 (2): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java, DataInsightsExtensions.java
- 이 파일이 씀 (3): service:jdbi3/ CollectionDAO.java; service:search/ SearchRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:entity/applications/configuration/internal/ dataInsightsAppConfig.json

## DataInsightsExtensions.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java
- 이 파일이 씀 (2): service:apps/bundles/insights/workflows/dataAssets/ DataInsightsExtension.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
