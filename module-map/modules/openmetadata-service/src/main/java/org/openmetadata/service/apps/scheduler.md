# openmetadata-service/src/main/java/org/openmetadata/service/apps/scheduler

앱 스케줄러. AppScheduler 가 Quartz 로 앱을 등록·실행하고 AppTriggerRetry 가 실행 재시도를, OmAppJobListener 가 실행 상태 기록을 맡는다.

## AppAlreadyRunningException.java
- 이 파일을 씀 (2): service:apps/scheduler/ AppScheduler.java, AppTriggerRetry.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## AppScheduler.java
- 이 파일을 씀 (14): service:/ OpenMetadataApplication.java; service:apps/ AbstractNativeApplication.java, ApplicationHandler.java; service:apps/bundles/cache/ CacheWarmupApp.java; service:apps/bundles/insights/ DataInsightsApp.java, DataInsightsReportApp.java; service:apps/bundles/rdf/ RdfIndexApp.java; service:apps/bundles/searchIndex/ ReindexingOrchestrator.java; service:apps/bundles/searchIndex/distributed/ ServerIdentityResolver.java; service:apps/scheduler/ OmAppJobListener.java; service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java; service:resources/apps/ AppResource.java; service:resources/search/ SearchResource.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:apps/ AbstractNativeApplication.java, ApplicationHandler.java, NativeApplication.java; service:apps/scheduler/ AppAlreadyRunningException.java, CustomJobFactory.java, OmAppJobListener.java; service:exception/ UnhandledServerException.java; service:jdbi3/ AppRepository.java, CollectionDAO.java, HikariCPDataSourceFactory.java, QuartzConnectionProvider.java; service:jdbi3/locator/ ConnectionType.java; service:search/ SearchRepository.java; service:socket/ WebSocketManager.java; service:util/ TimezoneUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ AppRuntime.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/applications/ app.json, appRunRecord.json

## AppTriggerRetry.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppImpl.java
- 이 파일이 씀 (1): service:apps/scheduler/ AppAlreadyRunningException.java

## CustomJobFactory.java
- 이 파일을 씀 (1): service:apps/scheduler/ AppScheduler.java
- 이 파일이 씀 (2): service:jdbi3/ CollectionDAO.java; service:search/ SearchRepository.java

## OmAppJobListener.java
- 이 파일을 씀 (13): service:apps/ AbstractNativeApplication.java; service:apps/bundles/cache/ CacheWarmupApp.java; service:apps/bundles/dataContracts/ DataContractValidationApp.java; service:apps/bundles/dataRetention/ DataRetention.java; service:apps/bundles/insights/ DataInsightsApp.java, DataInsightsReportApp.java; service:apps/bundles/rdf/ RdfIndexApp.java, RdfInferenceApp.java; service:apps/bundles/searchIndex/ QuartzOrchestratorContext.java, ReindexingOrchestrator.java; service:apps/bundles/searchIndex/distributed/ DistributedJobStatsAggregator.java; service:apps/bundles/searchIndex/listeners/ QuartzProgressListener.java; service:apps/scheduler/ AppScheduler.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:apps/ ApplicationHandler.java; service:apps/bundles/searchIndex/distributed/ ServerIdentityResolver.java; service:apps/logging/ AppRunLogAppender.java; service:apps/scheduler/ AppScheduler.java; service:jdbi3/ AppRepository.java, EntityRepository.java; service:socket/ WebSocketManager.java; service:util/ PerRequestContextCleaner.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:entity/applications/ app.json, appExtension.json, appRunRecord.json; schema:entity/applications/configuration/ applicationConfig.json; schema:system/ eventPublisherJob.json, indexingError.json; schema:type/ entityReference.json, include.json
