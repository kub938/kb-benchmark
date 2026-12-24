# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/insights/workflows/dataAssets/processors/enricher

Data Insights 스냅샷에 값을 채우는 enricher 파이프라인. EnrichmentPipeline 이 단계를 실행하고 VersionResolver 와 SnapshotMaterializer 가 버전 구간을 일별 스냅샷으로 펼친다.

## ColumnCoverage.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps/ RecursiveColumnStatsStep.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ tagLabel.json

## DataQualityStatusResolver.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:apps/bundles/insights/utils/ TimestampUtils.java; service:jdbi3/ CollectionDAO.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:tests/ basic.json

## EnrichmentContext.java
- 이 파일을 씀 (8): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java; service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentTarget.java, VersionResolver.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps/ CustomPropertiesStep.java, IdentityProjectionStep.java, TagAndTierSourcesStep.java, TestCaseParentStep.java
- 이 파일이 씀 (3): service:apps/bundles/insights/utils/ TimestampUtils.java; service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java; service:workflows/searchIndex/ ReindexingUtil.java

## EnrichmentPipeline.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (4): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentStep.java, EnrichmentTarget.java, StepFailure.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## EnrichmentStep.java
- 이 파일을 씀 (12): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentPipeline.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps/ CustomPropertiesStep.java, DescriptionSourcesStep.java, DescriptionStatsStep.java, EntityStatusStep.java, IdentityProjectionStep.java, OwnerNameStep.java, OwnerTeamStep.java, RecursiveColumnStatsStep.java, TagAndTierSourcesStep.java, TestCaseParentStep.java, TierStep.java
- 이 파일이 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentTarget.java

## EnrichmentTarget.java
- 이 파일을 씀 (14): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentPipeline.java, EnrichmentStep.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps/ CustomPropertiesStep.java, DescriptionSourcesStep.java, DescriptionStatsStep.java, EntityStatusStep.java, IdentityProjectionStep.java, OwnerNameStep.java, OwnerTeamStep.java, RecursiveColumnStatsStep.java, TagAndTierSourcesStep.java, TestCaseParentStep.java, TierStep.java
- 이 파일이 씀 (3): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentContext.java, VersionShape.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ changeSummaryMap.json

## OwnerResolver.java
- 이 파일을 씀 (2): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps/ OwnerTeamStep.java
- 이 파일이 씀 (3): service:/ Entity.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ VersionShape.java; service:exception/ EntityNotFoundException.java
- 쓰는 스키마 (3): schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## SnapshotMaterializer.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (3): service:apps/bundles/insights/utils/ TimestampUtils.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ VersionedWindow.java; service:workflows/searchIndex/ ReindexingUtil.java

## StepFailure.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentPipeline.java

## VersionResolver.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (9): service:/ Entity.java; service:apps/bundles/insights/utils/ TimestampUtils.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentContext.java, VersionShape.java, VersionedWindow.java; service:jdbi3/ EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ CreationAudited.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## VersionShape.java
- 이 파일을 씀 (4): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentTarget.java, OwnerResolver.java, VersionResolver.java, VersionedWindow.java

## VersionedWindow.java
- 이 파일을 씀 (3): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ SnapshotMaterializer.java, VersionResolver.java
- 이 파일이 씀 (2): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ VersionShape.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
