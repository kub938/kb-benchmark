# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/searchIndex

검색 재색인 앱. SearchIndexApp 과 ReindexingOrchestrator 가 엔티티를 색인하고 ES·OS 벌크 싱크, 서킷 브레이커, 통계, 진행 리스너를 쓴다.

## BulkCircuitBreaker.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, OpenSearchBulkSink.java
- 이 파일이 씀 (1): service:apps/bundles/searchIndex/ ReindexingMetrics.java

## BulkSink.java
- 이 파일을 씀 (12): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java, ElasticSearchBulkSink.java, ElasticSearchIndexSink.java, OpenSearchBulkSink.java, OpenSearchIndexSink.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, DistributedJobStatsAggregator.java, DistributedSearchIndexExecutor.java, PartitionWorker.java; service:search/ SearchIndexRetryWorker.java, SearchRepository.java; service:workflows/searchIndex/ ReindexingUtil.java
- 이 파일이 씀 (2): service:apps/bundles/searchIndex/ IndexingFailureRecorder.java, VectorCompletionResult.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## CompositeProgressListener.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexExecutor.java
- 이 파일이 씀 (4): service:apps/bundles/searchIndex/ ReindexingConfiguration.java, ReindexingJobContext.java, ReindexingProgressListener.java, Stats.java
- 쓰는 스키마 (2): schema:system/ eventPublisherJob.json, indexingError.json

## DistributedIndexingStrategy.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ ReindexingOrchestrator.java
- 이 파일이 씀 (26): service:/ Entity.java; service:apps/bundles/searchIndex/ BulkSink.java, CompositeProgressListener.java, DistributedReindexFinalizer.java, DistributedReindexStatsMapper.java, EntityPriority.java, ExecutionResult.java, ReindexingConfiguration.java, ReindexingJobContext.java, ReindexingProgressListener.java, SearchIndexEntityTypes.java, Stats.java, StatsReconciler.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexExecutor.java, SearchIndexJob.java, EntityCompletionTracker.java; service:apps/bundles/searchIndex/promotion/ RatioPromotionPolicy.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, EntityTimeSeriesRepository.java, ListFilter.java; service:search/ DefaultRecreateHandler.java, RecreateIndexHandler.java, ReindexContext.java, SearchRepository.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (2): schema:system/ eventPublisherJob.json; schema:type/ include.json

## DistributedReindexFinalizer.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java
- 이 파일이 씀 (7): service:/ Entity.java; service:apps/bundles/searchIndex/ EntityReindexContextMapper.java; service:apps/bundles/searchIndex/distributed/ SearchIndexJob.java; service:apps/bundles/searchIndex/promotion/ EntityPromotionContext.java, PromotionPolicy.java; service:search/ RecreateIndexHandler.java, ReindexContext.java

## DistributedReindexStatsMapper.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java
- 이 파일이 씀 (6): service:/ Entity.java; service:apps/bundles/searchIndex/ Stats.java, StatsReconciler.java; service:apps/bundles/searchIndex/distributed/ SearchIndexJob.java; service:jdbi3/ CollectionDAO.java, SearchReindexDAOs.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## ElasticSearchBulkSink.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexExecutor.java; service:search/ SearchRepository.java
- 이 파일이 씀 (25): service:/ Entity.java; service:apps/bundles/searchIndex/ BulkCircuitBreaker.java, BulkSink.java, IndexingFailureRecorder.java, Stats.java; service:apps/bundles/searchIndex/stats/ StageStatsTracker.java, StatsResult.java; service:exception/ EntityNotFoundException.java, SearchIndexException.java; service:search/ ReindexContext.java, SearchIndexUtils.java, SearchRepository.java; service:search/elasticsearch/ ElasticSearchClient.java, EsUtils.java; service:search/indexes/ ColumnSearchIndex.java, DocBuildContext.java, SearchIndex.java; service:search/vector/ ElasticSearchVectorService.java, VectorDocBuilder.java; service:search/vector/utils/ AvailableEntityTypes.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, EntityTimeSeriesInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (3): schema:entity/data/ table.json; schema:system/ eventPublisherJob.json, indexingError.json
- 짝 구현 (1): service:apps/bundles/searchIndex/ OpenSearchBulkSink.java

