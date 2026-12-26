# openmetadata-service/src/main/java/org/openmetadata/service/search

검색 계층 공통 코드. SearchRepository, SearchGateway, ReadPolicyFactory 가 읽기 정책을 만들고, ColumnAggregator 와 QueryFilterParser, 인덱스 재생성과 매핑 버전 추적을 맡는다.

## AbstractSearchSourceBuilderFactory.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java; service:search/opensearch/ OpenSearchSourceBuilderFactory.java
- 이 파일이 씀 (1): service:search/ SearchSourceBuilderFactory.java
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json

## ColumnFilterMatcher.java
- 이 파일을 씀 (3): service:search/ LineagePathPreserver.java; service:search/elasticsearch/ ESLineageGraphBuilder.java; service:search/opensearch/ OSLineageGraphBuilder.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/ ColumnMetadataCache.java
- 쓰는 스키마 (2): schema:api/lineage/ esLineageData.json; schema:type/ entityLineage.json

## ColumnLineageReconciler.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchEntityManager.java; service:search/opensearch/ OpenSearchEntityManager.java
- 이 파일이 씀 (3): service:search/ SearchRetryUtil.java, SearchUtils.java, UpdateByQueryReconciler.java

## ColumnMetadataCache.java
- 이 파일을 씀 (5): service:search/ ColumnFilterMatcher.java, LineagePathPreserver.java; service:search/elasticsearch/ ESLineageGraphBuilder.java; service:search/lineage/ AbstractLineageGraphBuilder.java; service:search/opensearch/ OSLineageGraphBuilder.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## CustomPropertySearchFields.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java; service:search/opensearch/ OpenSearchSourceBuilderFactory.java

## DataInsightAggregatorClient.java
- 이 파일을 씀 (3): service:search/ SearchClient.java; service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java; service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 쓰는 스키마 (2): schema:dataInsight/ dataInsightChartResult.json; schema:entity/data/ queryCostSearchResult.json

## DataInsightMetricFilter.java
- 이 파일을 씀 (4): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchDynamicChartAggregatorInterface.java, ElasticSearchLineChartAggregator.java; service:search/opensearch/dataInsightAggregator/ OpenSearchDynamicChartAggregatorInterface.java, OpenSearchLineChartAggregator.java
- 쓰는 스키마 (1): schema:dataInsight/custom/ lineChart.json

## DefaultInheritedFieldEntitySearch.java
- 이 파일을 씀 (6): service:jdbi3/ DataProductRepository.java, DomainRepository.java, GlossaryTermRepository.java, TagRepository.java, TeamRepository.java, UserRepository.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/ InheritedFieldEntitySearch.java, QueryFilterBuilder.java, SearchAggregation.java, SearchAggregationNode.java, SearchClient.java, SearchConstants.java, SearchListFilter.java, SearchRepository.java, SearchGateway.java; service:security/listaccess/ AccessScope.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:search/ searchRequest.json; schema:type/ entityReference.json

## DefaultRecreateHandler.java
- 이 파일을 씀 (4): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java, SearchIndexApp.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexExecutor.java; service:search/ RecreateWithEmbeddings.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/searchIndex/ ReindexingMetrics.java; service:jdbi3/ CollectionDAO.java; service:search/ EntityReindexContext.java, IndexMappingVersionTracker.java, RecreateIndexHandler.java, ReindexContext.java, SearchClient.java, SearchRepository.java, TestCaseResultDomains.java, IndexManagementClient.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## DefaultSearchRepositoryProvider.java
- 이 파일을 씀 (1): service:search/ SearchRepositoryFactory.java
- 이 파일이 씀 (2): service:search/ SearchRepository.java, SearchRepositoryProvider.java
- 쓰는 스키마 (1): schema:configuration/ elasticSearchConfiguration.json

## DisabledIndexGuard.java
- 이 파일을 씀 (1): service:search/ SearchGateway.java

## EntityBuilderConstant.java
- 이 파일을 씀 (18): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RootCauseAnalysisTool.java, SearchMetadataTool.java; service:jdbi3/ DataProductRepository.java, DomainRepository.java, EntityTimeSeriesRepository.java, TeamRepository.java; service:resources/dqtests/ TestCaseResultResource.java; service:search/ SearchIndexUtils.java; service:search/elasticsearch/ ElasticSearchSearchManager.java, ElasticSearchSourceBuilderFactory.java; service:search/indexes/ ContainerIndex.java, DashboardDataModelIndex.java, QueryIndex.java, SearchIndex.java, TestCaseIndex.java, TopicIndex.java; service:search/opensearch/ OpenSearchSearchManager.java, OpenSearchSourceBuilderFactory.java

## EntityManagementClient.java
- 이 파일을 씀 (6): service:search/ InheritedFieldPropagationCheck.java, SearchClient.java; service:search/elasticsearch/ ElasticSearchClient.java, ElasticSearchEntityManager.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchEntityManager.java
- 이 파일이 씀 (1): service:security/listaccess/ AccessScope.java
- 쓰는 스키마 (3): schema:api/entityRelationship/ searchSchemaEntityRelationshipResult.json; schema:api/lineage/ esLineageData.json; schema:type/ entityReference.json

## EntityReindexContext.java
- 이 파일을 씀 (8): service:apps/bundles/searchIndex/ DistributedReindexFinalizer.java, EntityReindexContextMapper.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexExecutor.java; service:search/ DefaultRecreateHandler.java, RecreateIndexHandler.java, RecreateWithEmbeddings.java, SearchRepository.java, TimeSeriesIndexRebuild.java

## EntityRelationshipPermissionFilter.java
- 이 파일을 씀 (2): service:resources/databases/ DatabaseSchemaResource.java, TableResource.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:search/ TableDocumentReferences.java; service:security/ Authorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (7): schema:api/entityRelationship/ esEntityRelationshipData.json, relationshipRef.json, searchEntityRelationshipResult.json, searchSchemaEntityRelationshipResult.json; schema:type/ entityReference.json, include.json; schema:type/entityRelationship/ nodeInformation.json

## GenericClient.java
- 이 파일을 씀 (3): service:search/ SearchClient.java; service:search/elasticsearch/ ElasticSearchGenericManager.java; service:search/opensearch/ OpenSearchGenericManager.java
- 이 파일이 씀 (4): service:exception/ CatalogExceptionMessage.java, CustomExceptionMessage.java; service:search/ SearchHealthStatus.java; service:seeding/ SeedDataGate.java

## HighlightFieldClassifier.java
- 이 파일을 씀 (2): service:resources/system/ SearchSettingsHandler.java; service:search/opensearch/ OpenSearchSourceBuilderFactory.java
- 이 파일이 씀 (3): service:search/ IndexMappingProperties.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMappingLoader.java

