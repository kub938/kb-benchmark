# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/insights/workflows/dataAssets/processors

데이터 자산 처리기. DataInsightsEntityEnricherProcessor 가 엔티티를 보강하고 ElasticSearch·OpenSearch 처리기가 벌크 색인 작업을 만든다.

## DataInsightsElasticSearchProcessor.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java
- 이 파일이 씀 (6): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java; service:exception/ SearchIndexException.java; service:search/elasticsearch/ EsUtils.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:system/ eventPublisherJob.json, indexingError.json
- 짝 구현 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsOpenSearchProcessor.java

## DataInsightsEntityEnricherProcessor.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java
- 이 파일이 씀 (30): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ DataQualityStatusResolver.java, EnrichmentContext.java, EnrichmentPipeline.java, EnrichmentTarget.java, OwnerResolver.java, SnapshotMaterializer.java, VersionResolver.java, VersionedWindow.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps/ CustomPropertiesStep.java, DescriptionSourcesStep.java, DescriptionStatsStep.java, EntityStatusStep.java, IdentityProjectionStep.java, OwnerNameStep.java, OwnerTeamStep.java, RecursiveColumnStatsStep.java, TagAndTierSourcesStep.java, TestCaseParentStep.java, TierStep.java; service:exception/ EntityNotFoundException.java, SearchIndexException.java; service:search/ SearchIndexUtils.java; service:search/indexes/ TestCaseIndex.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (4): schema:system/ eventPublisherJob.json, indexingError.json; schema:tests/ testCase.json; schema:type/ changeSummaryMap.json

## DataInsightsOpenSearchProcessor.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java
- 이 파일이 씀 (6): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java; service:exception/ SearchIndexException.java; service:search/opensearch/ OsUtils.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:system/ eventPublisherJob.json, indexingError.json
- 짝 구현 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsElasticSearchProcessor.java
