# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/searchIndex/distributed

분산 검색 재색인. DistributedSearchIndexCoordinator 가 파티션과 락을 관리하고 Executor, PartitionWorker, JobRecoveryManager 가 처리와 복구를 맡는다.

## DistributedJobContext.java
- 이 파일을 씀 (3): service:apps/bundles/searchIndex/distributed/ DistributedJobStatsAggregator.java, DistributedSearchIndexExecutor.java; service:apps/bundles/searchIndex/listeners/ QuartzProgressListener.java
- 이 파일이 씀 (2): service:apps/bundles/searchIndex/ ReindexingJobContext.java; service:apps/bundles/searchIndex/distributed/ SearchIndexJob.java

## DistributedJobNotifier.java
- 이 파일을 씀 (4): service:apps/bundles/searchIndex/distributed/ DistributedJobNotifierFactory.java, DistributedJobParticipant.java, DistributedSearchIndexExecutor.java, PollingJobNotifier.java

## DistributedJobNotifierFactory.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java
- 이 파일이 씀 (3): service:apps/bundles/searchIndex/distributed/ DistributedJobNotifier.java, PollingJobNotifier.java; service:jdbi3/ CollectionDAO.java

## DistributedJobParticipant.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (27): service:/ Entity.java; service:apps/bundles/searchIndex/ BulkSink.java, IndexingFailureRecorder.java, ReindexingConfiguration.java; service:apps/bundles/searchIndex/distributed/ DistributedJobNotifier.java, DistributedJobNotifierFactory.java, DistributedJobStatsAggregator.java, DistributedSearchIndexCoordinator.java, DistributedSearchIndexExecutor.java, IndexJobStatus.java, JobRecoveryManager.java, LocalReindexRegistry.java, OrphanJobMonitor.java, PartitionStatus.java, PartitionWorker.java, PollingJobNotifier.java, ReindexWriteBlock.java, SearchIndexJob.java, SearchIndexPartition.java, StagedIndexRoutingRefresher.java; service:jdbi3/ AppRepository.java, CollectionDAO.java; service:search/ ReindexContext.java, SearchClusterMetrics.java, SearchRepository.java; service:search/vector/ VectorIndexService.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/applications/ app.json, appRunRecord.json

## DistributedJobStatsAggregator.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, DistributedSearchIndexExecutor.java
- 이 파일이 씀 (13): service:/ Entity.java; service:apps/bundles/searchIndex/ BulkSink.java, ReindexingJobContext.java, ReindexingProgressListener.java; service:apps/bundles/searchIndex/distributed/ DistributedJobContext.java, DistributedSearchIndexCoordinator.java, IndexJobStatus.java, SearchIndexJob.java; service:apps/scheduler/ OmAppJobListener.java; service:jdbi3/ CollectionDAO.java, SearchReindexDAOs.java; service:socket/ WebSocketManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/applications/ app.json, appExtension.json, appRunRecord.json; schema:system/ eventPublisherJob.json

