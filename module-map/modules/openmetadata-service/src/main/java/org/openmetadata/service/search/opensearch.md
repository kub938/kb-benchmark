# openmetadata-service/src/main/java/org/openmetadata/service/search/opensearch

OpenSearch 구현. OpenSearchClient 와 SearchManager, EntityManager, IndexManager, ColumnAggregator, OSLineageGraphBuilder 가 검색, 색인, 집계, 리니지 그래프를 처리한다.

## MeteredOpenSearchTransport.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchClient.java
- 이 파일이 씀 (1): service:search/ SearchRequestMetrics.java
- 짝 구현 (1): service:search/elasticsearch/ MeteredElasticsearchTransport.java

## OSEntityRelationshipGraphBuilder.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchClient.java
- 이 파일이 씀 (7): service:/ Entity.java; service:search/ SearchClient.java, SearchUtils.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/opensearch/ OpenSearchClient.java, OsUtils.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (5): schema:api/entityRelationship/ esEntityRelationshipData.json, relationshipRef.json, searchEntityRelationshipRequest.json, searchEntityRelationshipResult.json; schema:type/entityRelationship/ nodeInformation.json
- 짝 구현 (1): service:search/elasticsearch/ ESEntityRelationshipGraphBuilder.java

## OSLineageGraphBuilder.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchClient.java
- 이 파일이 씀 (19): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:search/ ColumnFilterMatcher.java, ColumnMetadataCache.java, LineagePathPreserver.java, SearchClient.java, SearchUtils.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/lineage/ AbstractLineageGraphBuilder.java, MissingLineageEntityException.java, LineageGraphCache.java, LineageGraphConfiguration.java, LineageProgressTracker.java; service:search/opensearch/ OpenSearchClient.java, OsUtils.java; service:util/ FullyQualifiedName.java, LineageUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:api/entityRelationship/ searchEntityRelationshipResult.json; schema:api/lineage/ entityCountLineageRequest.json, esLineageData.json, lineageDirection.json, lineagePaginationInfo.json, nodeInformation.json, searchLineageRequest.json, searchLineageResult.json; schema:type/ entityReference.json
- 짝 구현 (1): service:search/elasticsearch/ ESLineageGraphBuilder.java

## OpenSearchAggregationBuilder.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchSourceBuilderFactory.java
- 짝 구현 (1): service:search/elasticsearch/ ElasticAggregationBuilder.java

## OpenSearchAggregationManager.java
- 설명: OpenSearch 집계 실행기. ElasticSearchAggregationManager 와 같은 구조로 genericAggregation, aggregate 에서 subjectContext 가 있을 때만 applyRbacQuery 로 RBAC 를 붙인다. SearchRepository 가 OpenSearchClient 를 거쳐 호출한다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (2): service:search/opensearch/ OpenSearchClient.java, OpenSearchEngine.java
- 이 파일이 씀 (18): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:monitoring/ RequestLatencyContext.java; service:resources/settings/ SettingsCache.java; service:search/ ReadOperation.java, ReadPolicy.java, SearchAggregation.java, SearchIndexUtils.java, SearchSourceBuilderFactory.java, SearchUtils.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchRbacQueries.java, OpenSearchSourceBuilderFactory.java, OpenSearchRequestBuilder.java; service:search/opensearch/aggregations/ OpenAggregationsBuilder.java; service:search/security/ FieldVisibility.java, RBACConditionEvaluator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:configuration/ searchSettings.json; schema:search/ aggregationRequest.json; schema:settings/ settings.json; schema:tests/ dataQualityReport.json
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchAggregationManager.java

