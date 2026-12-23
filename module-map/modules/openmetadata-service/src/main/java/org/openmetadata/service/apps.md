# openmetadata-service/src/main/java/org/openmetadata/service/apps

네이티브 앱 실행 기반. AbstractNativeApplication 이 설치, 스케줄, 온디맨드 실행을 맡고, ApplicationHandler 와 ApplicationContext 가 앱 등록과 설정 암호화를 처리한다.

## AbstractNativeApplication.java
- 이 파일을 씀 (13): service:apps/ ApplicationContext.java, ApplicationHandler.java; service:apps/bundles/autoPilot/ AutoPilotApp.java; service:apps/bundles/cache/ CacheWarmupApp.java; service:apps/bundles/dataContracts/ DataContractValidationApp.java; service:apps/bundles/dataRetention/ DataRetention.java; service:apps/bundles/insights/ DataInsightsApp.java, DataInsightsReportApp.java; service:apps/bundles/mcp/ McpApplication.java; service:apps/bundles/rdf/ RdfIndexApp.java, RdfInferenceApp.java; service:apps/bundles/searchIndex/ SearchIndexApp.java; service:apps/scheduler/ AppScheduler.java
- 이 파일이 씀 (22): service:/ Entity.java; service:apps/ AppException.java, ApplicationContext.java, ApplicationHandler.java, NativeApplication.java; service:apps/scheduler/ AppScheduler.java, OmAppJobListener.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ AppRepository.java, CollectionDAO.java, IngestionPipelineRepository.java, MetadataServiceRepository.java, CoreRelationshipDAOs.java, EntityRepository.java; service:resources/apps/ AppResource.java; service:search/ SearchRepository.java; service:util/ FullyQualifiedName.java, OpenMetadataConnectionBuilder.java, TimezoneUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ AppRuntime.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (12): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:entity/applications/ app.json, appRunRecord.json, scheduledExecutionContext.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ applicationPipeline.json, workflow.json; schema:type/ basic.json, entityReference.json, entityRelationship.json, include.json

## AppException.java
- 이 파일을 씀 (3): service:apps/ AbstractNativeApplication.java, ApplicationHandler.java; service:resources/apps/ AppResource.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## AppRunInterruption.java
- 이 파일을 씀 (3): service:apps/ ApplicationHandler.java; service:apps/bundles/rdf/ RdfIndexRunRecovery.java; service:apps/bundles/searchIndex/distributed/ JobRecoveryManager.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:system/ indexingError.json

## AppTrigger.java
- 이 파일을 씀 (3): service:apps/ NativeApplication.java; service:apps/bundles/autoPilot/ AutoPilotApp.java; service:resources/apps/ AppResource.java
- 이 파일이 씀 (1): service:security/ AuthRequest.java

## AppUtil.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/applications/ app.json, appExtension.json

## ApplicationContext.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; service:/ OpenMetadataApplication.java; service:apps/ AbstractNativeApplication.java; service:resources/apps/ AppResource.java
- 이 파일이 씀 (7): service:/ Entity.java; service:apps/ AbstractNativeApplication.java, ApplicationHandler.java; service:jdbi3/ AppRepository.java, ListFilter.java, EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (2): schema:entity/applications/ app.json; schema:type/ include.json

## ApplicationHandler.java
- 이 파일을 씀 (11): service:/ OpenMetadataApplication.java; service:apps/ AbstractNativeApplication.java, ApplicationContext.java; service:apps/bundles/rdf/ RdfInitialIndexRun.java; service:apps/scheduler/ AppScheduler.java, OmAppJobListener.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppImpl.java; service:jdbi3/ AppRepository.java; service:resources/apps/ AppMarketPlaceResource.java, AppResource.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:apps/ AbstractNativeApplication.java, AppException.java, AppRunInterruption.java, ConfigurationReader.java; service:apps/bundles/rdf/ RdfIndexRunRecovery.java; service:apps/scheduler/ AppScheduler.java; service:cache/ CacheBundle.java, CacheConfig.java, CacheProvider.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ AppRepository.java, CollectionDAO.java, EntityRepository.java, EventSubscriptionRepository.java, TimeSeriesDAOs.java; service:search/ SearchRepository.java; service:util/ OpenMetadataConnectionBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:configuration/ appsPrivateConfiguration.json; schema:entity/applications/ app.json; schema:events/ eventSubscription.json; schema:type/ include.json

## ConfigurationReader.java
- 이 파일을 씀 (1): service:apps/ ApplicationHandler.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:configuration/ appsPrivateConfiguration.json

## McpServerProvider.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; service:/ OpenMetadataApplication.java
- 이 파일이 씀 (3): service:/ OpenMetadataApplicationConfig.java; service:limits/ Limits.java; service:security/ Authorizer.java

## NativeApplication.java
- 이 파일을 씀 (4): service:apps/ AbstractNativeApplication.java; service:apps/scheduler/ AppScheduler.java; service:resources/apps/ AppMarketPlaceMapper.java, AppResource.java
- 이 파일이 씀 (1): service:apps/ AppTrigger.java
- 쓰는 스키마 (1): schema:entity/applications/ app.json