## DistributedSearchIndexCoordinator.java
- 이 파일을 씀 (7): service:apps/bundles/searchIndex/ ReindexingOrchestrator.java, SearchIndexApp.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, DistributedJobStatsAggregator.java, DistributedSearchIndexExecutor.java, JobRecoveryManager.java, PartitionWorker.java
- 이 파일이 씀 (16): service:/ Entity.java; service:apps/bundles/searchIndex/ ReindexingConfiguration.java, SearchIndexEntityTypes.java; service:apps/bundles/searchIndex/distributed/ EntityCompletionTracker.java, IndexJobStatus.java, JobRecoveryManager.java, PartitionCalculator.java, PartitionStatus.java, ReindexControlPlane.java, SearchIndexJob.java, SearchIndexPartition.java, ServerIdentityResolver.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, SearchReindexDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## DistributedSearchIndexExecutor.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java
- 이 파일이 씀 (36): service:/ Entity.java; service:apps/bundles/searchIndex/ BulkSink.java, CompositeProgressListener.java, ElasticSearchBulkSink.java, EntityReindexContextMapper.java, IndexingFailureRecorder.java, OpenSearchBulkSink.java, ReindexStopSignal.java, ReindexingConfiguration.java, ReindexingJobContext.java, ReindexingMetrics.java, ReindexingProgressListener.java; service:apps/bundles/searchIndex/distributed/ DistributedJobContext.java, DistributedJobNotifier.java, DistributedJobStatsAggregator.java, DistributedSearchIndexCoordinator.java, EntityCompletionTracker.java, IndexJobStatus.java, JobRecoveryManager.java, LocalReindexRegistry.java, PartitionCalculator.java, PartitionStatus.java, PartitionWorker.java, ReindexControlPlane.java, ReindexWriteBlock.java, RunProgressWatch.java, SearchIndexJob.java, SearchIndexPartition.java, ServerIdentityResolver.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, SearchReindexDAOs.java; service:search/ DefaultRecreateHandler.java, EntityReindexContext.java, RecreateIndexHandler.java, ReindexContext.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## EntityCompletionTracker.java
- 이 파일을 씀 (3): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexCoordinator.java, DistributedSearchIndexExecutor.java
- 이 파일이 씀 (2): service:apps/bundles/searchIndex/distributed/ PartitionStatus.java, SearchIndexPartition.java

## IndexJobStatus.java
- 이 파일을 씀 (12): service:apps/bundles/rdf/ RdfReindexAdmissionGuard.java; service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java, OrphanedIndexCleaner.java, SearchIndexApp.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, DistributedJobStatsAggregator.java, DistributedSearchIndexCoordinator.java, DistributedSearchIndexExecutor.java, JobRecoveryManager.java, ReindexWriteBlock.java, SearchIndexJob.java, StagedIndexRoutingRefresher.java

## JobRecoveryManager.java
- 이 파일을 씀 (6): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java, ReindexingOrchestrator.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, DistributedSearchIndexCoordinator.java, DistributedSearchIndexExecutor.java, OrphanJobMonitor.java
- 이 파일이 씀 (11): service:apps/ AppRunInterruption.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexCoordinator.java, IndexJobStatus.java, LocalReindexRegistry.java, PartitionCalculator.java, PartitionStatus.java, SearchIndexJob.java, SearchIndexPartition.java, ServerIdentityResolver.java; service:jdbi3/ CollectionDAO.java, SearchReindexDAOs.java

## LocalReindexRegistry.java
- 이 파일을 씀 (5): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, DistributedSearchIndexExecutor.java, JobRecoveryManager.java, PartitionWorker.java

## OrphanJobMonitor.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java
- 이 파일이 씀 (2): service:apps/bundles/searchIndex/distributed/ JobRecoveryManager.java; service:jdbi3/ CollectionDAO.java

## PartitionCalculator.java
- 이 파일을 씀 (3): service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexCoordinator.java, DistributedSearchIndexExecutor.java, JobRecoveryManager.java
- 이 파일이 씀 (10): service:/ Entity.java; service:apps/bundles/searchIndex/ EntityPriority.java, ReindexingConfiguration.java, SearchIndexEntityTypes.java; service:apps/bundles/searchIndex/distributed/ PartitionStatus.java, SearchIndexPartition.java; service:jdbi3/ EntityRepository.java, EntityTimeSeriesRepository.java, ListFilter.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (1): schema:type/ include.json

## PartitionStatus.java
- 이 파일을 씀 (8): service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, DistributedSearchIndexCoordinator.java, DistributedSearchIndexExecutor.java, EntityCompletionTracker.java, JobRecoveryManager.java, PartitionCalculator.java, PartitionWorker.java, SearchIndexPartition.java

