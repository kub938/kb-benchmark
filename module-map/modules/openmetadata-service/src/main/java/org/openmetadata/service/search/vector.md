# openmetadata-service/src/main/java/org/openmetadata/service/search/vector

벡터 임베딩 검색. VectorEmbeddingHandler가 엔티티 변경 시 임베딩을 갱신하고 VectorDocBuilder가 청크 문서를 만들며, OpenSearchVectorService와 VectorSearchQueryBuilder가 하이브리드 검색을 수행한다.

## ContextMemoryBodyTextContributor.java
- 이 파일을 씀 (1): service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/vector/ VectorBodyTextContributor.java, VectorDocBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## ElasticSearchVectorService.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java; service:search/ SearchRepository.java
- 이 파일이 씀 (13): service:events/lifecycle/ EntityLifecycleEventDispatcher.java; service:search/ SearchUtils.java; service:search/elasticsearch/ MeteredElasticsearchTransport.java; service:search/vector/ VectorDocBuilder.java, VectorEmbeddingHandler.java, VectorIndexService.java, VectorSearchMemoryAccess.java, VectorSearchParameters.java, VectorSearchQueryBuilder.java; service:search/vector/client/ EmbeddingClient.java; service:search/vector/utils/ DTOs.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 짝 구현 (1): service:search/vector/ OpenSearchVectorService.java

## OpenSearchVectorService.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, GetEntityTool.java; service:aicontext/ AIContextBuilder.java, AIContextFinder.java; service:apps/bundles/searchIndex/ OpenSearchBulkSink.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java; service:search/ RecreateWithEmbeddings.java, SearchRepository.java; service:search/vector/ VectorSearchUtils.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (17): service:/ Entity.java; service:events/lifecycle/ EntityLifecycleEventDispatcher.java; service:search/ SearchUtils.java; service:search/indexes/ ContextMemoryIndex.java; service:search/opensearch/ OsUtils.java; service:search/vector/ VectorDocBuilder.java, VectorEmbeddingHandler.java, VectorIndexService.java, VectorSearchMemoryAccess.java, VectorSearchParameters.java, VectorSearchQueryBuilder.java; service:search/vector/client/ EmbeddingClient.java, EmbeddingUnavailableException.java; service:search/vector/utils/ AvailableEntityTypes.java, DTOs.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json
- 짝 구현 (1): service:search/vector/ ElasticSearchVectorService.java

## PageBodyTextContributor.java
- 이 파일을 씀 (1): service:jdbi3/ KnowledgePageRepository.java
- 이 파일이 씀 (5): service:jdbi3/ KnowledgePageRepository.java; service:search/vector/ VectorBodyTextContributor.java, VectorDocBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ page.json, quickLink.json

## QueryBodyTextContributor.java
- 이 파일을 씀 (1): service:jdbi3/ QueryRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/vector/ VectorBodyTextContributor.java, VectorDocBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:entity/data/ query.json; schema:type/ entityReference.json

## TestCaseBodyTextContributor.java
- 이 파일을 씀 (1): service:jdbi3/ TestCaseRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/vector/ VectorBodyTextContributor.java, VectorDocBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:tests/ basic.json, testCase.json; schema:type/ entityReference.json

## TestSuiteBodyTextContributor.java
- 이 파일을 씀 (1): service:jdbi3/ TestSuiteRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/vector/ VectorBodyTextContributor.java, VectorDocBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:tests/ testSuite.json; schema:type/ entityReference.json

## VectorBodyTextContributor.java
- 이 파일을 씀 (8): service:jdbi3/ QueryRepository.java, TestCaseRepository.java, TestSuiteRepository.java; service:search/vector/ ContextMemoryBodyTextContributor.java, PageBodyTextContributor.java, QueryBodyTextContributor.java, TestCaseBodyTextContributor.java, TestSuiteBodyTextContributor.java
- 이 파일이 씀 (1): service:search/vector/ VectorDocBuilder.java

## VectorDocBuilder.java
- 이 파일을 씀 (10): service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, OpenSearchBulkSink.java; service:search/vector/ ContextMemoryBodyTextContributor.java, ElasticSearchVectorService.java, OpenSearchVectorService.java, PageBodyTextContributor.java, QueryBodyTextContributor.java, TestCaseBodyTextContributor.java, TestSuiteBodyTextContributor.java, VectorBodyTextContributor.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/indexes/ ContextMemoryIndex.java; service:search/vector/client/ EmbeddingClient.java, EmbeddingUnavailableException.java; service:search/vector/utils/ TextChunkManager.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (15): schema:api/data/ createMetric.json; schema:entity/context/ contextMemory.json; schema:entity/data/ apiCollection.json, container.json, database.json, databaseSchema.json, glossary.json, glossaryTerm.json, metric.json, table.json; schema:entity/domains/ dataProduct.json; schema:type/ assetCertification.json, entityReference.json, tagLabel.json, termRelation.json

## VectorEmbeddingHandler.java
- 이 파일을 씀 (3): service:search/ SearchRepository.java; service:search/vector/ ElasticSearchVectorService.java, OpenSearchVectorService.java
- 이 파일이 씀 (7): service:/ Entity.java; service:events/lifecycle/ EntityLifecycleEventHandler.java; service:search/vector/ VectorIndexService.java; service:search/vector/utils/ AvailableEntityTypes.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (1): schema:type/ entityHistory.json

## VectorIndexService.java
- 이 파일을 씀 (7): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SemanticSearchTool.java; service:context/center/ SemanticMemoryDuplicateFinder.java; service:resources/search/ VectorSearchResource.java; service:search/ SearchRepository.java; service:search/vector/ ElasticSearchVectorService.java, OpenSearchVectorService.java, VectorEmbeddingHandler.java
- 이 파일이 씀 (5): service:/ Entity.java; service:search/vector/ VectorSearchParameters.java; service:search/vector/utils/ DTOs.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## VectorSearchMemoryAccess.java
- 이 파일을 씀 (2): service:search/vector/ ElasticSearchVectorService.java, OpenSearchVectorService.java
- 이 파일이 씀 (4): service:search/opensearch/queries/ OpenSearchQueryBuilderFactory.java; service:search/security/ ContextMemoryAnchorPins.java, ContextMemorySearchVisibility.java; service:search/vector/ VectorSearchParameters.java

## VectorSearchParameters.java
- 이 파일을 씀 (6): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SemanticSearchTool.java; service:search/vector/ ElasticSearchVectorService.java, OpenSearchVectorService.java, VectorIndexService.java, VectorSearchMemoryAccess.java, VectorSearchQueryBuilder.java
- 이 파일이 씀 (1): service:security/policyevaluator/ SubjectContext.java

## VectorSearchQueryBuilder.java
- 이 파일을 씀 (3): service:search/ SearchRepository.java; service:search/vector/ ElasticSearchVectorService.java, OpenSearchVectorService.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/indexes/ ContextMemoryIndex.java; service:search/opensearch/queries/ OpenSearchQueryBuilderFactory.java; service:search/security/ ContextMemoryAnchorPins.java, ContextMemorySearchVisibility.java; service:search/vector/ VectorSearchParameters.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/teams/ user.json; schema:type/ status.json

## VectorSearchUtils.java
- 이 파일이 씀 (5): service:/ Entity.java; service:search/vector/ OpenSearchVectorService.java; service:search/vector/utils/ AvailableEntityTypes.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