## ElasticSearchIndexSink.java
- 이 파일이 씀 (12): service:/ Entity.java; service:apps/bundles/searchIndex/ BulkSink.java; service:exception/ SearchIndexException.java; service:search/ SearchClient.java; service:search/elasticsearch/ ElasticSearchClient.java, EsUtils.java; service:search/indexes/ SearchIndex.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, EntityTimeSeriesInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (3): schema:system/ entityError.json, eventPublisherJob.json, indexingError.json
- 짝 구현 (1): service:apps/bundles/searchIndex/ OpenSearchIndexSink.java

## EntityPriority.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java; service:apps/bundles/searchIndex/distributed/ PartitionCalculator.java

## EntityReindexContextMapper.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/ DistributedReindexFinalizer.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexExecutor.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/ EntityReindexContext.java, ReindexContext.java

## ExecutionResult.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java, ReindexingOrchestrator.java
- 이 파일이 씀 (1): service:apps/bundles/searchIndex/ Stats.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## HeapBackpressure.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/distributed/ PartitionWorker.java

## IndexingFailureRecorder.java
- 이 파일을 씀 (6): service:apps/bundles/searchIndex/ BulkSink.java, ElasticSearchBulkSink.java, OpenSearchBulkSink.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, DistributedSearchIndexExecutor.java, PartitionWorker.java
- 이 파일이 씀 (2): service:jdbi3/ CollectionDAO.java, SearchReindexDAOs.java

## InsufficientClusterCapacityException.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ SearchIndexClusterValidator.java

## OpenSearchBulkSink.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexExecutor.java; service:search/ SearchRepository.java
- 이 파일이 씀 (26): service:/ Entity.java; service:apps/bundles/searchIndex/ BulkCircuitBreaker.java, BulkSink.java, IndexingFailureRecorder.java, ReindexingMetrics.java, Stats.java; service:apps/bundles/searchIndex/stats/ StageStatsTracker.java, StatsResult.java; service:exception/ EntityNotFoundException.java, SearchIndexException.java; service:search/ ReindexContext.java, SearchIndexUtils.java, SearchRepository.java; service:search/indexes/ ColumnSearchIndex.java, DocBuildContext.java, SearchIndex.java; service:search/opensearch/ OpenSearchClient.java, OsUtils.java; service:search/vector/ OpenSearchVectorService.java, VectorDocBuilder.java; service:search/vector/utils/ AvailableEntityTypes.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, EntityTimeSeriesInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (3): schema:entity/data/ table.json; schema:system/ eventPublisherJob.json, indexingError.json
- 짝 구현 (1): service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java

## OpenSearchIndexSink.java
- 이 파일이 씀 (12): service:/ Entity.java; service:apps/bundles/searchIndex/ BulkSink.java; service:exception/ SearchIndexException.java; service:search/ SearchClient.java; service:search/indexes/ SearchIndex.java; service:search/opensearch/ OpenSearchClient.java, OsUtils.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, EntityTimeSeriesInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (3): schema:system/ entityError.json, eventPublisherJob.json, indexingError.json
- 짝 구현 (1): service:apps/bundles/searchIndex/ ElasticSearchIndexSink.java

## OrchestratorContext.java
- 이 파일을 씀 (3): service:apps/bundles/searchIndex/ QuartzOrchestratorContext.java, ReindexingOrchestrator.java, SearchIndexApp.java
- 이 파일이 씀 (3): service:apps/bundles/searchIndex/ ReindexingJobContext.java, ReindexingProgressListener.java, Stats.java
- 쓰는 스키마 (2): schema:entity/applications/ appRunRecord.json; schema:system/ eventPublisherJob.json

