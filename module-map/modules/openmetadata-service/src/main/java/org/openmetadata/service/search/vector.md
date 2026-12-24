# openmetadata-service/src/main/java/org/openmetadata/service/search/vector

벡터 검색 인덱스. 청크 문서의 저장·삭제·정리(ChunkSetStore, ChunkSetHeal), 엔티티별 본문 추출, OpenSearch/Elasticsearch kNN 검색과 RBAC·메모리 접근 필터를 맡는다.

## AbstractVectorIndexService.java
- 이 파일을 씀 (4): service:search/vector/ ChunkSetStore.java, ElasticSearchVectorService.java, OpenSearchVectorService.java, ScrolledChildPages.java
- 이 파일이 씀 (30): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:events/lifecycle/ EntityLifecycleEventDispatcher.java; service:search/ OntologyChunkIndex.java, OntologyTermSearch.java, SearchAccessDecision.java, SearchUtils.java; service:search/indexes/ ContextMemoryIndex.java; service:search/security/ ContextMemorySearchEvidence.java; service:search/vector/ ChunkIndexCleanup.java, ChunkSetHeal.java, ChunkSetStore.java, ChunkSetsDelete.java, DeletedEntityChunkSweep.java, StoredEmbeddingReuse.java, VectorDocBuilder.java, VectorEmbeddingHandler.java, VectorIndexService.java, VectorMemoryAdmission.java, VectorSearchCompleteness.java, VectorSearchMemoryAccess.java, VectorSearchParameters.java, VectorSearchQueryBuilder.java, VectorSearchRbacFilter.java; service:search/vector/client/ EmbeddingClient.java, EmbeddingUnavailableException.java; service:search/vector/utils/ DTOs.java, EmbeddedEntityTypes.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## ChildChunkAccessRefresh.java
- 이 파일을 씀 (3): service:search/ SearchIndexRetryWorker.java, SearchRepository.java; service:search/vector/ ScrolledChildPages.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:events/lifecycle/ EntityLifecycleEventDispatcher.java; service:jdbi3/ EntityRepository.java; service:search/vector/ ScrolledChildPages.java, VectorIndexService.java; service:search/vector/utils/ EmbeddedEntityTypes.java; service:util/ EntityUtil.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:type/ entityHistory.json, entityReference.json, include.json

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
- 이 파일을 씀 (4): service:search/vector/ AbstractVectorIndexService.java, ChunkSetHeal.java, ChunkSetsDelete.java, VectorSearchMemoryAccess.java
- 이 파일이 씀 (5): service:apps/bundles/searchIndex/ BulkRetryPolicy.java; service:search/indexes/ ContextMemoryIndex.java; service:search/vector/ AbstractVectorIndexService.java, VectorDocBuilder.java, VectorSearchCompleteness.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## ChunkSetsDelete.java
- 이 파일을 씀 (1): service:search/vector/ AbstractVectorIndexService.java
- 이 파일이 씀 (1): service:search/vector/ ChunkSetStore.java

## ContextFileBodyTextContributor.java
- 이 파일을 씀 (1): service:jdbi3/ ContextFileRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ ContextFileRepository.java; service:search/vector/ VectorBodyTextContributor.java, VectorDocBuilder.java
- 쓰는 스키마 (1): schema:entity/data/ contextFile.json

## ContextMemoryBodyTextContributor.java
- 이 파일을 씀 (1): service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/vector/ VectorBodyTextContributor.java, VectorDocBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## DeletedEntityChunkSweep.java
- 이 파일을 씀 (1): service:search/vector/ AbstractVectorIndexService.java
- 이 파일이 씀 (1): service:search/vector/ VectorIndexService.java

## ElasticSearchVectorService.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (9): service:search/elasticsearch/ EsUtils.java, MeteredElasticsearchTransport.java; service:search/vector/ AbstractVectorIndexService.java, ChunkIndexCleanup.java, VectorSearchMemoryAccess.java, VectorSearchParameters.java, VectorSearchQueryBuilder.java, VectorSearchRbacFilter.java; service:search/vector/client/ EmbeddingClient.java
- 짝 구현 (1): service:search/vector/ OpenSearchVectorService.java

