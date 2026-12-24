# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/insights/search

데이터 인사이트 검색 설정. DataInsightsSearchInterface 가 인덱스 매핑과 템플릿을 읽어 만들고 EntityIndexMap, IndexTemplate 이 구성을 담는다.

## DataAssetsRetentionPlanner.java
- 이 파일을 씀 (1): service:apps/bundles/insights/search/ DataAssetsStreamLifecycle.java

## DataAssetsStreamLifecycle.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java
- 이 파일이 씀 (4): service:apps/bundles/insights/search/ DataAssetsRetentionPlanner.java, DataInsightsSearchInterface.java; service:search/ SearchClient.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## DataInsightsSearchConfiguration.java
- 이 파일을 씀 (3): service:apps/bundles/insights/search/ DataInsightsSearchInterface.java; service:apps/bundles/insights/search/opensearch/ OpenSearchDataInsightsClient.java; service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java
- 이 파일이 씀 (1): service:apps/bundles/insights/search/ DataInsightsSearchInterface.java
- 쓰는 스키마 (1): schema:dataInsight/custom/ dataAssetType.json

## DataInsightsSearchInterface.java
- 이 파일을 씀 (8): service:apps/bundles/insights/ DataInsightsApp.java; service:apps/bundles/insights/search/ DataAssetsStreamLifecycle.java, DataInsightsSearchConfiguration.java; service:apps/bundles/insights/search/elasticsearch/ ElasticSearchDataInsightsClient.java; service:apps/bundles/insights/search/opensearch/ OpenSearchDataInsightsClient.java; service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java, TestCaseSnapshotStore.java; service:search/ SearchIndexUtils.java
- 이 파일이 씀 (7): service:apps/bundles/insights/search/ DataInsightsSearchConfiguration.java, EntityIndexMap.java, IndexMappingTemplate.java, IndexTemplate.java; service:exception/ UnhandledServerException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (1): schema:dataInsight/custom/ dataAssetType.json

## EntityIndexMap.java
- 이 파일을 씀 (3): service:apps/bundles/insights/search/ DataInsightsSearchInterface.java, IndexMappingTemplate.java; service:apps/bundles/insights/search/opensearch/ OpenSearchDataInsightsClient.java

## IndexMappingTemplate.java
- 이 파일을 씀 (2): service:apps/bundles/insights/search/ DataInsightsSearchInterface.java; service:apps/bundles/insights/search/opensearch/ OpenSearchDataInsightsClient.java
- 이 파일이 씀 (1): service:apps/bundles/insights/search/ EntityIndexMap.java

## IndexTemplate.java
- 이 파일을 씀 (1): service:apps/bundles/insights/search/ DataInsightsSearchInterface.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