## OrphanedIndexCleaner.java
- 이 파일을 씀 (5): service:apps/bundles/searchIndex/ ReindexingOrchestrator.java, SearchIndexMetrics.java; service:jdbi3/ SystemRepository.java; service:resources/search/ SearchResource.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (4): service:search/ IndexManagementClient.java, SearchClient.java, SearchRepository.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java

## QuartzJobContext.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ QuartzOrchestratorContext.java
- 이 파일이 씀 (1): service:apps/bundles/searchIndex/ ReindexingJobContext.java
- 쓰는 스키마 (1): schema:entity/applications/ app.json

## QuartzOrchestratorContext.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/ SearchIndexApp.java; service:apps/bundles/searchIndex/listeners/ QuartzProgressListener.java
- 이 파일이 씀 (8): service:apps/bundles/searchIndex/ OrchestratorContext.java, QuartzJobContext.java, ReindexingJobContext.java, ReindexingProgressListener.java, Stats.java; service:apps/bundles/searchIndex/listeners/ QuartzProgressListener.java; service:apps/scheduler/ OmAppJobListener.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/applications/ app.json, appRunRecord.json; schema:system/ eventPublisherJob.json

## ReindexingConfiguration.java
- 이 파일을 씀 (11): service:apps/bundles/searchIndex/ CompositeProgressListener.java, DistributedIndexingStrategy.java, ReindexingOrchestrator.java, ReindexingProgressListener.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexCoordinator.java, DistributedSearchIndexExecutor.java, PartitionCalculator.java, PartitionWorker.java; service:apps/bundles/searchIndex/listeners/ LoggingProgressListener.java, QuartzProgressListener.java, SlackProgressListener.java
- 이 파일이 씀 (4): service:apps/bundles/searchIndex/ SearchIndexEntityTypes.java; service:apps/bundles/searchIndex/promotion/ RatioPromotionPolicy.java; service:search/ SearchClusterMetrics.java, SearchRepository.java
- 쓰는 스키마 (2): schema:configuration/ elasticSearchConfiguration.json; schema:system/ eventPublisherJob.json

## ReindexingJobContext.java
- 이 파일을 씀 (12): service:apps/bundles/searchIndex/ CompositeProgressListener.java, DistributedIndexingStrategy.java, OrchestratorContext.java, QuartzJobContext.java, QuartzOrchestratorContext.java, ReindexingProgressListener.java; service:apps/bundles/searchIndex/distributed/ DistributedJobContext.java, DistributedJobStatsAggregator.java, DistributedSearchIndexExecutor.java; service:apps/bundles/searchIndex/listeners/ LoggingProgressListener.java, QuartzProgressListener.java, SlackProgressListener.java

## ReindexingJobLogger.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/listeners/ LoggingProgressListener.java
- 이 파일이 씀 (1): service:apps/bundles/searchIndex/ Stats.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## ReindexingMetrics.java
- 이 파일을 씀 (7): service:apps/bundles/searchIndex/ BulkCircuitBreaker.java, OpenSearchBulkSink.java, ReindexingOrchestrator.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexExecutor.java; service:apps/bundles/searchIndex/stats/ StageStatsTracker.java; service:monitoring/ MicrometerBundle.java; service:search/ DefaultRecreateHandler.java

## ReindexingOrchestrator.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ SearchIndexApp.java
- 이 파일이 씀 (22): service:/ Entity.java; service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java, ExecutionResult.java, OrchestratorContext.java, OrphanedIndexCleaner.java, ReindexingConfiguration.java, ReindexingMetrics.java, SearchIndexApp.java, SearchIndexAppConfigSanitizer.java, SearchIndexEntityTypes.java, Stats.java, StatsReconciler.java; service:apps/bundles/searchIndex/listeners/ LoggingProgressListener.java, SlackProgressListener.java; service:apps/scheduler/ AppScheduler.java, OmAppJobListener.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, SystemRepository.java; service:search/ SearchRepository.java; service:socket/ WebSocketManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:configuration/ openMetadataBaseUrlConfiguration.json; schema:entity/applications/ appRunRecord.json; schema:settings/ settings.json; schema:system/ eventPublisherJob.json, indexingError.json