## IndexManagementClient.java
- 이 파일을 씀 (13): service:apps/bundles/searchIndex/ OrphanedIndexCleaner.java, SearchIndexMetrics.java; service:jdbi3/ SystemRepository.java, TestCaseRepository.java; service:resources/search/ SearchResource.java; service:search/ SearchClient.java, DefaultRecreateHandler.java, SearchRepository.java, TestCaseResultDomains.java, TimeSeriesIndexRebuild.java; service:search/elasticsearch/ ElasticSearchIndexManager.java; service:search/opensearch/ OpenSearchIndexManager.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java

## IndexMappingProperties.java
- 이 파일을 씀 (1): service:search/ HighlightFieldClassifier.java

## IndexMappingVersionTracker.java
- 이 파일을 씀 (4): service:jdbi3/ SystemRepository.java; service:search/ DefaultRecreateHandler.java, TimeSeriesIndexRebuild.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (10): service:exception/ IndexMappingHashException.java; service:jdbi3/ CollectionDAO.java, IndexMappingVersionDAO.java; service:search/ LifeCycleIndexMapping.java, SearchFieldLimits.java, SearchIndexSettings.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, VersionUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java, IndexMappingLoader.java
- 쓰는 스키마 (1): schema:configuration/ elasticSearchConfiguration.json

## InheritedFieldEntitySearch.java
- 이 파일을 씀 (8): service:jdbi3/ DataProductRepository.java, DomainRepository.java, GlossaryTermRepository.java, TagRepository.java, TeamRepository.java, UserRepository.java; service:search/ DefaultInheritedFieldEntitySearch.java, QueryFilterBuilder.java
- 이 파일이 씀 (2): service:search/ SearchConstants.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## InheritedFieldPropagationCheck.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (3): service:search/ EntityManagementClient.java, SearchIndexRetryQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ entityHistory.json

## InheritedReferenceListPropagation.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ EntityDAO.java, EntityRepository.java; service:search/ InheritedReferenceReconciler.java, SearchClient.java, SearchRepository.java; service:search/indexes/ SearchIndex.java; service:util/ PerRequestContextCleaner.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, include.json

## InheritedReferenceReconciler.java
- 이 파일을 씀 (3): service:search/ InheritedReferenceListPropagation.java, SearchIndexRetryWorker.java, SearchRepository.java

## IoThreadWatcher.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchClient.java; service:search/opensearch/ OpenSearchClient.java

## LifeCycleIndexMapping.java
- 이 파일을 씀 (2): service:search/ IndexMappingVersionTracker.java, SearchRepository.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## LineagePathPreserver.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ESLineageGraphBuilder.java; service:search/opensearch/ OSLineageGraphBuilder.java
- 이 파일이 씀 (3): service:search/ ColumnFilterMatcher.java, ColumnMetadataCache.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/lineage/ nodeInformation.json, searchLineageResult.json

## LuceneQuerySyntax.java
- 이 파일을 씀 (3): service:search/ SearchSourceBuilderFactory.java; service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java; service:search/opensearch/ OpenSearchSourceBuilderFactory.java

## OntologyChunkIndex.java
- 이 파일을 씀 (3): service:search/ OntologyTermBulkWrite.java, SearchRepository.java; service:search/vector/ AbstractVectorIndexService.java
- 이 파일이 씀 (5): service:/ Entity.java; service:search/ OntologyTermSearch.java, SearchClient.java; service:search/indexes/ OntologyTermIndex.java; service:search/opensearch/ OpenSearchClient.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## OntologyTermBulkWrite.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (9): service:search/ OntologyChunkIndex.java, OntologyTermSearch.java, SearchClient.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/indexes/ OntologyTermIndex.java; service:search/vector/ StoredEmbeddingReuse.java, VectorIndexService.java; service:search/vector/client/ EmbeddingClient.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## OntologyTermSearch.java
- 이 파일을 씀 (17): service:jdbi3/ OntologyRepository.java, TableRepository.java; service:ontology/ OntologyConceptBindingService.java, OntologyReleaseActivation.java; service:resources/search/ SearchResource.java; service:search/ OntologyChunkIndex.java, OntologyTermBulkWrite.java, RecreateWithEmbeddings.java, SearchIndexRetryWorker.java, SearchIndexUtils.java, SearchRepository.java, SearchUtils.java; service:search/indexes/ OntologyTermIndex.java; service:search/vector/ AbstractVectorIndexService.java, VectorDocBuilder.java, VectorEmbeddingHandler.java; service:search/vector/utils/ EmbeddedEntityTypes.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ CollectionDAO.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java, EntityRepository.java; service:ontology/ OntologyBindingRules.java, OntologyReleaseReader.java; service:search/indexes/ OntologyTermIndex.java; service:search/security/ FieldVisibility.java; service:search/vector/ VectorDocBuilder.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, OntologyEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/data/ ontologyConcept.json, ontologyProperty.json, table.json; schema:type/ entityReference.json, include.json, ontologyConceptBindings.json, ontologyReleaseMember.json

## ParseTags.java
- 이 파일을 씀 (5): service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps/ TagAndTierSourcesStep.java; service:search/indexes/ ColumnSearchIndex.java, PipelineExecutionIndex.java, QueryCostRecordIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## PrimaryShardReadiness.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchIndexManager.java; service:search/opensearch/ OpenSearchIndexManager.java

## PropagationDescriptor.java
- 이 파일을 씀 (12): service:jdbi3/ DataProductRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, DomainRepository.java, EntityRepository.java, GlossaryTermRepository.java, KnowledgePageRepository.java, ServiceEntityRepository.java, TableRepository.java, TagRepository.java; service:search/ PropagationNoop.java, SearchRepository.java

## PropagationNoop.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/ PropagationDescriptor.java
- 쓰는 스키마 (1): schema:type/ entityHistory.json

## QueryCostIndexRebuild.java
- 이 파일을 씀 (1): service:search/ TimeSeriesIndexRebuild.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ CollectionDAO.java; service:search/ SearchRepository.java, TimeSeriesIndexRebuild.java

## QueryFilterBuilder.java
- 이 파일을 씀 (4): service:jdbi3/ DataProductRepository.java, DomainRepository.java, TeamRepository.java; service:search/ DefaultInheritedFieldEntitySearch.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/ InheritedFieldEntitySearch.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## QueryFilterParser.java
- 이 파일을 씀 (1): service:search/lineage/ LineageFilterClassifier.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## QueryFilterShape.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchSearchManager.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java

## QueuedFieldValue.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (2): openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ entityHistory.json