## OpenSearchClient.java
- 이 파일을 씀 (20): service:apps/bundles/searchIndex/ OpenSearchBulkSink.java, OpenSearchIndexSink.java, SearchIndexClusterValidator.java; service:jdbi3/ ColumnRepository.java; service:search/ OntologyChunkIndex.java, SearchClusterMetrics.java, SearchRepository.java; service:search/fitness/ SearchRestProbe.java; service:search/opensearch/ OSEntityRelationshipGraphBuilder.java, OSLineageGraphBuilder.java, OpenSearchAggregationManager.java, OpenSearchColumnAggregator.java, OpenSearchDataInsightAggregatorManager.java, OpenSearchEntityManager.java, OpenSearchGenericManager.java, OpenSearchIndexManager.java, OpenSearchSearchManager.java, OsUtils.java, ShardFailureAwareOpenSearchClient.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (42): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/searchIndex/ BulkConnectionBudget.java; service:jdbi3/ KnowledgePageRepository.java; service:search/ EntityManagementClient.java, SearchClient.java, SearchEngine.java, SearchHealthStatus.java, SearchIndexRetryQueue.java, SearchResultListMapper.java, SearchSortFilter.java, SearchUtils.java; service:search/lineage/ AbstractLineageGraphBuilder.java; service:search/nlq/ NLQService.java; service:search/opensearch/ MeteredOpenSearchTransport.java, OSEntityRelationshipGraphBuilder.java, OSLineageGraphBuilder.java, OpenSearchAggregationManager.java, OpenSearchDataInsightAggregatorManager.java, OpenSearchEngine.java, OpenSearchEntityManager.java, OpenSearchGenericManager.java, OpenSearchIndexManager.java, OpenSearchRbacQueries.java, OpenSearchSearchManager.java, OsUtils.java, SafeResponseConsumer.java, ShardFailureAwareOpenSearchClient.java; service:search/opensearch/queries/ OpenSearchQueryBuilderFactory.java, OpenSearchQueryDsl.java; service:search/queries/ QueryBuilderFactory.java, SearchQueryDsl.java; service:search/security/ NonNestedOwnerIndexes.java, RBACConditionEvaluator.java; service:security/listaccess/ AccessScope.java; service:security/policyevaluator/ SubjectContext.java; service:util/ AwsCredentialsUtil.java, FullyQualifiedName.java, SearchUtils.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (14): schema:api/entityRelationship/ searchEntityRelationshipRequest.json, searchEntityRelationshipResult.json, searchSchemaEntityRelationshipResult.json; schema:api/lineage/ entityCountLineageRequest.json, esLineageData.json, lineagePaginationInfo.json, searchLineageRequest.json, searchLineageResult.json; schema:configuration/ elasticSearchConfiguration.json; schema:dataInsight/ dataInsightChartResult.json; schema:entity/data/ pageHierarchy.json, queryCostSearchResult.json; schema:search/ searchRequest.json; schema:type/ entityReference.json
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchClient.java

## OpenSearchColumnAggregator.java
- 이 파일을 씀 (1): service:jdbi3/ ColumnRepository.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/ ColumnAggregator.java, ColumnGridIndexConfigs.java, ColumnMetadataGrouper.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchRbacQueries.java; service:search/opensearch/queries/ OpenSearchQueryBuilderFactory.java; service:search/security/ RBACConditionEvaluator.java
- 쓰는 스키마 (3): schema:api/data/ columnGridResponse.json; schema:entity/data/ table.json; schema:type/ tagLabel.json
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchColumnAggregator.java

## OpenSearchDataInsightAggregatorManager.java
- 이 파일을 씀 (2): service:search/opensearch/ OpenSearchClient.java, OpenSearchEngine.java
- 이 파일이 씀 (28): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:dataInsight/ DataInsightAggregatorInterface.java, DataInsightChartQuery.java; service:jdbi3/ DataInsightChartRepository.java, DataInsightSystemChartRepository.java; service:monitoring/ RequestLatencyContext.java; service:search/ DataInsightAggregatorClient.java, ReadOperation.java, ReadPolicy.java, SearchPolicyRenderer.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchRbacQueries.java, OsUtils.java; service:search/opensearch/dataInsightAggregator/ OpenSearchAggregatedUnusedAssetsCountAggregator.java, OpenSearchAggregatedUnusedAssetsSizeAggregator.java, OpenSearchAggregatedUsedvsUnusedAssetsCountAggregator.java, OpenSearchAggregatedUsedvsUnusedAssetsSizeAggregator.java, OpenSearchDailyActiveUsersAggregator.java, OpenSearchDynamicChartAggregatorFactory.java, OpenSearchDynamicChartAggregatorInterface.java, OpenSearchLineChartAggregator.java, OpenSearchMostActiveUsersAggregator.java, OpenSearchMostViewedEntitiesAggregator.java, OpenSearchPageViewsByEntitiesAggregator.java, OpenSearchUnusedAssetsAggregator.java, QueryCostRecordsAggregator.java; service:search/security/ RBACConditionEvaluator.java
- 쓰는 스키마 (5): schema:dataInsight/ dataInsightChartResult.json; schema:dataInsight/custom/ dataInsightCustomChart.json, dataInsightCustomChartResultList.json, formulaHolder.json; schema:entity/data/ queryCostSearchResult.json
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java

## OpenSearchEngine.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchClient.java
- 이 파일이 씀 (6): service:search/ ReadOperation.java, ReadPolicy.java, SearchEngine.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchDataInsightAggregatorManager.java, OpenSearchSearchManager.java
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchEngine.java

## OpenSearchEntitiesProcessor.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ SearchIndexException.java; service:search/opensearch/ OsUtils.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (2): schema:system/ eventPublisherJob.json, indexingError.json
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchEntitiesProcessor.java

