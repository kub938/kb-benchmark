# openmetadata-service/src/main/java/org/openmetadata/service/search/vector

벡터 검색과 임베딩 색인. VectorIndexService 와 ES, OpenSearch 구현이 청크 인덱스를 관리하고 VectorDocBuilder 가 청크 문서를 만든다. ChunkSetStore, ChunkSetHeal, VectorEmbeddingHandler 가 청크 정합성과 엔티티 이벤트를 처리한다.

## AbstractVectorIndexService.java
- 이 파일을 씀 (3): service:search/vector/ ChunkSetStore.java, ElasticSearchVectorService.java, OpenSearchVectorService.java
- 이 파일이 씀 (24): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:events/lifecycle/ EntityLifecycleEventDispatcher.java; service:search/ OntologyChunkIndex.java, OntologyTermSearch.java, SearchUtils.java; service:search/indexes/ ContextMemoryIndex.java; service:search/vector/ ChunkIndexCleanup.java, ChunkSetHeal.java, ChunkSetStore.java, ChunkSetsDelete.java, DeletedEntityChunkSweep.java, StoredEmbeddingReuse.java, VectorDocBuilder.java, VectorEmbeddingHandler.java, VectorIndexService.java, VectorSearchParameters.java, VectorSearchQueryBuilder.java; service:search/vector/client/ EmbeddingClient.java, EmbeddingUnavailableException.java; service:search/vector/utils/ DTOs.java, EmbeddedEntityTypes.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## ChunkIndexCleanup.java
- 이 파일을 씀 (4): service:search/vector/ AbstractVectorIndexService.java, ChunkSetHealRunner.java, ElasticSearchVectorService.java, OpenSearchVectorService.java
- 이 파일이 씀 (4): service:search/vector/ ChunkSetHealLease.java, ChunkSetHealRunner.java, RepositoryLiveEntities.java, VectorIndexService.java

## ChunkSetHeal.java
- 이 파일을 씀 (1): service:search/vector/ AbstractVectorIndexService.java
- 이 파일이 씀 (2): service:search/vector/ ChunkSetStore.java, VectorIndexService.java

## ChunkSetHealLease.java
- 이 파일을 씀 (1): service:search/vector/ ChunkIndexCleanup.java
- 이 파일이 씀 (4): service:/ Entity.java; service:apps/bundles/searchIndex/distributed/ ServerIdentityResolver.java; service:jdbi3/ SearchReindexDAOs.java; service:search/vector/ ChunkSetHealRunner.java

## ChunkSetHealRunner.java
- 이 파일을 씀 (2): service:search/vector/ ChunkIndexCleanup.java, ChunkSetHealLease.java
- 이 파일이 씀 (2): service:search/vector/ ChunkIndexCleanup.java, VectorIndexService.java

## ChunkSetStore.java
- 이 파일을 씀 (3): service:search/vector/ AbstractVectorIndexService.java, ChunkSetHeal.java, ChunkSetsDelete.java
- 이 파일이 씀 (3): service:apps/bundles/searchIndex/ BulkRetryPolicy.java; service:search/indexes/ ContextMemoryIndex.java; service:search/vector/ AbstractVectorIndexService.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## ChunkSetsDelete.java
- 이 파일을 씀 (1): service:search/vector/ AbstractVectorIndexService.java
- 이 파일이 씀 (1): service:search/vector/ ChunkSetStore.java

## ContextMemoryBodyTextContributor.java
- 이 파일을 씀 (1): service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/vector/ VectorBodyTextContributor.java, VectorDocBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## DeletedEntityChunkSweep.java
- 이 파일을 씀 (1): service:search/vector/ AbstractVectorIndexService.java
- 이 파일이 씀 (1): service:search/vector/ VectorIndexService.java

## ElasticSearchVectorService.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (8): service:search/elasticsearch/ EsUtils.java, MeteredElasticsearchTransport.java; service:search/vector/ AbstractVectorIndexService.java, ChunkIndexCleanup.java, VectorSearchMemoryAccess.java, VectorSearchParameters.java, VectorSearchQueryBuilder.java; service:search/vector/client/ EmbeddingClient.java
- 짝 구현 (1): service:search/vector/ OpenSearchVectorService.java

## OpenSearchVectorService.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (7): service:search/opensearch/ OsUtils.java; service:search/vector/ AbstractVectorIndexService.java, ChunkIndexCleanup.java, VectorSearchMemoryAccess.java, VectorSearchParameters.java, VectorSearchQueryBuilder.java; service:search/vector/client/ EmbeddingClient.java
- 짝 구현 (1): service:search/vector/ ElasticSearchVectorService.java

## PageBodyTextContributor.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetEntityTool.java; service:aicontext/ AIContextBuilder.java; service:jdbi3/ KnowledgePageRepository.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:aicontext/ PromptText.java; service:jdbi3/ KnowledgePageRepository.java; service:search/vector/ VectorBodyTextContributor.java, VectorDocBuilder.java; service:search/vector/utils/ TextChunkManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ page.json, quickLink.json

