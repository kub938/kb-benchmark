# openmetadata-service/src/main/java/org/openmetadata/service/search/elasticsearch

Elasticsearch 구현. ElasticSearchClient 와 SearchManager, EntityManager, IndexManager, ColumnAggregator, ESLineageGraphBuilder 가 검색, 색인, 집계, 리니지 그래프를 처리한다.

## ESEntityRelationshipGraphBuilder.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchClient.java
- 이 파일이 씀 (6): service:/ Entity.java; service:search/ SearchClient.java, SearchUtils.java; service:search/elasticsearch/ ElasticSearchClient.java, EsUtils.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (5): schema:api/entityRelationship/ esEntityRelationshipData.json, relationshipRef.json, searchEntityRelationshipRequest.json, searchEntityRelationshipResult.json; schema:type/entityRelationship/ nodeInformation.json
- 짝 구현 (1): service:search/opensearch/ OSEntityRelationshipGraphBuilder.java

## ESLineageGraphBuilder.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchClient.java
- 이 파일이 씀 (18): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:search/ ColumnFilterMatcher.java, ColumnMetadataCache.java, LineagePathPreserver.java, SearchClient.java, SearchUtils.java; service:search/elasticsearch/ ElasticSearchClient.java, EsUtils.java; service:search/lineage/ AbstractLineageGraphBuilder.java, MissingLineageEntityException.java, LineageGraphCache.java, LineageGraphConfiguration.java, LineageProgressTracker.java; service:util/ FullyQualifiedName.java, LineageUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:api/entityRelationship/ searchEntityRelationshipResult.json; schema:api/lineage/ entityCountLineageRequest.json, esLineageData.json, lineageDirection.json, lineagePaginationInfo.json, nodeInformation.json, searchLineageRequest.json, searchLineageResult.json; schema:type/ entityReference.json
- 짝 구현 (1): service:search/opensearch/ OSLineageGraphBuilder.java

## ElasticAggregationBuilder.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java
- 짝 구현 (1): service:search/opensearch/ OpenSearchAggregationBuilder.java

## ElasticHighlightBuilder.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java
- 짝 구현 (1): service:search/opensearch/ OpenSearchHighlightBuilder.java

## ElasticQueryBuilder.java
- 설명: Elasticsearch 클라이언트의 Query 를 만드는 정적 헬퍼. queryStringQuery 오버로드가 받은 문자열을 QueryStringQuery.query 에 가공 없이 넣고 필드 부스트, operator, fuzziness 를 설정한다. ElasticSearchSourceBuilderFactory 가 쓴다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java
- 짝 구현 (1): service:search/opensearch/ OpenSearchQueryBuilder.java

## ElasticRbacQueries.java
- 설명: 쿼리에 호출자의 접근 정책을 AND 하는 헬퍼. withAccessPolicies 가 감사 리포트 가시성 필터를 붙이고, shouldApplyRbacConditions 가 참이면 RBACConditionEvaluator 결과를 filter 로 얹으며 결과가 null 이면 match_none 으로 닫는다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (5): service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchClient.java, ElasticSearchColumnAggregator.java, ElasticSearchDataInsightAggregatorManager.java, ElasticSearchSearchManager.java
- 이 파일이 씀 (11): service:search/ ReadPolicy.java, ReadPolicyFactory.java, SearchPolicyRenderer.java; service:search/elasticsearch/queries/ ElasticQueryBuilder.java, ElasticQueryBuilderFactory.java; service:search/queries/ OMQueryBuilder.java; service:search/security/ FieldVisibility.java, RBACConditionEvaluator.java; service:security/listaccess/ AccessScope.java, PolicyPushdownCache.java; service:security/policyevaluator/ SubjectContext.java
- 짝 구현 (1): service:search/opensearch/ OpenSearchRbacQueries.java

## ElasticSearchAggregationManager.java
- 설명: Elasticsearch 집계 실행기. aggregate 와 genericAggregation 이 subjectContext 가 있으면 applyRbacQuery(ElasticRbacQueries.withAccessPolicies)로 RBAC 를 AND 하고, null 이면 RBAC 를 붙이지 않는다. 같은 구조가 OpenSearchAggregationManager 에 있다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchClient.java, ElasticSearchEngine.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:monitoring/ RequestLatencyContext.java; service:resources/settings/ SettingsCache.java; service:search/ ReadOperation.java, ReadPolicy.java, SearchAggregation.java, SearchIndexUtils.java, SearchSourceBuilderFactory.java, SearchUtils.java; service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchSourceBuilderFactory.java, ElasticSearchRequestBuilder.java; service:search/elasticsearch/aggregations/ ElasticAggregationsBuilder.java; service:search/security/ FieldVisibility.java, RBACConditionEvaluator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:configuration/ searchSettings.json; schema:search/ aggregationRequest.json; schema:settings/ settings.json; schema:tests/ dataQualityReport.json
- 짝 구현 (1): service:search/opensearch/ OpenSearchAggregationManager.java

