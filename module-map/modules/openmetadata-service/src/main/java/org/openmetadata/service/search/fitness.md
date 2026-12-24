# openmetadata-service/src/main/java/org/openmetadata/service/search/fitness

검색 클러스터 적합도 진단. SearchClusterFitnessAnalyzer 가 Elasticsearch/OpenSearch 의 노드와 인덱스 크기를 점검해 SearchClusterFitnessReport 와 용량 가이드(SizingGuidance)를 만든다.

## FitnessSeverity.java
- 이 파일을 씀 (2): service:search/fitness/ FitnessSignal.java, SearchClusterFitnessAnalyzer.java

## FitnessSignal.java
- 이 파일을 씀 (2): service:search/fitness/ SearchClusterFitnessAnalyzer.java, SearchClusterFitnessReport.java
- 이 파일이 씀 (1): service:search/fitness/ FitnessSeverity.java

## FitnessVerdict.java
- 이 파일을 씀 (3): service:search/fitness/ SearchClusterFitnessAnalyzer.java, SearchClusterFitnessReport.java; service:util/ OpenMetadataOperations.java

## IndexFootprint.java
- 이 파일을 씀 (2): service:search/fitness/ SearchClusterFitnessAnalyzer.java, SearchClusterFitnessReport.java

## NodeFootprint.java
- 이 파일을 씀 (2): service:search/fitness/ SearchClusterFitnessAnalyzer.java, SearchClusterFitnessReport.java

## ReindexDiskPreflight.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ ReindexingOrchestrator.java
- 이 파일이 씀 (6): service:/ Entity.java; service:search/ SearchNodeRoles.java, SearchRepository.java; service:search/fitness/ SearchClusterFitnessAnalyzer.java, SearchRestProbe.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java

## SearchClusterFitnessAnalyzer.java
- 이 파일을 씀 (6): service:apps/bundles/searchIndex/ OrphanedIndexCleaner.java; service:resources/system/ SystemResource.java; service:search/fitness/ ReindexDiskPreflight.java; service:search/security/ ContextMemorySearchEvidence.java, FieldVisibility.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/ SearchClient.java, SearchRepository.java; service:search/fitness/ FitnessSeverity.java, FitnessSignal.java, FitnessVerdict.java, IndexFootprint.java, NodeFootprint.java, SearchClusterFitnessReport.java, SearchClusterFitnessRules.java, SearchRestProbe.java, SizingGuidance.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java, IndexMappingLoader.java
- 쓰는 스키마 (1): schema:configuration/ elasticSearchConfiguration.json

## SearchClusterFitnessReport.java
- 이 파일을 씀 (3): service:resources/system/ SystemResource.java; service:search/fitness/ SearchClusterFitnessAnalyzer.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (5): service:search/fitness/ FitnessSignal.java, FitnessVerdict.java, IndexFootprint.java, NodeFootprint.java, SizingGuidance.java

## SearchClusterFitnessRules.java
- 이 파일을 씀 (1): service:search/fitness/ SearchClusterFitnessAnalyzer.java

## SearchRestProbe.java
- 이 파일을 씀 (3): service:search/ SearchClusterMetrics.java; service:search/fitness/ ReindexDiskPreflight.java, SearchClusterFitnessAnalyzer.java
- 이 파일이 씀 (4): service:search/ SearchClient.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/opensearch/ OpenSearchClient.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## SizingGuidance.java
- 이 파일을 씀 (2): service:search/fitness/ SearchClusterFitnessAnalyzer.java, SearchClusterFitnessReport.java