## ReadOperation.java
- 이 파일을 씀 (13): service:resources/search/ SearchResource.java; service:search/ ReadPolicyFactory.java, SearchEngine.java, SearchGateway.java, SearchRepository.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchDataInsightAggregatorManager.java, ElasticSearchEngine.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchDataInsightAggregatorManager.java, OpenSearchEngine.java, OpenSearchSearchManager.java
- 이 파일이 씀 (9): service:dataInsight/ DataInsightChartQuery.java; service:search/ SearchAccessDecision.java, SearchAggregation.java, SearchClient.java, SearchResultListMapper.java, SearchSortFilter.java, ValueReads.java; service:search/security/ ContextMemoryAnchorPins.java, ContextMemorySearchVisibility.java
- 쓰는 스키마 (6): schema:configuration/ searchSettings.json; schema:dataInsight/custom/ dataInsightCustomChartResultList.json; schema:entity/context/ contextMemoryStatus.json; schema:search/ aggregationRequest.json, searchRequest.json; schema:tests/ dataQualityReport.json

## ReadPolicy.java
- 이 파일을 씀 (14): service:search/ ReadPolicyFactory.java, SearchEngine.java, SearchGateway.java, SearchPolicyRenderer.java; service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchAggregationManager.java, ElasticSearchDataInsightAggregatorManager.java, ElasticSearchEngine.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchDataInsightAggregatorManager.java, OpenSearchEngine.java, OpenSearchRbacQueries.java, OpenSearchSearchManager.java
- 이 파일이 씀 (4): service:search/security/ DataInsightSnapshotPolicy.java, IndexFieldPresence.java; service:security/listaccess/ RowPredicate.java; service:security/policyevaluator/ SubjectContext.java

## ReadPolicyFactory.java
- 이 파일을 씀 (6): service:search/ SearchGateway.java, SearchRepository.java; service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchRbacQueries.java, OpenSearchSearchManager.java
- 이 파일이 씀 (17): service:/ Entity.java; service:search/ ReadOperation.java, ReadPolicy.java, SearchAccessDecision.java, SearchRepository.java, SearchUtils.java; service:search/security/ ContextMemorySearchVisibility.java, DataInsightCopyIndexes.java, DataInsightSnapshotPolicy.java, FieldVisibility.java, IndexFieldPresence.java, NonNestedOwnerIndexes.java, RBACConditionEvaluator.java; service:security/listaccess/ AccessScope.java, RowPredicate.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemoryStatus.json

## RecreateIndexHandler.java
- 이 파일을 씀 (6): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java, DistributedReindexFinalizer.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexExecutor.java; service:search/ DefaultRecreateHandler.java, SearchRepository.java, TimeSeriesIndexRebuild.java
- 이 파일이 씀 (2): service:search/ EntityReindexContext.java, ReindexContext.java

## RecreateWithEmbeddings.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (8): service:/ Entity.java; service:search/ DefaultRecreateHandler.java, EntityReindexContext.java, OntologyTermSearch.java, ReindexContext.java, SearchRepository.java; service:search/vector/ VectorIndexService.java; service:search/vector/utils/ EmbeddedEntityTypes.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## ReindexContext.java
- 이 파일을 씀 (15): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java, DistributedReindexFinalizer.java, ElasticSearchBulkSink.java, EmbeddingEnricher.java, EmbeddingTargets.java, EntityReindexContextMapper.java, OpenSearchBulkSink.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, DistributedSearchIndexExecutor.java, PartitionWorker.java; service:search/ DefaultRecreateHandler.java, RecreateIndexHandler.java, RecreateWithEmbeddings.java, SearchRepository.java, TimeSeriesIndexRebuild.java

## SearchAccessDecision.java
- 이 파일을 씀 (11): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SearchMetadataTool.java; service:resources/lineage/ LineageResource.java; service:resources/search/ SearchResource.java; service:search/ ReadOperation.java, ReadPolicyFactory.java, SearchGateway.java, SearchRepository.java; service:search/lineage/ SearchHitLineageFilter.java; service:search/vector/ AbstractVectorIndexService.java, VectorIndexService.java, VectorSearchParameters.java
- 이 파일이 씀 (1): service:search/ SearchUtils.java

## SearchAggregation.java
- 이 파일을 씀 (15): service:jdbi3/ EntityTimeSeriesRepository.java, TestCaseRepository.java, TestSuiteRepository.java; service:lineage/ LineageSceneCounts.java; service:search/ DefaultInheritedFieldEntitySearch.java, ReadOperation.java, SearchGateway.java, SearchIndexUtils.java, SearchRepository.java, ValueReads.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java; service:search/elasticsearch/aggregations/ ElasticTermsAggregations.java; service:search/opensearch/ OpenSearchAggregationManager.java; service:search/opensearch/aggregations/ OpenTermsAggregations.java; service:search/security/ FieldVisibility.java
- 이 파일이 씀 (1): service:search/ SearchAggregationNode.java
- 쓰는 스키마 (1): schema:tests/ dataQualityReport.json

## SearchAggregationNode.java
- 이 파일을 씀 (38): service:jdbi3/ EntityTimeSeriesRepository.java, TestCaseRepository.java; service:lineage/ LineageSceneCounts.java; service:search/ DefaultInheritedFieldEntitySearch.java, SearchAggregation.java, SearchIndexUtils.java, ValueReads.java; service:search/elasticsearch/aggregations/ ElasticAggregations.java, ElasticAggregationsBuilder.java, ElasticAvgAggregations.java, ElasticBucketSelectorAggregations.java, ElasticBucketSortAggregations.java, ElasticCardinalityAggregations.java, ElasticDateHistogramAggregations.java, ElasticFilterAggregations.java, ElasticMaxAggregations.java, ElasticMinAggregations.java, ElasticNestedAggregations.java, ElasticStatsBucketAggregations.java, ElasticTermsAggregations.java, ElasticTopHitsAggregations.java, ElasticValueCountAggregations.java; service:search/opensearch/aggregations/ OpenAggregations.java, OpenAggregationsBuilder.java, OpenAvgAggregations.java, OpenBucketSelectorAggregations.java, OpenBucketSortAggregations.java, OpenCardinalityAggregations.java, OpenDateHistogramAggregations.java, OpenFilterAggregations.java, OpenMaxAggregations.java, OpenMinAggregations.java, OpenNestedAggregations.java, OpenStatsBucketAggregations.java, OpenTermsAggregations.java, OpenTopHitsAggregations.java, OpenValueCountAggregations.java; service:search/security/ FieldVisibility.java