## OpenSearchEntityManager.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchClient.java
- 이 파일이 씀 (22): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ CatalogGenericExceptionMapper.java; service:search/ ColumnLineageReconciler.java, EntityManagementClient.java, SearchClient.java, SearchEngineErrors.java, SearchIndexRetryQueue.java, SearchIndexUtils.java, SearchPropagationLimits.java, SearchRetryUtil.java, SearchUtils.java, UpdateByQueryOutcome.java, UpdateByQueryReconciler.java; service:search/opensearch/ OpenSearchClient.java, OsUtils.java; service:search/security/ ContextMemorySearchVisibility.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (8): schema:api/entityRelationship/ searchEntityRelationshipRequest.json, searchEntityRelationshipResult.json, searchSchemaEntityRelationshipResult.json; schema:api/lineage/ esLineageData.json; schema:type/ entityReference.json, include.json, paging.json; schema:type/entityRelationship/ nodeInformation.json
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchEntityManager.java

## OpenSearchEntityTimeSeriesProcessor.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ SearchIndexException.java; service:search/opensearch/ OsUtils.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityTimeSeriesInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (2): schema:system/ eventPublisherJob.json, indexingError.json
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchEntityTimeSeriesProcessor.java

## OpenSearchGenericManager.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchClient.java
- 이 파일이 씀 (6): service:monitoring/ ServicesStatusJobHandler.java; service:search/ GenericClient.java, SearchClusterMetrics.java, SearchHealthStatus.java; service:search/opensearch/ OpenSearchClient.java, OsUtils.java
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchGenericManager.java

## OpenSearchHighlightBuilder.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchSourceBuilderFactory.java
- 짝 구현 (1): service:search/elasticsearch/ ElasticHighlightBuilder.java

## OpenSearchIndexManager.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchClient.java
- 이 파일이 씀 (5): service:search/ IndexManagementClient.java; service:search/opensearch/ OpenSearchClient.java, OsUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchIndexManager.java

## OpenSearchIndexSink.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java
- 이 파일이 씀 (7): service:exception/ SearchIndexException.java; service:search/ SearchRepository.java, SearchClient.java; service:workflows/interfaces/ Sink.java, TaggedOperation.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:system/ entityError.json, eventPublisherJob.json, indexingError.json
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchIndexSink.java

## OpenSearchQueryBuilder.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchSourceBuilderFactory.java
- 짝 구현 (1): service:search/elasticsearch/ ElasticQueryBuilder.java

## OpenSearchRbacQueries.java
- 이 파일을 씀 (5): service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchClient.java, OpenSearchColumnAggregator.java, OpenSearchDataInsightAggregatorManager.java, OpenSearchSearchManager.java
- 이 파일이 씀 (11): service:search/ ReadPolicy.java, ReadPolicyFactory.java, SearchPolicyRenderer.java; service:search/opensearch/queries/ OpenSearchQueryBuilder.java, OpenSearchQueryBuilderFactory.java; service:search/queries/ OMQueryBuilder.java; service:search/security/ FieldVisibility.java, RBACConditionEvaluator.java; service:security/listaccess/ AccessScope.java, PolicyPushdownCache.java; service:security/policyevaluator/ SubjectContext.java
- 짝 구현 (1): service:search/elasticsearch/ ElasticRbacQueries.java

## OpenSearchRequestBuilder.java
- 이 파일을 씀 (4): service:search/opensearch/ OpenSearchSearchManager.java, OpenSearchSourceBuilderFactory.java, OpenSearchAggregationManager.java; service:search/opensearch/queries/ OpenSearchQueryDsl.java
- 이 파일이 씀 (5): service:search/opensearch/queries/ OpenSearchQueryBuilder.java, OpenSearchQueryBuilderFactory.java; service:search/security/ AuditReportSearchVisibility.java, ContextMemorySearchVisibility.java, FieldVisibility.java
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchRequestBuilder.java

