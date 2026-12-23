# openmetadata-service/src/main/java/org/openmetadata/service/search/vector/utils

벡터 검색 보조 유틸리티. TextChunkManager 가 텍스트를 청크로 나누고 지문을 계산하며 EmbeddedEntityTypes 가 임베딩 대상 엔티티 유형을 정하고 DTOs 가 요청과 응답 모델을 담는다.

## DTOs.java
- 이 파일을 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, SemanticSearchTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ VectorPagingContract.java; service:aicontext/ AIContextFinder.java; service:context/center/ SemanticMemoryDuplicateFinder.java; service:resources/search/ VectorSearchResource.java; service:search/vector/ AbstractVectorIndexService.java, VectorIndexService.java

## EmbeddedEntityTypes.java
- 이 파일을 씀 (8): service:apps/bundles/searchIndex/ EmbeddingEnricher.java; service:search/ RecreateWithEmbeddings.java, SearchIndexRetryWorker.java, SearchRepository.java; service:search/vector/ AbstractVectorIndexService.java, ChildChunkAccessRefresh.java, VectorEmbeddingHandler.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (1): service:search/ OntologyTermSearch.java

## TextChunkManager.java
- 이 파일을 씀 (3): service:context/center/ ContextFilePassageService.java; service:search/vector/ PageBodyTextContributor.java, VectorDocBuilder.java