## SearchClient.java
- 이 파일을 씀 (67): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SearchMetadataTool.java; service:/ OpenMetadataServerHealthCheck.java; service:aicontext/ AIContextFinder.java, ConceptContextCatalog.java, PersonaContextRuleValidation.java; service:apps/bundles/insights/ DataInsightsReportApp.java, DataInsightsApp.java; service:apps/bundles/insights/search/ DataAssetsStreamLifecycle.java; service:apps/bundles/insights/workflows/dataAssets/ TestCaseSnapshotStore.java; service:apps/bundles/searchIndex/ OpenSearchIndexSink.java, OrphanedIndexCleaner.java, SearchIndexClusterValidator.java; service:context/center/ SemanticMemoryDuplicateFinder.java; service:jdbi3/ ClassificationRepository.java, DataInsightSystemChartRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, LineageRepository.java, TableRepository.java, TagRepository.java, TestSuiteRepository.java, DataProductRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, KnowledgePageRepository.java, PipelineRepository.java, SystemRepository.java; service:lineage/ LineageSceneLoader.java, LineageSceneSearch.java; service:migration/utils/v172/ MigrationUtil.java; service:resources/search/ SearchResource.java; service:resources/testsupport/ TestSupportSearchResource.java; service:search/ DefaultInheritedFieldEntitySearch.java, DefaultRecreateHandler.java, InheritedReferenceListPropagation.java, OntologyChunkIndex.java, OntologyTermBulkWrite.java, ReadOperation.java, SearchClusterMetrics.java, SearchEntityTypeCounts.java, SearchIndexUtils.java, SearchRepository.java, SearchUtils.java, SearchIndexRetryWorker.java, TimeSeriesIndexRebuild.java; service:search/elasticsearch/ ESEntityRelationshipGraphBuilder.java, ESLineageGraphBuilder.java, ElasticSearchClient.java, ElasticSearchEntityManager.java, ElasticSearchSearchManager.java, EsUtils.java, ElasticSearchIndexSink.java; service:search/fitness/ SearchClusterFitnessAnalyzer.java, SearchRestProbe.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDepthWalk.java; service:search/opensearch/ OSEntityRelationshipGraphBuilder.java, OSLineageGraphBuilder.java, OpenSearchClient.java, OpenSearchEntityManager.java, OpenSearchSearchManager.java, OsUtils.java, OpenSearchIndexSink.java; service:search/security/ FieldVisibility.java; service:util/ LineageUtil.java, OpenMetadataOperations.java; service:workflows/searchIndex/ ReindexingUtil.java
- 이 파일이 씀 (16): service:exception/ CatalogExceptionMessage.java, CustomExceptionMessage.java; service:search/ DataInsightAggregatorClient.java, EntityManagementClient.java, GenericClient.java, IndexManagementClient.java, SearchEngine.java, SearchManagementClient.java, SearchSortFilter.java; service:search/lineage/ LineageVisibility.java; service:search/queries/ SearchQueryDsl.java; service:search/security/ NonNestedOwnerIndexes.java, RBACConditionEvaluator.java; service:security/listaccess/ AccessScope.java; service:util/ PerRequestContextCleaner.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (8): schema:api/entityRelationship/ searchEntityRelationshipRequest.json, searchEntityRelationshipResult.json; schema:api/lineage/ entityCountLineageRequest.json, lineagePaginationInfo.json, searchLineageRequest.json, searchLineageResult.json; schema:configuration/ elasticSearchConfiguration.json; schema:type/ entityReference.json

## SearchClusterMetrics.java
- 이 파일을 씀 (6): service:apps/bundles/searchIndex/ ReindexingConfiguration.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java; service:search/ SearchIndexRetryWorker.java, SearchRepository.java; service:search/elasticsearch/ ElasticSearchGenericManager.java; service:search/opensearch/ OpenSearchGenericManager.java
- 이 파일이 씀 (6): service:search/ SearchClient.java, SearchNodeRoles.java, SearchRepository.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/fitness/ SearchRestProbe.java; service:search/opensearch/ OpenSearchClient.java
- 쓰는 스키마 (1): schema:configuration/ elasticSearchConfiguration.json

## SearchConstants.java
- 이 파일을 씀 (14): service:aicontext/ AIContextFinder.java; service:jdbi3/ ClassificationRepository.java, EntityRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, TagRepository.java; service:search/ DefaultInheritedFieldEntitySearch.java, InheritedFieldEntitySearch.java, SearchEntityTypeCounts.java, SearchRankingHelper.java, SearchRepository.java, TaggedAssetLookup.java; service:search/lineage/ LineageDepthWalk.java; service:workflows/searchIndex/ ReindexingUtil.java

## SearchEngine.java
- 이 파일을 씀 (6): service:search/ SearchClient.java, SearchGateway.java; service:search/elasticsearch/ ElasticSearchClient.java, ElasticSearchEngine.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchEngine.java
- 이 파일이 씀 (4): service:search/ ReadOperation.java, ReadPolicy.java, SearchRepository.java, SearchResultListMapper.java
- 쓰는 스키마 (2): schema:dataInsight/custom/ dataInsightCustomChartResultList.json; schema:tests/ dataQualityReport.json

## SearchEngineErrors.java
- 이 파일을 씀 (4): service:search/elasticsearch/ ElasticSearchEntityManager.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchEntityManager.java, OpenSearchSearchManager.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/ SearchRepository.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java, SearchIndexNotFoundException.java

## SearchEntityTypeCounts.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchSearchManager.java
- 이 파일이 씀 (7): service:monitoring/ RequestLatencyContext.java; service:search/ SearchClient.java, SearchConstants.java, SearchRankingHelper.java, SearchRepository.java; service:util/ AsyncService.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:configuration/ searchSettings.json; schema:search/ searchRequest.json

## SearchFieldLimits.java
- 이 파일을 씀 (6): service:search/ IndexMappingVersionTracker.java, SearchIndexSettings.java, SearchRepository.java; service:search/indexes/ ColumnIndex.java, ColumnSearchIndex.java, SchemaFieldFlattener.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMappingLoader.java
- 쓰는 스키마 (1): schema:configuration/ elasticSearchConfiguration.json

## SearchGateway.java
- 이 파일을 씀 (6): service:jdbi3/ DataInsightSystemChartRepository.java, KpiRepository.java; service:resources/search/ SearchResource.java; service:search/ SearchRepository.java, TaggedAssetLookup.java, DefaultInheritedFieldEntitySearch.java
- 이 파일이 씀 (13): service:dataInsight/ DataInsightChartQuery.java; service:search/ DisabledIndexGuard.java, ReadOperation.java, ReadPolicy.java, ReadPolicyFactory.java, SearchAccessDecision.java, SearchAggregation.java, SearchEngine.java, SearchResultListMapper.java, ValueReads.java; service:search/security/ ContextMemorySearchEvidence.java; service:security/listaccess/ AccessScope.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java
- 쓰는 스키마 (6): schema:configuration/ searchSettings.json; schema:dataInsight/custom/ dataInsightCustomChart.json, dataInsightCustomChartResultList.json; schema:search/ aggregationRequest.json, searchRequest.json; schema:tests/ dataQualityReport.json