## QueryBodyTextContributor.java
- 이 파일을 씀 (1): service:jdbi3/ QueryRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/vector/ VectorBodyTextContributor.java, VectorDocBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:entity/data/ query.json; schema:type/ entityReference.json

## RepositoryLiveEntities.java
- 이 파일을 씀 (1): service:search/vector/ ChunkIndexCleanup.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/vector/ VectorIndexService.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, include.json

## StoredEmbeddingReuse.java
- 이 파일을 씀 (3): service:apps/bundles/searchIndex/ EmbeddingEnricher.java; service:search/ OntologyTermBulkWrite.java; service:search/vector/ AbstractVectorIndexService.java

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
- 이 파일을 씀 (13): service:apps/bundles/searchIndex/ EmbeddingEnricher.java, MissedChunks.java; service:search/ OntologyTermSearch.java, SearchRepository.java; service:search/indexes/ OntologyTermIndex.java; service:search/vector/ AbstractVectorIndexService.java, ContextMemoryBodyTextContributor.java, PageBodyTextContributor.java, QueryBodyTextContributor.java, TestCaseBodyTextContributor.java, TestSuiteBodyTextContributor.java, VectorBodyTextContributor.java, VectorEmbeddingHandler.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:clients/llm/ LlmConfigHolder.java; service:search/ OntologyTermSearch.java; service:search/indexes/ ContextMemoryIndex.java; service:search/vector/client/ EmbeddingClient.java, EmbeddingUnavailableException.java, VertexAIEmbeddingClient.java; service:search/vector/utils/ TextChunkManager.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (17): schema:api/data/ createMetric.json; schema:entity/context/ contextMemory.json; schema:entity/data/ apiCollection.json, container.json, database.json, databaseSchema.json, glossary.json, glossaryTerm.json, metric.json, table.json, topic.json; schema:entity/domains/ dataProduct.json; schema:type/ assetCertification.json, entityReference.json, schema.json, tagLabel.json, termRelation.json

## VectorEmbeddingHandler.java
- 이 파일을 씀 (2): service:search/ SearchRepository.java; service:search/vector/ AbstractVectorIndexService.java
- 이 파일이 씀 (12): service:/ Entity.java; service:events/lifecycle/ EntityLifecycleEventDispatcher.java, EntityLifecycleEventHandler.java; service:search/ OntologyTermSearch.java, SearchIndexRetryQueue.java; service:search/indexes/ OntologyTermIndex.java; service:search/vector/ VectorDocBuilder.java, VectorIndexService.java; service:search/vector/utils/ EmbeddedEntityTypes.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (3): schema:type/ changeEventType.json, entityHistory.json, entityReference.json

## VectorIndexService.java
- 이 파일을 씀 (22): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, SemanticSearchTool.java; service:aicontext/ AIContextBuilder.java, AIContextFinder.java; service:apps/bundles/searchIndex/ EmbeddingEnricher.java, MissedChunks.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java; service:context/center/ ContextFileProcessingService.java, SemanticMemoryDuplicateFinder.java; service:resources/search/ VectorSearchResource.java; service:search/ OntologyTermBulkWrite.java, RecreateWithEmbeddings.java, SearchIndexRetryWorker.java, SearchRepository.java; service:search/vector/ AbstractVectorIndexService.java, ChunkIndexCleanup.java, ChunkSetHeal.java, ChunkSetHealRunner.java, DeletedEntityChunkSweep.java, RepositoryLiveEntities.java, VectorEmbeddingHandler.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (6): service:/ Entity.java; service:search/vector/ VectorSearchParameters.java; service:search/vector/client/ EmbeddingClient.java; service:search/vector/utils/ DTOs.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## VectorSearchMemoryAccess.java
- 이 파일을 씀 (2): service:search/vector/ ElasticSearchVectorService.java, OpenSearchVectorService.java
- 이 파일이 씀 (4): service:search/opensearch/queries/ OpenSearchQueryBuilderFactory.java; service:search/security/ ContextMemoryAnchorPins.java, ContextMemorySearchVisibility.java; service:search/vector/ VectorSearchParameters.java

## VectorSearchParameters.java
- 이 파일을 씀 (7): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SemanticSearchTool.java; service:search/vector/ AbstractVectorIndexService.java, ElasticSearchVectorService.java, OpenSearchVectorService.java, VectorIndexService.java, VectorSearchMemoryAccess.java, VectorSearchQueryBuilder.java
- 이 파일이 씀 (1): service:security/policyevaluator/ SubjectContext.java

## VectorSearchQueryBuilder.java
- 이 파일을 씀 (4): service:search/ SearchRepository.java; service:search/vector/ AbstractVectorIndexService.java, ElasticSearchVectorService.java, OpenSearchVectorService.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/indexes/ ContextMemoryIndex.java; service:search/opensearch/queries/ OpenSearchQueryBuilderFactory.java; service:search/security/ ContextMemoryAnchorPins.java, ContextMemorySearchVisibility.java; service:search/vector/ VectorSearchParameters.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/teams/ user.json; schema:type/ status.json