## PartitionWorker.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, DistributedSearchIndexExecutor.java
- 이 파일이 씀 (26): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/searchIndex/ BulkSink.java, HeapBackpressure.java, IndexingFailureRecorder.java, ReindexingConfiguration.java, SearchIndexEntityTypes.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexCoordinator.java, LocalReindexRegistry.java, PartitionStatus.java, ReindexWriteBlock.java, SearchIndexPartition.java, ServerIdentityResolver.java; service:apps/bundles/searchIndex/stats/ StageStatsTracker.java; service:cache/ EntityCacheBypass.java; service:exception/ SearchIndexException.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:search/ ReindexContext.java; service:util/ RestUtil.java; service:workflows/searchIndex/ PaginatedEntitiesSource.java, PaginatedEntityTimeSeriesSource.java, ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, EntityTimeSeriesInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (1): schema:system/ entityError.json

## PollingJobNotifier.java
- 이 파일을 씀 (2): service:apps/bundles/searchIndex/distributed/ DistributedJobNotifierFactory.java, DistributedJobParticipant.java
- 이 파일이 씀 (2): service:apps/bundles/searchIndex/distributed/ DistributedJobNotifier.java; service:jdbi3/ CollectionDAO.java

## ReindexControlPlane.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexCoordinator.java, DistributedSearchIndexExecutor.java
- 이 파일이 씀 (4): service:jdbi3/ CollectionDAO.java, HikariCPDataSourceFactory.java, SearchReindexDAOs.java; service:jdbi3/locator/ ConnectionAwareAnnotationSqlLocator.java

## ReindexWriteBlock.java
- 이 파일을 씀 (4): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java; service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, DistributedSearchIndexExecutor.java, PartitionWorker.java
- 이 파일이 씀 (2): service:apps/bundles/searchIndex/distributed/ IndexJobStatus.java, SearchIndexJob.java

## RunProgressWatch.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexExecutor.java

## SearchIndexJob.java
- 이 파일을 씀 (12): service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java, DistributedReindexFinalizer.java, DistributedReindexStatsMapper.java, OrphanedIndexCleaner.java; service:apps/bundles/searchIndex/distributed/ DistributedJobContext.java, DistributedJobParticipant.java, DistributedJobStatsAggregator.java, DistributedSearchIndexCoordinator.java, DistributedSearchIndexExecutor.java, JobRecoveryManager.java, ReindexWriteBlock.java, StagedIndexRoutingRefresher.java
- 이 파일이 씀 (2): service:apps/bundles/searchIndex/distributed/ IndexJobStatus.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## SearchIndexPartition.java
- 이 파일을 씀 (7): service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java, DistributedSearchIndexCoordinator.java, DistributedSearchIndexExecutor.java, EntityCompletionTracker.java, JobRecoveryManager.java, PartitionCalculator.java, PartitionWorker.java
- 이 파일이 씀 (1): service:apps/bundles/searchIndex/distributed/ PartitionStatus.java

## ServerIdentityResolver.java
- 이 파일을 씀 (12): service:/ OpenMetadataApplication.java; service:apps/bundles/insights/ DataInsightsApp.java; service:apps/bundles/rdf/ RdfIndexApp.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexCoordinator.java, DistributedSearchIndexExecutor.java, JobRecoveryManager.java, PartitionWorker.java; service:apps/scheduler/ OmAppJobListener.java; service:rdf/ RdfRepository.java, RdfUpdater.java; service:resources/ai/ AuditPackGenerator.java; service:search/vector/ ChunkSetHealLease.java
- 이 파일이 씀 (1): service:apps/scheduler/ AppScheduler.java

## StagedIndexRoutingRefresher.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/distributed/ DistributedJobParticipant.java
- 이 파일이 씀 (4): service:apps/bundles/searchIndex/distributed/ IndexJobStatus.java, SearchIndexJob.java; service:jdbi3/ CollectionDAO.java; service:search/ SearchRepository.java