## SearchHealthStatus.java
- 이 파일을 씀 (8): service:jdbi3/ SystemRepository.java; service:monitoring/ DatabseAndSearchServiceStatusJob.java; service:resources/search/ SearchResource.java; service:search/ GenericClient.java; service:search/elasticsearch/ ElasticSearchClient.java, ElasticSearchGenericManager.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchGenericManager.java

## SearchIndexFactory.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (74): service:/ Entity.java; service:search/indexes/ APICollectionIndex.java, APIEndpointIndex.java, APIServiceIndex.java, AggregatedCostAnalysisReportDataIndex.java, AiApplicationIndex.java, AiFrameworkControlIndex.java, AiGovernanceFrameworkIndex.java, AiGovernancePolicyIndex.java, AiSkillIndex.java, AuditReportIndex.java, ChartIndex.java, ClassificationIndex.java, ContainerIndex.java, ContextFileIndex.java, ContextMemoryIndex.java, DashboardDataModelIndex.java, DashboardIndex.java, DashboardServiceIndex.java, DataContractIndex.java, DataProductIndex.java, DatabaseIndex.java, DatabaseSchemaIndex.java, DatabaseServiceIndex.java, DirectoryIndex.java, DomainIndex.java, DriveServiceIndex.java, EntityReportDataIndex.java, FileIndex.java, FolderIndex.java, GlossaryIndex.java, GlossaryTermIndex.java, IngestionPipelineIndex.java, LlmModelIndex.java, LlmServiceIndex.java, McpExecutionIndex.java, McpServerIndex.java, McpServiceIndex.java, MessagingServiceIndex.java, MetadataServiceIndex.java, MetricGroupIndex.java, MetricIndex.java, MlModelIndex.java, MlModelServiceIndex.java, OntologyTermIndex.java, PageIndex.java, PipelineExecutionIndex.java, PipelineIndex.java, PipelineServiceIndex.java, PromptTemplateIndex.java, QueryCostRecordIndex.java, QueryIndex.java, RawCostAnalysisReportDataIndex.java, RelationshipTypeIndex.java, SearchEntityIndex.java, SearchIndex.java, SearchServiceIndex.java, SecurityServiceIndex.java, SpreadsheetIndex.java, StorageServiceIndex.java, StoredProcedureIndex.java, TableIndex.java, TagIndex.java, TeamIndex.java, TestCaseIndex.java, TestCaseResolutionStatusIndex.java, TestCaseResultIndex.java, TestSuiteIndex.java, TopicIndex.java, UserIndex.java, WebAnalyticEntityViewReportDataIndex.java, WebAnalyticUserActivityReportDataIndex.java, WorksheetIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyEntityInterface.java
- 쓰는 스키마 (64): schema:analytics/ reportData.json; schema:entity/ai/ aiApplication.json, aiFrameworkControl.json, aiGovernanceFramework.json, aiGovernancePolicy.json, aiSkill.json, auditReport.json, llmModel.json, mcpExecution.json, mcpServer.json, promptTemplate.json; schema:entity/classification/ classification.json, tag.json; schema:entity/context/ contextMemory.json; schema:entity/data/ apiCollection.json, apiEndpoint.json, chart.json, container.json, contextFile.json, dashboard.json, dashboardDataModel.json, dataContract.json, database.json, databaseSchema.json, directory.json, file.json, folder.json, glossary.json, glossaryTerm.json, metric.json, metricGroup.json, mlmodel.json, page.json, pipeline.json, query.json, queryCostRecord.json, relationshipType.json, spreadsheet.json, storedProcedure.json, table.json, topic.json, worksheet.json; schema:entity/domains/ dataProduct.json, domain.json; schema:entity/services/ apiService.json, dashboardService.json, databaseService.json, driveService.json, llmService.json, mcpService.json, messagingService.json, metadataService.json, mlmodelService.json, pipelineService.json, searchService.json, securityService.json, storageService.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ team.json, user.json; schema:tests/ basic.json, testCase.json, testCaseResolutionStatus.json, testSuite.json

## SearchIndexRetryQueue.java
- 이 파일을 씀 (20): openmetadata-service/src/main/java/org/openmetadata/csv/ CsvSearchBatch.java; service:events/lifecycle/ EntityLifecycleEventDispatcher.java; service:events/lifecycle/handlers/ SearchIndexHandler.java; service:jdbi3/ DataProductRepository.java, EntityRepository.java, LineageRepository.java, TestSuiteRepository.java; service:resources/apps/ AppResource.java; service:search/ InheritedFieldPropagationCheck.java, SearchIndexRetryWorker.java, SearchRepository.java, SearchUtils.java, TestCaseResultDomains.java, UpdateByQueryOutcome.java; service:search/elasticsearch/ ElasticSearchClient.java, ElasticSearchEntityManager.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchEntityManager.java; service:search/vector/ VectorEmbeddingHandler.java; service:util/ LineageUtil.java
- 이 파일이 씀 (6): service:/ Entity.java; service:jdbi3/ CollectionDAO.java, DeadlockRetry.java, SearchReindexDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:type/ changeSummaryMap.json, entityHistory.json, entityReference.json

## SearchIndexRetryWorker.java
- 이 파일이 씀 (25): service:/ Entity.java; service:apps/bundles/searchIndex/ BulkSink.java; service:cache/ CacheBundle.java, CachedReadBundle.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, SearchReindexDAOs.java, TestCaseRepository.java, TestSuiteRepository.java, CoreRelationshipDAOs.java; service:search/ InheritedReferenceReconciler.java, OntologyTermSearch.java, SearchClusterMetrics.java, SearchIndexRetryQueue.java, SearchRepository.java, SearchClient.java; service:search/vector/ ChildChunkAccessRefresh.java, VectorIndexService.java; service:search/vector/utils/ EmbeddedEntityTypes.java; service:util/ PerRequestContextCleaner.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 쓰는 스키마 (5): schema:tests/ testSuite.json; schema:type/ entityHistory.json, entityReference.json, entityRelationship.json, include.json

## SearchIndexSettings.java
- 이 파일을 씀 (2): service:search/ IndexMappingVersionTracker.java, SearchRepository.java
- 이 파일이 씀 (2): service:search/ SearchFieldLimits.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## SearchIndexUtils.java
- 이 파일을 씀 (25): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps/ CustomPropertiesStep.java, DescriptionSourcesStep.java, DescriptionStatsStep.java, TagAndTierSourcesStep.java; service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, OpenSearchBulkSink.java; service:jdbi3/ EntityRepository.java, TestSuiteRepository.java; service:rdf/translator/ RdfPropertyMapper.java; service:search/ SearchRepository.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchEntityManager.java; service:search/indexes/ ColumnSearchIndex.java, ContainerIndex.java, DashboardDataModelIndex.java, SearchIndex.java, TableIndex.java, TestCaseIndex.java, TestCaseResultIndex.java, TopicIndex.java, WorksheetIndex.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchEntityManager.java; service:search/vector/ VectorDocBuilder.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, TypeRegistry.java; service:apps/bundles/insights/search/ DataInsightsSearchInterface.java; service:jdbi3/ DataInsightSystemChartRepository.java; service:search/ EntityBuilderConstant.java, OntologyTermSearch.java, SearchAggregation.java, SearchAggregationNode.java, SearchClient.java, SearchUtils.java; service:util/ Utilities.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ColumnsEntityInterface.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (16): schema:api/lineage/ esLineageData.json; schema:entity/data/ apiEndpoint.json, container.json, dashboardDataModel.json, mlmodel.json, pipeline.json, searchIndex.json, table.json, topic.json, worksheet.json; schema:tests/ dataQualityReport.json; schema:type/ changeSummaryMap.json, entityHistory.json, entityReference.json, schema.json, tagLabel.json

