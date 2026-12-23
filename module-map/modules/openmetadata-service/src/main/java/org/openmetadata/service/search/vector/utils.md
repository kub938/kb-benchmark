# openmetadata-service/src/main/java/org/openmetadata/service/search/vector/utils

벡터 색인 보조 유틸. TextChunkManager 가 텍스트를 청크로 나누고 지문을 계산하며 AvailableEntityTypes 가 벡터 색인 대상 유형을 판별하고 DTOs 가 요청·응답 모델을 정의한다.

## AvailableEntityTypes.java
- 이 파일을 씀 (6): service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, OpenSearchBulkSink.java; service:search/ RecreateWithEmbeddings.java; service:search/vector/ OpenSearchVectorService.java, VectorEmbeddingHandler.java, VectorSearchUtils.java

## DTOs.java
- 이 파일을 씀 (9): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, SemanticSearchTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ VectorPagingContract.java; service:aicontext/ AIContextFinder.java; service:context/center/ SemanticMemoryDuplicateFinder.java; service:resources/search/ VectorSearchResource.java; service:search/vector/ ElasticSearchVectorService.java, OpenSearchVectorService.java, VectorIndexService.java

## TextChunkManager.java
- 이 파일을 씀 (1): service:search/vector/ VectorDocBuilder.java