## ElasticSearchClient.java
- 이 파일을 씀 (13): service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, SearchIndexClusterValidator.java; service:jdbi3/ ColumnRepository.java; service:search/ OntologyTermBulkWrite.java, SearchClusterMetrics.java, SearchRepository.java, SearchUtils.java; service:search/elasticsearch/ ESEntityRelationshipGraphBuilder.java, ESLineageGraphBuilder.java; service:search/fitness/ SearchRestProbe.java; service:search/opensearch/ OSEntityRelationshipGraphBuilder.java, OSLineageGraphBuilder.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (41): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/searchIndex/ BulkConnectionBudget.java; service:jdbi3/ KnowledgePageRepository.java; service:search/ EntityManagementClient.java, SearchClient.java, SearchEngine.java, SearchHealthStatus.java, SearchIndexRetryQueue.java, SearchResultListMapper.java, SearchSortFilter.java, SearchUtils.java; service:search/elasticsearch/ ESEntityRelationshipGraphBuilder.java, ESLineageGraphBuilder.java, ElasticRbacQueries.java, ElasticSearchAggregationManager.java, ElasticSearchDataInsightAggregatorManager.java, ElasticSearchEngine.java, ElasticSearchEntityManager.java, ElasticSearchGenericManager.java, ElasticSearchIndexManager.java, ElasticSearchSearchManager.java, EsUtils.java, MeteredElasticsearchTransport.java, ShardFailureAwareElasticsearchClient.java; service:search/elasticsearch/queries/ ElasticQueryBuilderFactory.java, ElasticQueryDsl.java; service:search/lineage/ AbstractLineageGraphBuilder.java; service:search/nlq/ NLQService.java; service:search/queries/ QueryBuilderFactory.java, SearchQueryDsl.java; service:search/security/ NonNestedOwnerIndexes.java, RBACConditionEvaluator.java; service:security/listaccess/ AccessScope.java; service:security/policyevaluator/ SubjectContext.java; service:util/ FullyQualifiedName.java, SearchUtils.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (14): schema:api/entityRelationship/ searchEntityRelationshipRequest.json, searchEntityRelationshipResult.json, searchSchemaEntityRelationshipResult.json; schema:api/lineage/ entityCountLineageRequest.json, esLineageData.json, lineagePaginationInfo.json, searchLineageRequest.json, searchLineageResult.json; schema:configuration/ elasticSearchConfiguration.json; schema:dataInsight/ dataInsightChartResult.json; schema:entity/data/ pageHierarchy.json, queryCostSearchResult.json; schema:search/ searchRequest.json; schema:type/ entityReference.json
- 짝 구현 (1): service:search/opensearch/ OpenSearchClient.java

## ElasticSearchColumnAggregator.java
- 이 파일을 씀 (1): service:jdbi3/ ColumnRepository.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/ ColumnAggregator.java, ColumnGridIndexConfigs.java, ColumnMetadataGrouper.java; service:search/elasticsearch/ ElasticRbacQueries.java; service:search/elasticsearch/queries/ ElasticQueryBuilderFactory.java; service:search/security/ RBACConditionEvaluator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:api/data/ columnGridResponse.json; schema:entity/data/ table.json; schema:type/ tagLabel.json
- 짝 구현 (1): service:search/opensearch/ OpenSearchColumnAggregator.java

## ElasticSearchDataInsightAggregatorManager.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchClient.java, ElasticSearchEngine.java
- 이 파일이 씀 (27): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:dataInsight/ DataInsightAggregatorInterface.java, DataInsightChartQuery.java; service:jdbi3/ DataInsightChartRepository.java, DataInsightSystemChartRepository.java; service:monitoring/ RequestLatencyContext.java; service:search/ DataInsightAggregatorClient.java, ReadOperation.java, ReadPolicy.java, SearchPolicyRenderer.java; service:search/elasticsearch/ ElasticRbacQueries.java, EsUtils.java; service:search/elasticsearch/dataInsightAggregators/ ElasticSearchAggregatedUnusedAssetsCountAggregator.java, ElasticSearchAggregatedUnusedAssetsSizeAggregator.java, ElasticSearchAggregatedUsedvsUnusedAssetsCountAggregator.java, ElasticSearchAggregatedUsedvsUnusedAssetsSizeAggregator.java, ElasticSearchDailyActiveUsersAggregator.java, ElasticSearchDynamicChartAggregatorFactory.java, ElasticSearchDynamicChartAggregatorInterface.java, ElasticSearchLineChartAggregator.java, ElasticSearchMostActiveUsersAggregator.java, ElasticSearchMostViewedEntitiesAggregator.java, ElasticSearchPageViewsByEntitiesAggregator.java, ElasticSearchUnusedAssetsAggregator.java, QueryCostRecordsAggregator.java; service:search/security/ RBACConditionEvaluator.java
- 쓰는 스키마 (5): schema:dataInsight/ dataInsightChartResult.json; schema:dataInsight/custom/ dataInsightCustomChart.json, dataInsightCustomChartResultList.json, formulaHolder.json; schema:entity/data/ queryCostSearchResult.json
- 짝 구현 (1): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java