## SearchListFilter.java
- 이 파일을 씀 (18): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RootCauseAnalysisTool.java; service:jdbi3/ EntityRepository.java, EntityTimeSeriesRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestCaseResultRepository.java, TestSuiteRepository.java; service:resources/ EntityResource.java, EntityTimeSeriesResource.java; service:resources/context/ ContextMemoryResource.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java, TestSuiteResource.java; service:resources/knowledge/ KnowledgePageResource.java; service:search/ DefaultInheritedFieldEntitySearch.java, SearchRepository.java; service:util/ EntityUtil.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ DataQualityDimensionRepository.java, Filter.java, TestCaseRepository.java; service:search/capability/ EntityIndexCapability.java, EntityIndexCapabilityRegistry.java; service:search/security/ ContextMemoryAnchorPins.java, ContextMemorySearchVisibility.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemoryStatus.json; schema:type/ include.json

## SearchManagementClient.java
- 이 파일을 씀 (3): service:search/ SearchClient.java; service:search/elasticsearch/ ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchSearchManager.java
- 이 파일이 씀 (2): service:search/ SearchResultListMapper.java; service:security/listaccess/ AccessScope.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json

## SearchNodeRoles.java
- 이 파일을 씀 (2): service:search/ SearchClusterMetrics.java; service:search/fitness/ ReindexDiskPreflight.java

## SearchPolicyRenderer.java
- 이 파일을 씀 (4): service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchDataInsightAggregatorManager.java; service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java, OpenSearchRbacQueries.java
- 이 파일이 씀 (10): service:search/ ReadPolicy.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:search/security/ DataInsightSnapshotPolicy.java, IndexFieldPresence.java, SearchPolicyPushdown.java; service:security/listaccess/ PolicyPushdown.java, PushdownPlan.java, RowPredicate.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java

## SearchPropagationLimits.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchEntityManager.java; service:search/opensearch/ OpenSearchEntityManager.java

## SearchRankingHelper.java
- 이 파일을 씀 (5): service:search/ SearchEntityTypeCounts.java; service:search/elasticsearch/ ElasticSearchSearchManager.java, ElasticSearchSourceBuilderFactory.java; service:search/opensearch/ OpenSearchSearchManager.java, OpenSearchSourceBuilderFactory.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/ SearchConstants.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:configuration/ searchSettings.json; schema:search/ searchRequest.json

