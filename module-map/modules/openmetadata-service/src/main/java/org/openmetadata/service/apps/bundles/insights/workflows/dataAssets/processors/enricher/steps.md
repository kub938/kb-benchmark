# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/insights/workflows/dataAssets/processors/enricher/steps

Data Insights enricher 의 개별 단계. 설명 통계, 태그와 티어 출처, 소유자 팀, 엔티티 상태, 커스텀 속성, 컬럼 통계를 스냅샷 필드로 계산한다.

## CustomPropertiesStep.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (5): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentStep.java, EnrichmentTarget.java, EnrichmentContext.java; service:jdbi3/ CustomPropertyReferences.java; service:search/ SearchIndexUtils.java

## DescriptionSourcesStep.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (3): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentStep.java, EnrichmentTarget.java; service:search/ SearchIndexUtils.java

## DescriptionStatsStep.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentStep.java, EnrichmentTarget.java; service:search/ SearchIndexUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ColumnsEntityInterface.java, EntityInterface.java

## EntityStatusStep.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (3): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentStep.java, EnrichmentTarget.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ status.json

## IdentityProjectionStep.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (4): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentStep.java, EnrichmentTarget.java, EnrichmentContext.java; service:workflows/searchIndex/ ReindexingUtil.java

## OwnerNameStep.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentStep.java, EnrichmentTarget.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## OwnerTeamStep.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (4): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentStep.java, EnrichmentTarget.java, OwnerResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## RecursiveColumnStatsStep.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (4): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ ColumnCoverage.java, EnrichmentStep.java, EnrichmentTarget.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ColumnsEntityInterface.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## TagAndTierSourcesStep.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (6): service:/ Entity.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentStep.java, EnrichmentTarget.java, EnrichmentContext.java; service:search/ ParseTags.java, SearchIndexUtils.java
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## TestCaseParentStep.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (5): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentStep.java, EnrichmentTarget.java, EnrichmentContext.java; service:resources/feeds/ MessageParser.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TierStep.java
- 설명: 데이터 인사이트 문서에 tier 키를 넣는다. tags 에서 Tier 로 시작하는 첫 태그 FQN 을 쓰고 없으면 NoTier(tag, glossaryTerm, dataProduct 제외)를 넣는다. 워크플로 규칙 평가 경로와는 이어져 있지 않다.
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java
- 이 파일이 씀 (4): service:/ Entity.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ EnrichmentStep.java, EnrichmentTarget.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ tagLabel.json
