# openmetadata-service/src/main/java/org/openmetadata/service/search/lineage

검색 기반 리니지 그래프 생성. Small, Medium, Large, Streaming 전략과 LineageGraphCache, LineageDomainFilter, SearchLineagePermissionFilter 로 크기와 권한에 맞게 만든다.

## AbstractLineageGraphBuilder.java
- 이 파일을 씀 (11): service:resources/lineage/ LineageResource.java; service:search/ SearchRepository.java; service:search/elasticsearch/ ElasticSearchSearchManager.java, ESLineageGraphBuilder.java, ElasticSearchClient.java; service:search/lineage/ FilteredLineagePage.java, LineageDepthWalk.java, SearchLineagePermissionFilter.java; service:search/opensearch/ OpenSearchSearchManager.java, OSLineageGraphBuilder.java, OpenSearchClient.java
- 이 파일이 씀 (31): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:search/ ColumnMetadataCache.java, SearchClient.java, SearchUtils.java; service:search/lineage/ FilteredLineagePage.java, LineageCacheKey.java, LineageDepthWalk.java, LineageDepths.java, LineageDomainFilter.java, LineageEntities.java, LineageFilterClassifier.java, LineageGraphCache.java, LineageGraphConfiguration.java, LineageGraphExecutor.java, LineageGraphStrategy.java, LineageProgressTracker.java, LineageQueryContext.java, LineageStrategySelector.java, LineageVisibility.java, LineageWalkKey.java, LineageWalkQueryMatcher.java, LoggingProgressTracker.java, MissingLineageEntityException.java, NoOpProgressTracker.java, RedisLineageGraphCache.java, SearchLineagePermissionFilter.java; service:util/ FullyQualifiedName.java, LineageUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:api/entityRelationship/ searchEntityRelationshipResult.json; schema:api/lineage/ entityCountLineageRequest.json, esLineageData.json, lineageDirection.json, lineagePaginationInfo.json, nodeInformation.json, searchLineageRequest.json, searchLineageResult.json

## FilteredLineagePage.java
- 이 파일을 씀 (1): service:search/lineage/ AbstractLineageGraphBuilder.java
- 이 파일이 씀 (2): service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDomainFilter.java
- 쓰는 스키마 (3): schema:api/lineage/ esLineageData.json, nodeInformation.json, searchLineageResult.json

## LargeGraphStrategy.java
- 이 파일을 씀 (1): service:search/lineage/ LineageStrategySelector.java
- 이 파일이 씀 (5): service:search/lineage/ LineageGraphConfiguration.java, LineageGraphExecutor.java, LineageGraphStrategy.java, LineageProgressTracker.java, LineageQueryContext.java
- 쓰는 스키마 (1): schema:api/lineage/ searchLineageResult.json

## LineageCacheKey.java
- 이 파일을 씀 (3): service:search/lineage/ AbstractLineageGraphBuilder.java, LineageGraphCache.java, RedisLineageGraphCache.java
- 쓰는 스키마 (1): schema:api/lineage/ searchLineageRequest.json

## LineageDepthWalk.java
- 이 파일을 씀 (1): service:search/lineage/ AbstractLineageGraphBuilder.java
- 이 파일이 씀 (10): service:/ Entity.java; service:search/ SearchClient.java, SearchConstants.java, SearchUtils.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDepths.java, LineageVisibility.java, LineageWalkKey.java, MissingLineageEntityException.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (3): schema:api/lineage/ esLineageData.json, lineageDirection.json; schema:type/ entityReference.json

## LineageDepths.java
- 이 파일을 씀 (2): service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDepthWalk.java
- 이 파일이 씀 (1): service:search/lineage/ LineageVisibility.java

## LineageDomainFilter.java
- 이 파일을 씀 (9): service:jdbi3/ LineageRepository.java; service:lineage/ LineageSceneQuery.java, LineageSceneResolver.java; service:search/ SearchRepository.java; service:search/elasticsearch/ ElasticSearchSearchManager.java; service:search/lineage/ AbstractLineageGraphBuilder.java, FilteredLineagePage.java, SearchLineagePermissionFilter.java; service:search/opensearch/ OpenSearchSearchManager.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/policyevaluator/ DomainAccessFilter.java, SubjectContext.java
- 쓰는 스키마 (4): schema:api/lineage/ esLineageData.json, nodeInformation.json, searchLineageResult.json; schema:type/ entityReference.json