## SearchRepository.java
- 이 파일을 씀 (109): openmetadata-service/src/main/java/org/openmetadata/csv/ CsvSearchBatch.java; service:/ Entity.java, OpenMetadataApplication.java, OpenMetadataServerHealthCheck.java; service:aicontext/ AIContextBuilder.java, PersonaContextBuilder.java, PersonaContextRuleValidation.java; service:apps/ AbstractNativeApplication.java, ApplicationHandler.java; service:apps/bundles/autoPilot/ AutoPilotApp.java; service:apps/bundles/cache/ CacheWarmupApp.java; service:apps/bundles/dataContracts/ DataContractValidationApp.java; service:apps/bundles/dataRetention/ DataRetention.java; service:apps/bundles/insights/ DataInsightsApp.java, DataInsightsReportApp.java; service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java, DataInsightsExtension.java; service:apps/bundles/mcp/ McpApplication.java; service:apps/bundles/rdf/ RdfIndexApp.java, RdfInitialIndexRun.java; service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java, ElasticSearchBulkSink.java, EmbeddingEnricher.java, OpenSearchBulkSink.java, OrphanedIndexCleaner.java, ReindexingConfiguration.java, ReindexingOrchestrator.java, SearchIndexApp.java, SearchIndexClusterValidator.java, SearchIndexMetrics.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, StagedIndexRoutingRefresher.java; service:apps/scheduler/ AppScheduler.java, CustomJobFactory.java; service:context/center/ ContextFilePassageService.java, SemanticMemoryDuplicateFinder.java; service:csv/ CsvImportExportJobHandler.java; service:events/lifecycle/handlers/ SearchIndexHandler.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java; service:jdbi3/ DataProductRepository.java, EntityRepository.java, EntityTimeSeriesRepository.java, LineageRepository.java, SystemRepository.java, TestCaseRepository.java, UsageRepository.java, ClassificationRepository.java, ContainerRepository.java, DataQualityDimensionRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, DomainRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, IngestionPipelineRepository.java, KnowledgePageRepository.java, KpiRepository.java, PipelineRepository.java, QueryCostRepository.java, ReportDataRepository.java, TableRepository.java, TagRepository.java, TeamRepository.java, TestCaseResultRepository.java, TestDefinitionRepository.java, TestSuiteRepository.java, UserRepository.java; service:lineage/ LineageSceneCounts.java, LineageSceneLoader.java, LineageSceneResolver.java, LineageSceneSearch.java; service:migration/utils/v172/ MigrationUtil.java; service:monitoring/ DatabseAndSearchServiceStatusJob.java; service:rdf/semantic/ SemanticSearchEngine.java; service:resources/apps/ AppResource.java; service:resources/datainsight/ DataInsightChartResource.java; service:resources/lineage/ LineageResource.java; service:resources/ontology/ RelationshipTypeSeedLoader.java; service:resources/search/ SearchResource.java; service:resources/settings/ SettingsCache.java; service:search/ DefaultInheritedFieldEntitySearch.java, DefaultRecreateHandler.java, DefaultSearchRepositoryProvider.java, InheritedReferenceListPropagation.java, QueryCostIndexRebuild.java, ReadPolicyFactory.java, RecreateWithEmbeddings.java, SearchClusterMetrics.java, SearchEngine.java, SearchEngineErrors.java, SearchEntityTypeCounts.java, SearchIndexRetryWorker.java, SearchRepositoryFactory.java, SearchRepositoryProvider.java, TestCaseResultDomains.java, TimeSeriesIndexRebuild.java; service:search/elasticsearch/ ElasticSearchIndexSink.java, EsUtils.java; service:search/fitness/ ReindexDiskPreflight.java, SearchClusterFitnessAnalyzer.java; service:search/opensearch/ OpenSearchIndexSink.java, OsUtils.java; service:search/security/ FieldVisibility.java, SearchPolicyPushdown.java; service:security/mask/ TestCaseSearchMasker.java, TestCaseAggregationMasker.java; service:util/ EntityUtil.java, LineageUtil.java, OpenMetadataOperations.java
- 이 파일이 씀 (99): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/searchIndex/ BulkRetryPolicy.java, BulkSink.java, ElasticSearchBulkSink.java, OpenSearchBulkSink.java; service:clients/llm/ LlmConfigHolder.java; service:dataInsight/ DataInsightReportAccess.java; service:events/lifecycle/ EntityLifecycleEventDispatcher.java; service:events/lifecycle/handlers/ SearchIndexHandler.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CustomPropertyReferences.java, EntityRepository.java, QueryRepository.java, TestCaseRepository.java; service:monitoring/ RequestLatencyContext.java; service:resources/settings/ SettingsCache.java; service:search/ EntityReindexContext.java, InheritedFieldPropagationCheck.java, InheritedReferenceListPropagation.java, InheritedReferenceReconciler.java, LifeCycleIndexMapping.java, OntologyChunkIndex.java, OntologyTermBulkWrite.java, OntologyTermSearch.java, PropagationDescriptor.java, PropagationNoop.java, QueuedFieldValue.java, ReadOperation.java, ReadPolicyFactory.java, RecreateIndexHandler.java, RecreateWithEmbeddings.java, ReindexContext.java, SearchAccessDecision.java, SearchAggregation.java, SearchClient.java, SearchClusterMetrics.java, SearchConstants.java, SearchFieldLimits.java, SearchGateway.java, SearchIndexFactory.java, SearchIndexRetryQueue.java, SearchIndexSettings.java, SearchIndexUtils.java, SearchListFilter.java, SearchResultCsvExporter.java, SearchResultListMapper.java, SearchSortFilter.java, SearchUtils.java, TestCaseResultDomains.java, IndexManagementClient.java; service:search/capability/ EntityIndexCapability.java, EntityIndexCapabilityRegistry.java; service:search/elasticsearch/ ElasticSearchClient.java, EsUtils.java; service:search/indexes/ ColumnSearchIndex.java, ContextMemoryIndex.java, DocBuildContext.java, PipelineExecutionIndex.java, QueryCostRecordIndex.java, SearchIndex.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDomainFilter.java, LineageFilterClassifier.java, LineageVisibility.java, LineageWalkQueryMatcher.java; service:search/nlq/ NLQService.java, NLQServiceFactory.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchEmbeddingMappings.java; service:search/scripts/ SoftDeleteScript.java; service:search/security/ ContextMemorySearchEvidence.java, FieldVisibility.java, NonNestedOwnerIndexes.java; service:search/vector/ ChildChunkAccessRefresh.java, ElasticSearchVectorService.java, OpenSearchVectorService.java, VectorDocBuilder.java, VectorEmbeddingHandler.java, VectorIndexService.java, VectorSearchQueryBuilder.java; service:search/vector/client/ BedrockEmbeddingClient.java, DjlEmbeddingClient.java, EmbeddingClient.java, GoogleEmbeddingClient.java, OpenAIEmbeddingClient.java, VertexAIEmbeddingClient.java; service:search/vector/utils/ EmbeddedEntityTypes.java; service:security/listaccess/ AccessScope.java; service:security/policyevaluator/ SubjectContext.java; service:seeding/ SeedDataGate.java; service:util/ EntityUtil.java, FullyQualifiedName.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, EntityTimeSeriesInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java, IndexMappingLoader.java
- 쓰는 스키마 (31): schema:analytics/ reportData.json; schema:api/entityRelationship/ searchEntityRelationshipRequest.json, searchEntityRelationshipResult.json; schema:api/lineage/ entityCountLineageRequest.json, lineageAggregationRequest.json, lineagePaginationInfo.json, searchLineageRequest.json, searchLineageResult.json; schema:configuration/ assetCertificationSettings.json, elasticSearchConfiguration.json, llmConfiguration.json, searchSettings.json; schema:dataInsight/ dataInsightChartResult.json; schema:entity/classification/ tag.json; schema:entity/data/ pipeline.json, queryCostSearchResult.json, table.json; schema:search/ aggregationRequest.json, searchRequest.json; schema:settings/ settings.json; schema:system/ eventPublisherJob.json; schema:tests/ dataQualityReport.json, testSuite.json; schema:type/ assetCertification.json, basic.json, entityHistory.json, entityReference.json, entityRelationship.json, include.json, tagLabel.json, usageDetails.json

## SearchRepositoryFactory.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (3): service:search/ DefaultSearchRepositoryProvider.java, SearchRepository.java, SearchRepositoryProvider.java
- 쓰는 스키마 (1): schema:configuration/ elasticSearchConfiguration.json

## SearchRepositoryProvider.java
- 이 파일을 씀 (2): service:search/ DefaultSearchRepositoryProvider.java, SearchRepositoryFactory.java
- 이 파일이 씀 (1): service:search/ SearchRepository.java
- 쓰는 스키마 (1): schema:configuration/ elasticSearchConfiguration.json

## SearchRequestMetrics.java
- 이 파일을 씀 (2): service:search/elasticsearch/ MeteredElasticsearchTransport.java; service:search/opensearch/ MeteredOpenSearchTransport.java

## SearchResultCsvExporter.java
- 이 파일을 씀 (3): service:csv/ CsvImportExportJobHandler.java; service:resources/search/ SearchResource.java; service:search/ SearchRepository.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ RoleRepository.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (2): schema:search/ searchRequest.json; schema:type/ entityReference.json

## SearchResultListMapper.java
- 이 파일을 씀 (16): service:aicontext/ PersonaContextBuilder.java, PersonaContextSourceCache.java; service:context/center/ SemanticMemoryDuplicateFinder.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java; service:jdbi3/ EntityRepository.java, EntityTimeSeriesRepository.java, TestCaseRepository.java; service:search/ ReadOperation.java, SearchEngine.java, SearchGateway.java, SearchManagementClient.java, SearchRepository.java; service:search/elasticsearch/ ElasticSearchClient.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchSearchManager.java

## SearchRetryUtil.java
- 이 파일을 씀 (4): service:search/ ColumnLineageReconciler.java, UpdateByQueryReconciler.java; service:search/elasticsearch/ ElasticSearchEntityManager.java; service:search/opensearch/ OpenSearchEntityManager.java
- 이 파일이 씀 (1): service:search/ SearchUtils.java