## ElasticSearchEngine.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchClient.java
- 이 파일이 씀 (6): service:search/ ReadOperation.java, ReadPolicy.java, SearchEngine.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchDataInsightAggregatorManager.java, ElasticSearchSearchManager.java
- 짝 구현 (1): service:search/opensearch/ OpenSearchEngine.java

## ElasticSearchEntitiesProcessor.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ SearchIndexException.java; service:search/elasticsearch/ EsUtils.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (2): schema:system/ eventPublisherJob.json, indexingError.json
- 짝 구현 (1): service:search/opensearch/ OpenSearchEntitiesProcessor.java

## ElasticSearchEntityManager.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchClient.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ CatalogGenericExceptionMapper.java; service:search/ ColumnLineageReconciler.java, EntityManagementClient.java, SearchClient.java, SearchEngineErrors.java, SearchIndexRetryQueue.java, SearchIndexUtils.java, SearchPropagationLimits.java, SearchRetryUtil.java, SearchUtils.java, UpdateByQueryOutcome.java, UpdateByQueryReconciler.java; service:search/elasticsearch/ EsUtils.java; service:search/security/ ContextMemorySearchVisibility.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (7): schema:api/entityRelationship/ searchEntityRelationshipRequest.json, searchEntityRelationshipResult.json, searchSchemaEntityRelationshipResult.json; schema:api/lineage/ esLineageData.json; schema:type/ entityReference.json, include.json; schema:type/entityRelationship/ nodeInformation.json
- 짝 구현 (1): service:search/opensearch/ OpenSearchEntityManager.java

## ElasticSearchEntityTimeSeriesProcessor.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ SearchIndexException.java; service:search/elasticsearch/ EsUtils.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityTimeSeriesInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (2): schema:system/ eventPublisherJob.json, indexingError.json
- 짝 구현 (1): service:search/opensearch/ OpenSearchEntityTimeSeriesProcessor.java

## ElasticSearchGenericManager.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchClient.java
- 이 파일이 씀 (4): service:monitoring/ ServicesStatusJobHandler.java; service:search/ GenericClient.java, SearchClusterMetrics.java, SearchHealthStatus.java
- 짝 구현 (1): service:search/opensearch/ OpenSearchGenericManager.java

## ElasticSearchIndexManager.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchClient.java
- 이 파일이 씀 (4): service:search/ IndexManagementClient.java; service:search/elasticsearch/ EsUtils.java, LiveEmbeddingField.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 짝 구현 (1): service:search/opensearch/ OpenSearchIndexManager.java

## ElasticSearchIndexSink.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java
- 이 파일이 씀 (7): service:exception/ SearchIndexException.java; service:search/ SearchRepository.java, SearchClient.java; service:workflows/interfaces/ Sink.java, TaggedOperation.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:system/ entityError.json, eventPublisherJob.json, indexingError.json
- 짝 구현 (1): service:search/opensearch/ OpenSearchIndexSink.java

## ElasticSearchRequestBuilder.java
- 이 파일을 씀 (4): service:search/elasticsearch/ ElasticSearchSearchManager.java, ElasticSearchSourceBuilderFactory.java, ElasticSearchAggregationManager.java; service:search/elasticsearch/queries/ ElasticQueryDsl.java
- 이 파일이 씀 (5): service:search/elasticsearch/queries/ ElasticQueryBuilder.java, ElasticQueryBuilderFactory.java; service:search/security/ AuditReportSearchVisibility.java, ContextMemorySearchVisibility.java, FieldVisibility.java
- 짝 구현 (1): service:search/opensearch/ OpenSearchRequestBuilder.java