## OpenSearchVectorService.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (8): service:search/opensearch/ OsUtils.java; service:search/vector/ AbstractVectorIndexService.java, ChunkIndexCleanup.java, VectorSearchMemoryAccess.java, VectorSearchParameters.java, VectorSearchQueryBuilder.java, VectorSearchRbacFilter.java; service:search/vector/client/ EmbeddingClient.java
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

## ScrolledChildPages.java
- 이 파일을 씀 (1): service:search/vector/ ChildChunkAccessRefresh.java
- 이 파일이 씀 (4): service:search/vector/ AbstractVectorIndexService.java, ChildChunkAccessRefresh.java, VectorIndexService.java, VectorSearchCompleteness.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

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
- 이 파일을 씀 (9): service:jdbi3/ QueryRepository.java, TestCaseRepository.java, TestSuiteRepository.java; service:search/vector/ ContextFileBodyTextContributor.java, ContextMemoryBodyTextContributor.java, PageBodyTextContributor.java, QueryBodyTextContributor.java, TestCaseBodyTextContributor.java, TestSuiteBodyTextContributor.java
- 이 파일이 씀 (1): service:search/vector/ VectorDocBuilder.java

## VectorDocBuilder.java
- 이 파일을 씀 (17): service:apps/bundles/searchIndex/ EmbeddingEnricher.java, MissedChunks.java; service:context/center/ ContextFilePassageService.java; service:search/ OntologyTermSearch.java, SearchRepository.java; service:search/indexes/ OntologyTermIndex.java; service:search/vector/ AbstractVectorIndexService.java, ChunkSetStore.java, ContextFileBodyTextContributor.java, ContextMemoryBodyTextContributor.java, PageBodyTextContributor.java, QueryBodyTextContributor.java, TestCaseBodyTextContributor.java, TestSuiteBodyTextContributor.java, VectorBodyTextContributor.java, VectorEmbeddingHandler.java, VectorSearchQueryBuilder.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:clients/llm/ LlmConfigHolder.java; service:search/ OntologyTermSearch.java, SearchIndexUtils.java; service:search/indexes/ ContextMemoryIndex.java; service:search/security/ ContextMemorySearchVisibility.java; service:search/vector/client/ EmbeddingClient.java, EmbeddingUnavailableException.java, VertexAIEmbeddingClient.java; service:search/vector/utils/ TextChunkManager.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (18): schema:api/data/ createMetric.json; schema:entity/context/ contextMemory.json; schema:entity/data/ apiCollection.json, container.json, contextFile.json, database.json, databaseSchema.json, glossary.json, glossaryTerm.json, metric.json, table.json, topic.json; schema:entity/domains/ dataProduct.json; schema:type/ assetCertification.json, entityReference.json, schema.json, tagLabel.json, termRelation.json

## VectorEmbeddingHandler.java
- 이 파일을 씀 (2): service:search/ SearchRepository.java; service:search/vector/ AbstractVectorIndexService.java
- 이 파일이 씀 (12): service:/ Entity.java; service:events/lifecycle/ EntityLifecycleEventDispatcher.java, EntityLifecycleEventHandler.java; service:search/ OntologyTermSearch.java, SearchIndexRetryQueue.java; service:search/indexes/ OntologyTermIndex.java; service:search/vector/ VectorDocBuilder.java, VectorIndexService.java; service:search/vector/utils/ EmbeddedEntityTypes.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (3): schema:type/ changeEventType.json, entityHistory.json, entityReference.json