## SearchShardFailures.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ShardFailureAwareElasticsearchClient.java; service:search/opensearch/ ShardFailureAwareOpenSearchClient.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java

## SearchSortFilter.java
- 이 파일을 씀 (23): service:aicontext/ PersonaContextBuilder.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java; service:jdbi3/ EntityRepository.java, EntityTimeSeriesRepository.java, KnowledgePageRepository.java, TestCaseRepository.java, TestSuiteRepository.java; service:resources/ EntityResource.java, EntityTimeSeriesResource.java; service:resources/context/ ContextMemoryResource.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java, TestSuiteResource.java; service:resources/knowledge/ KnowledgePageResource.java; service:search/ ReadOperation.java, SearchClient.java, SearchRepository.java, ValueReads.java; service:search/elasticsearch/ ElasticSearchClient.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchSearchManager.java

## SearchSourceBuilderFactory.java
- 이 파일을 씀 (12): service:resources/system/ SearchSettingsHandler.java; service:search/ AbstractSearchSourceBuilderFactory.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchSearchManager.java, ElasticSearchSourceBuilderFactory.java; service:search/elasticsearch/aggregations/ ElasticTermsAggregations.java, ElasticTopHitsAggregations.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchSearchManager.java, OpenSearchSourceBuilderFactory.java; service:search/opensearch/aggregations/ OpenTermsAggregations.java, OpenTopHitsAggregations.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/ LuceneQuerySyntax.java, SearchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json

## SearchUtils.java
- 이 파일을 씀 (36): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RootCauseAnalysisTool.java; service:jdbi3/ LineageRepository.java, TestSuiteRepository.java; service:lineage/ LineageSceneEdges.java, LineageSceneLoader.java; service:resources/databases/ TableResource.java; service:resources/lineage/ LineageResource.java; service:resources/search/ SearchResource.java, VectorSearchResource.java; service:search/ ColumnLineageReconciler.java, ReadPolicyFactory.java, SearchAccessDecision.java, SearchIndexUtils.java, SearchRepository.java, SearchRetryUtil.java, SearchSourceBuilderFactory.java; service:search/elasticsearch/ ESEntityRelationshipGraphBuilder.java, ESLineageGraphBuilder.java, ElasticSearchAggregationManager.java, ElasticSearchClient.java, ElasticSearchEntityManager.java, ElasticSearchSearchManager.java, ElasticSearchSourceBuilderFactory.java, EsUtils.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDepthWalk.java, SearchLineagePermissionFilter.java; service:search/opensearch/ OSEntityRelationshipGraphBuilder.java, OSLineageGraphBuilder.java, OpenSearchAggregationManager.java, OpenSearchClient.java, OpenSearchEntityManager.java, OpenSearchSearchManager.java, OpenSearchSourceBuilderFactory.java, OsUtils.java; service:search/vector/ AbstractVectorIndexService.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ TestCaseRepository.java; service:search/ OntologyTermSearch.java, SearchClient.java, SearchIndexRetryQueue.java, UpdateByQueryReconciler.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/security/ RBACConditionEvaluator.java; service:security/policyenforcement/ PolicyEnforcement.java; service:security/policyevaluator/ SubjectContext.java; service:util/ FullyQualifiedName.java, SSLUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:api/entityRelationship/ entityRelationshipDirection.json; schema:api/lineage/ esLineageData.json, lineageDirection.json; schema:configuration/ elasticSearchConfiguration.json; schema:type/ entityReference.json, include.json

## SigV4RequestSigningInterceptor.java

## TableDocumentReferences.java
- 이 파일을 씀 (1): service:search/ EntityRelationshipPermissionFilter.java
- 이 파일이 씀 (2): service:search/lineage/ UpstreamLineageEntries.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## TaggedAssetLookup.java
- 이 파일을 씀 (1): service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/ SearchConstants.java, SearchGateway.java; service:security/listaccess/ AccessScope.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:search/ searchRequest.json; schema:type/ entityReference.json

## TestCaseResultDomains.java
- 설명: 테이블, 테스트 케이스, 스키마, DB, 서비스의 도메인이나 위치가 바뀌면 testCaseResult 문서의 domains, testCase.domains, entityFQN, entityLink 와 부모 필드를 update-by-query(REPLACE_SCOPE)로 다시 맞춘다. currentScopes 가 TestCaseRepository 로 현재 값을 읽고 TestCaseResultIndex.parentFields 를 재사용한다. 데이터 제품은 다루지 않는다.
- 이 파일을 씀 (3): service:search/ DefaultRecreateHandler.java, SearchRepository.java, TestCaseResultScopeRefreshJob.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ListFilter.java, TestCaseRepository.java, TestCaseResultRepository.java, TimeSeriesDAOs.java, EntityRepository.java; service:resources/feeds/ MessageParser.java; service:search/ SearchIndexRetryQueue.java, SearchRepository.java, TestCaseResultScopeRefreshJob.java, IndexManagementClient.java; service:search/indexes/ TestCaseResultIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (5): schema:entity/data/ table.json; schema:tests/ testCase.json; schema:type/ entityHistory.json, entityReference.json, include.json

## TestCaseResultScopeRefreshJob.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:search/ TestCaseResultDomains.java
- 이 파일이 씀 (8): service:/ Entity.java; service:jobs/ BackgroundJobException.java, BackgroundJobTypes.java, Interruptions.java, JobDAO.java, JobHandler.java; service:search/ TestCaseResultDomains.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:jobs/ backgroundJob.json; schema:type/ entityReference.json

## TimeSeriesIndexRebuild.java
- 이 파일을 씀 (2): service:search/ QueryCostIndexRebuild.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, EntityTimeSeriesDAO.java, EntityTimeSeriesRepository.java, ListFilter.java; service:search/ EntityReindexContext.java, IndexMappingVersionTracker.java, QueryCostIndexRebuild.java, RecreateIndexHandler.java, ReindexContext.java, SearchRepository.java, IndexManagementClient.java, SearchClient.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityTimeSeriesInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (1): schema:type/ include.json

## UpdateByQueryOutcome.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchEntityManager.java; service:search/opensearch/ OpenSearchEntityManager.java
- 이 파일이 씀 (2): service:search/ SearchIndexRetryQueue.java, UpdateByQueryReconciler.java

## UpdateByQueryReconciler.java
- 이 파일을 씀 (5): service:search/ ColumnLineageReconciler.java, SearchUtils.java, UpdateByQueryOutcome.java; service:search/elasticsearch/ ElasticSearchEntityManager.java; service:search/opensearch/ OpenSearchEntityManager.java
- 이 파일이 씀 (1): service:search/ SearchRetryUtil.java

## ValueReads.java
- 이 파일을 씀 (2): service:search/ ReadOperation.java, SearchGateway.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/ SearchAggregation.java, SearchAggregationNode.java, SearchSortFilter.java