## ElasticSearchSearchManager.java
- 설명: Elasticsearch 검색 실행기. listWithOffset 이 q 가 있으면 getSearchSourceBuilderV2 로 요청을 만들고 필터와 RBAC 조건을 얹어 client.search 를 부른다. 원시 DSL 인 queryString 인자는 별도 경로다. SearchRepository.listWithOffset 이 호출한다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchClient.java, ElasticSearchEngine.java
- 이 파일이 씀 (43): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, TableRepository.java, EntityRepository.java; service:monitoring/ RequestLatencyContext.java; service:resources/settings/ SettingsCache.java; service:search/ EntityBuilderConstant.java, QueryFilterShape.java, ReadOperation.java, ReadPolicy.java, ReadPolicyFactory.java, SearchClient.java, SearchEngineErrors.java, SearchEntityTypeCounts.java, SearchManagementClient.java, SearchRankingHelper.java, SearchResultListMapper.java, SearchSortFilter.java, SearchSourceBuilderFactory.java, SearchUtils.java; service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchRequestBuilder.java, ElasticSearchSourceBuilderFactory.java, EsUtils.java; service:search/elasticsearch/queries/ ElasticQueryBuilder.java, ElasticQueryBuilderFactory.java; service:search/indexes/ ContextMemoryIndex.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDomainFilter.java, SearchLineagePermissionFilter.java; service:search/nlq/ NLQService.java; service:search/queries/ OMQueryBuilder.java; service:search/security/ AuditReportSearchVisibility.java, ContextMemorySearchVisibility.java, FieldVisibility.java, RBACConditionEvaluator.java; service:security/listaccess/ AccessScope.java, RowPredicate.java; service:security/policyevaluator/ SubjectContext.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java
- 쓰는 스키마 (7): schema:api/lineage/ esLineageData.json; schema:configuration/ searchSettings.json; schema:entity/context/ contextMemoryStatus.json; schema:entity/data/ table.json; schema:settings/ settings.json; schema:type/ entityHierarchy.json, include.json
- 짝 구현 (1): service:search/opensearch/ OpenSearchSearchManager.java

## ElasticSearchSourceBuilderFactory.java
- 설명: 인덱스 이름에 따라 검색 요청을 만드는 Elasticsearch용 팩토리. getSearchSourceBuilderV2 가 데이터 품질 인덱스를 buildTestCaseSearchV2 로 보내고, buildSearchQueryBuilderV2 가 q 를 fuzzy 필드의 query_string 과 non-fuzzy 필드의 multi_match 로 나눠 bool.should 로 묶는다. q 를 이스케이프하지 않고 ElasticQueryBuilder 에 그대로 넘긴다. ElasticSearchSearchManager.listWithOffset 이 호출한다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (3): service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchSearchManager.java; service:search/elasticsearch/queries/ ElasticQueryDsl.java
- 이 파일이 씀 (18): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/ CustomPropertySearchFields.java, EntityBuilderConstant.java, LuceneQuerySyntax.java, SearchRankingHelper.java, SearchSourceBuilderFactory.java, SearchUtils.java; service:search/elasticsearch/ ElasticAggregationBuilder.java, ElasticHighlightBuilder.java, ElasticQueryBuilder.java, ElasticSearchRequestBuilder.java; service:search/indexes/ ContextMemoryIndex.java, SearchIndex.java, TestCaseIndex.java, TestCaseResolutionStatusIndex.java, TestCaseResultIndex.java, UserIndex.java
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json
- 짝 구현 (1): service:search/opensearch/ OpenSearchSourceBuilderFactory.java

## EsUtils.java
- 이 파일을 씀 (15): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsElasticSearchProcessor.java; service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java; service:search/ SearchRepository.java; service:search/elasticsearch/ ESEntityRelationshipGraphBuilder.java, ESLineageGraphBuilder.java, ElasticSearchClient.java, ElasticSearchDataInsightAggregatorManager.java, ElasticSearchEntitiesProcessor.java, ElasticSearchEntityManager.java, ElasticSearchEntityTimeSeriesProcessor.java, ElasticSearchIndexManager.java, ElasticSearchSearchManager.java; service:search/elasticsearch/dataInsightAggregators/ ElasticSearchUnusedAssetsAggregator.java, QueryCostRecordsAggregator.java; service:search/vector/ ElasticSearchVectorService.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:monitoring/ RequestLatencyContext.java; service:search/ SearchClient.java, SearchRepository.java, SearchUtils.java; service:search/elasticsearch/ LiveEmbeddingField.java; service:search/elasticsearch/queries/ ElasticQueryBuilder.java, ElasticQueryBuilderFactory.java; service:search/lineage/ MissingLineageEntityException.java; service:search/security/ ContextMemorySearchVisibility.java; service:util/ LineageUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java
- 쓰는 스키마 (2): schema:api/entityRelationship/ entityRelationshipDirection.json; schema:api/lineage/ lineageDirection.json
- 짝 구현 (1): service:search/opensearch/ OsUtils.java

## LiveEmbeddingField.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchIndexManager.java, EsUtils.java

## MeteredElasticsearchTransport.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchClient.java; service:search/vector/ ElasticSearchVectorService.java
- 이 파일이 씀 (1): service:search/ SearchRequestMetrics.java
- 짝 구현 (1): service:search/opensearch/ MeteredOpenSearchTransport.java

## ShardFailureAwareElasticsearchClient.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchClient.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/ SearchShardFailures.java
- 짝 구현 (1): service:search/opensearch/ ShardFailureAwareOpenSearchClient.java