## VectorIndexService.java
- 이 파일을 씀 (26): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, SemanticSearchTool.java; service:aicontext/ AIContextBuilder.java, AIContextFinder.java; service:apps/bundles/searchIndex/ EmbeddingEnricher.java, MissedChunks.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java; service:context/center/ ContextFilePassageService.java, ContextFileProcessingService.java, SemanticMemoryDuplicateFinder.java; service:resources/search/ VectorSearchResource.java; service:search/ OntologyTermBulkWrite.java, RecreateWithEmbeddings.java, SearchIndexRetryWorker.java, SearchRepository.java; service:search/vector/ AbstractVectorIndexService.java, ChildChunkAccessRefresh.java, ChunkIndexCleanup.java, ChunkSetHeal.java, ChunkSetHealRunner.java, DeletedEntityChunkSweep.java, RepositoryLiveEntities.java, ScrolledChildPages.java, VectorEmbeddingHandler.java, VectorSearchMemoryAccess.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (7): service:/ Entity.java; service:search/ SearchAccessDecision.java; service:search/vector/ VectorSearchParameters.java; service:search/vector/client/ EmbeddingClient.java; service:search/vector/utils/ DTOs.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## VectorMemoryAdmission.java
- 이 파일을 씀 (1): service:search/vector/ AbstractVectorIndexService.java
- 이 파일이 씀 (7): service:/ Entity.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; service:resources/context/ ContextMemoryVisibility.java; service:search/indexes/ ContextMemoryIndex.java; service:search/vector/ VectorSearchMemoryAccess.java, VectorSearchParameters.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ include.json

## VectorSearchCompleteness.java
- 이 파일을 씀 (4): service:search/vector/ AbstractVectorIndexService.java, ChunkSetStore.java, ScrolledChildPages.java, VectorSearchMemoryAccess.java

## VectorSearchMemoryAccess.java
- 이 파일을 씀 (4): service:search/vector/ AbstractVectorIndexService.java, ElasticSearchVectorService.java, OpenSearchVectorService.java, VectorMemoryAdmission.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:resources/context/ ContextMemoryVisibility.java; service:search/indexes/ ContextMemoryIndex.java; service:search/opensearch/queries/ OpenSearchQueryBuilderFactory.java; service:search/security/ ContextMemoryAnchorPins.java, ContextMemorySearchVisibility.java; service:search/vector/ ChunkSetStore.java, VectorIndexService.java, VectorSearchCompleteness.java, VectorSearchParameters.java, VectorSearchQueryBuilder.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/teams/ user.json; schema:type/ entityReference.json

## VectorSearchParameters.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, SemanticSearchTool.java; service:search/vector/ AbstractVectorIndexService.java, ElasticSearchVectorService.java, OpenSearchVectorService.java, VectorIndexService.java, VectorMemoryAdmission.java, VectorSearchMemoryAccess.java, VectorSearchQueryBuilder.java, VectorSearchRbacFilter.java
- 이 파일이 씀 (2): service:search/ SearchAccessDecision.java; service:security/policyevaluator/ SubjectContext.java

## VectorSearchQueryBuilder.java
- 이 파일을 씀 (5): service:search/ SearchRepository.java; service:search/vector/ AbstractVectorIndexService.java, ElasticSearchVectorService.java, OpenSearchVectorService.java, VectorSearchMemoryAccess.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/indexes/ ContextMemoryIndex.java; service:search/opensearch/queries/ OpenSearchQueryBuilderFactory.java; service:search/security/ ContextMemoryAnchorPins.java, ContextMemorySearchVisibility.java; service:search/vector/ VectorDocBuilder.java, VectorSearchParameters.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/teams/ user.json; schema:type/ status.json

## VectorSearchRbacFilter.java
- 이 파일을 씀 (3): service:search/vector/ AbstractVectorIndexService.java, ElasticSearchVectorService.java, OpenSearchVectorService.java
- 이 파일이 씀 (8): service:search/elasticsearch/queries/ ElasticQueryDsl.java; service:search/opensearch/queries/ OpenSearchQueryDsl.java; service:search/queries/ OMQueryBuilder.java, SearchQueryDsl.java; service:search/security/ RBACConditionEvaluator.java; service:search/vector/ VectorSearchParameters.java; service:security/listaccess/ PolicyPushdownCache.java; service:security/policyevaluator/ SubjectContext.java