## LineageEntities.java
- 이 파일을 씀 (1): service:search/lineage/ AbstractLineageGraphBuilder.java
- 이 파일이 씀 (2): service:/ Entity.java; service:exception/ EntityNotFoundException.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, include.json

## LineageFilterClassifier.java
- 이 파일을 씀 (3): service:search/ SearchRepository.java; service:search/lineage/ AbstractLineageGraphBuilder.java, SearchLineagePermissionFilter.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/ QueryFilterParser.java

## LineageGraphCache.java
- 이 파일을 씀 (4): service:search/elasticsearch/ ESLineageGraphBuilder.java; service:search/lineage/ AbstractLineageGraphBuilder.java, RedisLineageGraphCache.java; service:search/opensearch/ OSLineageGraphBuilder.java
- 이 파일이 씀 (1): service:search/lineage/ LineageCacheKey.java
- 쓰는 스키마 (1): schema:api/lineage/ searchLineageResult.json

## LineageGraphConfiguration.java
- 이 파일을 씀 (8): service:lineage/ LineageSceneCache.java; service:search/elasticsearch/ ESLineageGraphBuilder.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LargeGraphStrategy.java, LineageQueryContext.java, RedisLineageGraphCache.java, StreamingGraphStrategy.java; service:search/opensearch/ OSLineageGraphBuilder.java
- 이 파일이 씀 (1): service:resources/settings/ SettingsCache.java
- 쓰는 스키마 (2): schema:configuration/ lineageSettings.json; schema:settings/ settings.json

## LineageGraphExecutor.java
- 이 파일을 씀 (6): service:search/lineage/ AbstractLineageGraphBuilder.java, LargeGraphStrategy.java, LineageStrategySelector.java, MediumGraphStrategy.java, SmallGraphStrategy.java, StreamingGraphStrategy.java
- 이 파일이 씀 (1): service:search/lineage/ LineageQueryContext.java
- 쓰는 스키마 (1): schema:api/lineage/ searchLineageResult.json

## LineageGraphStrategy.java
- 이 파일을 씀 (6): service:search/lineage/ AbstractLineageGraphBuilder.java, LargeGraphStrategy.java, LineageStrategySelector.java, MediumGraphStrategy.java, SmallGraphStrategy.java, StreamingGraphStrategy.java
- 이 파일이 씀 (1): service:search/lineage/ LineageQueryContext.java
- 쓰는 스키마 (1): schema:api/lineage/ searchLineageResult.json

## LineageProgressTracker.java
- 이 파일을 씀 (10): service:search/elasticsearch/ ESLineageGraphBuilder.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LargeGraphStrategy.java, LineageQueryContext.java, LoggingProgressTracker.java, MediumGraphStrategy.java, NoOpProgressTracker.java, SmallGraphStrategy.java, StreamingGraphStrategy.java; service:search/opensearch/ OSLineageGraphBuilder.java

## LineageQueryContext.java
- 이 파일을 씀 (8): service:search/lineage/ AbstractLineageGraphBuilder.java, LargeGraphStrategy.java, LineageGraphExecutor.java, LineageGraphStrategy.java, LineageStrategySelector.java, MediumGraphStrategy.java, SmallGraphStrategy.java, StreamingGraphStrategy.java
- 이 파일이 씀 (2): service:search/lineage/ LineageGraphConfiguration.java, LineageProgressTracker.java
- 쓰는 스키마 (1): schema:api/lineage/ searchLineageRequest.json

## LineageStrategySelector.java
- 이 파일을 씀 (1): service:search/lineage/ AbstractLineageGraphBuilder.java
- 이 파일이 씀 (7): service:search/lineage/ LargeGraphStrategy.java, LineageGraphExecutor.java, LineageGraphStrategy.java, LineageQueryContext.java, MediumGraphStrategy.java, SmallGraphStrategy.java, StreamingGraphStrategy.java

## LineageVisibility.java
- 이 파일을 씀 (12): service:jdbi3/ LineageRepository.java; service:resources/lineage/ LineageResource.java; service:search/ SearchClient.java, SearchRepository.java; service:search/elasticsearch/ ESLineageGraphBuilder.java, ElasticSearchClient.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDepthWalk.java, LineageDepths.java, SearchLineagePermissionFilter.java; service:search/opensearch/ OSLineageGraphBuilder.java, OpenSearchClient.java
- 쓰는 스키마 (2): schema:api/lineage/ lineageDirection.json, searchLineageResult.json