## ReindexingProgressListener.java
- 이 파일을 씀 (9): service:apps/bundles/searchIndex/ CompositeProgressListener.java, DistributedIndexingStrategy.java, OrchestratorContext.java, QuartzOrchestratorContext.java; service:apps/bundles/searchIndex/distributed/ DistributedJobStatsAggregator.java, DistributedSearchIndexExecutor.java; service:apps/bundles/searchIndex/listeners/ LoggingProgressListener.java, QuartzProgressListener.java, SlackProgressListener.java
- 이 파일이 씀 (3): service:apps/bundles/searchIndex/ ReindexingConfiguration.java, ReindexingJobContext.java, Stats.java
- 쓰는 스키마 (2): schema:system/ eventPublisherJob.json, indexingError.json

## SearchIndexApp.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ ReindexingOrchestrator.java
- 이 파일이 씀 (13): service:apps/ AbstractNativeApplication.java; service:apps/bundles/searchIndex/ OrchestratorContext.java, QuartzOrchestratorContext.java, ReindexingOrchestrator.java, SearchIndexAppConfigSanitizer.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexCoordinator.java, IndexJobStatus.java; service:exception/ AppException.java; service:jdbi3/ AppRepository.java, CollectionDAO.java, SearchReindexDAOs.java; service:search/ SearchRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/applications/ app.json, appRunRecord.json; schema:system/ eventPublisherJob.json

## SearchIndexAppConfigSanitizer.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/ ReindexingOrchestrator.java, SearchIndexApp.java

## SearchIndexClusterValidator.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ SearchIndexMetrics.java
- 이 파일이 씀 (5): service:apps/bundles/searchIndex/ InsufficientClusterCapacityException.java; service:search/ SearchClient.java, SearchRepository.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/opensearch/ OpenSearchClient.java
- 쓰는 스키마 (1): schema:configuration/ elasticSearchConfiguration.json

## SearchIndexEntityTypes.java
- 이 파일을 씀 (8): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java, ReindexingConfiguration.java, ReindexingOrchestrator.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexCoordinator.java, PartitionCalculator.java, PartitionWorker.java; service:util/ OpenMetadataOperations.java; service:workflows/searchIndex/ ReindexingUtil.java
- 이 파일이 씀 (1): service:/ Entity.java
- 쓰는 스키마 (1): schema:analytics/ reportData.json

## SearchIndexMetrics.java
- 이 파일을 씀 (1): service:events/scheduled/ DatabseAndSearchServiceStatusJob.java
- 이 파일이 씀 (5): service:apps/bundles/searchIndex/ OrphanedIndexCleaner.java, SearchIndexClusterValidator.java; service:search/ IndexManagementClient.java, SearchRepository.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java

## SlackWebApiClient.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/listeners/ SlackProgressListener.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (1): service:apps/bundles/searchIndex/ Stats.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## Stats.java
- 이 파일을 씀 (13): service:apps/bundles/searchIndex/ CompositeProgressListener.java, DistributedIndexingStrategy.java, DistributedReindexStatsMapper.java, ElasticSearchBulkSink.java, ExecutionResult.java, OpenSearchBulkSink.java, OrchestratorContext.java, QuartzOrchestratorContext.java, ReindexingJobLogger.java, ReindexingOrchestrator.java, ReindexingProgressListener.java, SlackWebApiClient.java, StatsReconciler.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## StatsReconciler.java
- 이 파일을 씀 (3): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java, DistributedReindexStatsMapper.java, ReindexingOrchestrator.java
- 이 파일이 씀 (2): service:/ Entity.java; service:apps/bundles/searchIndex/ Stats.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## VectorCompletionResult.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ BulkSink.java