## OpenSearchSearchManager.java
- 설명: OpenSearch 검색 실행기. listWithOffset 이 q 로 요청을 만들고 필터와 RBAC 를 합쳐 검색한다. OpenSearchException 은 buildSearchException 으로 바꾸며 404 만 SearchIndexNotFoundException 이 된다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (2): service:search/opensearch/ OpenSearchClient.java, OpenSearchEngine.java
- 이 파일이 씀 (45): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, TableRepository.java, EntityRepository.java; service:monitoring/ RequestLatencyContext.java; service:resources/settings/ SettingsCache.java; service:search/ EntityBuilderConstant.java, QueryFilterShape.java, ReadOperation.java, ReadPolicy.java, ReadPolicyFactory.java, SearchClient.java, SearchEngineErrors.java, SearchEntityTypeCounts.java, SearchManagementClient.java, SearchRankingHelper.java, SearchResultListMapper.java, SearchSortFilter.java, SearchSourceBuilderFactory.java, SearchUtils.java; service:search/indexes/ ContextMemoryIndex.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDomainFilter.java, SearchLineagePermissionFilter.java; service:search/nlq/ NLQService.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchRbacQueries.java, OpenSearchRequestBuilder.java, OpenSearchSourceBuilderFactory.java, OsUtils.java; service:search/opensearch/queries/ OpenSearchQueryBuilder.java, OpenSearchQueryBuilderFactory.java; service:search/queries/ OMQueryBuilder.java; service:search/security/ AuditReportSearchVisibility.java, ContextMemorySearchVisibility.java, FieldVisibility.java, RBACConditionEvaluator.java; service:security/listaccess/ AccessScope.java, PolicyPushdownCache.java, RowPredicate.java; service:security/policyevaluator/ SubjectContext.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java
- 쓰는 스키마 (7): schema:api/lineage/ esLineageData.json; schema:configuration/ searchSettings.json; schema:entity/context/ contextMemoryStatus.json; schema:entity/data/ table.json; schema:settings/ settings.json; schema:type/ entityHierarchy.json, include.json
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchSearchManager.java

## OpenSearchSourceBuilderFactory.java
- 설명: OpenSearch용 검색 요청 팩토리로 ElasticSearchSourceBuilderFactory 와 같은 구조다. buildSearchQueryBuilderV2 가 q 를 query_string 과 multi_match 로 나눠 만들고, 데이터 품질 인덱스는 buildTestCaseSearchV2 로 간다. q 를 이스케이프하지 않는다. OpenSearchSearchManager.listWithOffset 이 호출한다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (3): service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchSearchManager.java; service:search/opensearch/queries/ OpenSearchQueryDsl.java
- 이 파일이 씀 (19): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/ CustomPropertySearchFields.java, EntityBuilderConstant.java, HighlightFieldClassifier.java, LuceneQuerySyntax.java, SearchRankingHelper.java, SearchSourceBuilderFactory.java, SearchUtils.java; service:search/indexes/ ContextMemoryIndex.java, SearchIndex.java, TestCaseIndex.java, TestCaseResolutionStatusIndex.java, TestCaseResultIndex.java, UserIndex.java; service:search/opensearch/ OpenSearchAggregationBuilder.java, OpenSearchHighlightBuilder.java, OpenSearchQueryBuilder.java, OpenSearchRequestBuilder.java
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json
- 짝 구현 (1): service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java

## OsUtils.java
- 이 파일을 씀 (17): service:apps/bundles/insights/search/opensearch/ OpenSearchDataInsightsClient.java; service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsOpenSearchProcessor.java; service:apps/bundles/searchIndex/ OpenSearchBulkSink.java, OpenSearchIndexSink.java; service:search/opensearch/ OSEntityRelationshipGraphBuilder.java, OSLineageGraphBuilder.java, OpenSearchClient.java, OpenSearchDataInsightAggregatorManager.java, OpenSearchEntitiesProcessor.java, OpenSearchEntityManager.java, OpenSearchEntityTimeSeriesProcessor.java, OpenSearchGenericManager.java, OpenSearchIndexManager.java, OpenSearchSearchManager.java; service:search/opensearch/dataInsightAggregator/ OpenSearchUnusedAssetsAggregator.java, QueryCostRecordsAggregator.java; service:search/vector/ OpenSearchVectorService.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:monitoring/ RequestLatencyContext.java; service:search/ SearchClient.java, SearchRepository.java, SearchUtils.java; service:search/lineage/ MissingLineageEntityException.java; service:search/opensearch/ OpenSearchClient.java; service:search/opensearch/queries/ OpenSearchQueryBuilder.java, OpenSearchQueryBuilderFactory.java; service:search/security/ ContextMemorySearchVisibility.java; service:util/ LineageUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java
- 쓰는 스키마 (2): schema:api/entityRelationship/ entityRelationshipDirection.json; schema:api/lineage/ lineageDirection.json
- 짝 구현 (1): service:search/elasticsearch/ EsUtils.java

## SafeResponseConsumer.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchClient.java

## ShardFailureAwareOpenSearchClient.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchClient.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/ SearchShardFailures.java; service:search/opensearch/ OpenSearchClient.java
- 짝 구현 (1): service:search/elasticsearch/ ShardFailureAwareElasticsearchClient.java