## LineageWalkKey.java
- 이 파일을 씀 (2): service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDepthWalk.java
- 쓰는 스키마 (1): schema:api/lineage/ lineageDirection.json

## LineageWalkQueryMatcher.java
- 이 파일을 씀 (2): service:search/ SearchRepository.java; service:search/lineage/ AbstractLineageGraphBuilder.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/lineage/ nodeInformation.json, searchLineageResult.json

## LoggingProgressTracker.java
- 이 파일을 씀 (1): service:search/lineage/ AbstractLineageGraphBuilder.java
- 이 파일이 씀 (1): service:search/lineage/ LineageProgressTracker.java

## MediumGraphStrategy.java
- 이 파일을 씀 (1): service:search/lineage/ LineageStrategySelector.java
- 이 파일이 씀 (4): service:search/lineage/ LineageGraphExecutor.java, LineageGraphStrategy.java, LineageProgressTracker.java, LineageQueryContext.java
- 쓰는 스키마 (1): schema:api/lineage/ searchLineageResult.json

## MissingLineageEntityException.java
- 이 파일을 씀 (6): service:search/elasticsearch/ ESLineageGraphBuilder.java, EsUtils.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDepthWalk.java; service:search/opensearch/ OSLineageGraphBuilder.java, OsUtils.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java

## NoOpProgressTracker.java
- 이 파일을 씀 (1): service:search/lineage/ AbstractLineageGraphBuilder.java
- 이 파일이 씀 (1): service:search/lineage/ LineageProgressTracker.java

## RedisLineageGraphCache.java
- 이 파일을 씀 (5): service:cache/ CacheBundle.java; service:jdbi3/ EntityRepository.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/lineage/ AbstractLineageGraphBuilder.java; service:search/opensearch/ OpenSearchClient.java
- 이 파일이 씀 (12): service:cache/ CacheBundle.java, CacheConfig.java, CacheKeys.java, CacheMetrics.java, CacheProvider.java, CacheValueCodec.java, EntityCacheBypass.java, Invalidatable.java; service:search/lineage/ LineageCacheKey.java, LineageGraphCache.java, LineageGraphConfiguration.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:api/lineage/ searchLineageResult.json

## SearchHitLineageFilter.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SearchMetadataTool.java; service:resources/lineage/ LineageResource.java; service:resources/search/ SearchResource.java
- 이 파일이 씀 (6): service:search/ SearchAccessDecision.java; service:search/lineage/ SearchLineagePermissionFilter.java, UpstreamLineageEntries.java; service:security/ Authorizer.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## SearchLineagePermissionFilter.java
- 이 파일을 씀 (7): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RootCauseAnalysisTool.java; service:jdbi3/ LineageRepository.java; service:resources/lineage/ LineageResource.java; service:search/elasticsearch/ ElasticSearchSearchManager.java; service:search/lineage/ AbstractLineageGraphBuilder.java, SearchHitLineageFilter.java; service:search/opensearch/ OpenSearchSearchManager.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/ SearchUtils.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDomainFilter.java, LineageFilterClassifier.java, LineageVisibility.java, UpstreamLineageEntries.java; service:security/ Authorizer.java, CatalogPrincipal.java, ViewPermissionFilter.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:api/lineage/ entityCountLineageRequest.json, esLineageData.json, lineageDirection.json, nodeInformation.json, searchLineageRequest.json, searchLineageResult.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json

## SmallGraphStrategy.java
- 이 파일을 씀 (1): service:search/lineage/ LineageStrategySelector.java
- 이 파일이 씀 (4): service:search/lineage/ LineageGraphExecutor.java, LineageGraphStrategy.java, LineageProgressTracker.java, LineageQueryContext.java
- 쓰는 스키마 (1): schema:api/lineage/ searchLineageResult.json

## StreamingGraphStrategy.java
- 이 파일을 씀 (1): service:search/lineage/ LineageStrategySelector.java
- 이 파일이 씀 (5): service:search/lineage/ LineageGraphConfiguration.java, LineageGraphExecutor.java, LineageGraphStrategy.java, LineageProgressTracker.java, LineageQueryContext.java
- 쓰는 스키마 (1): schema:api/lineage/ searchLineageResult.json

## UpstreamLineageEntries.java
- 이 파일을 씀 (3): service:search/ TableDocumentReferences.java; service:search/lineage/ SearchHitLineageFilter.java, SearchLineagePermissionFilter.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:type/ entityReference.json
