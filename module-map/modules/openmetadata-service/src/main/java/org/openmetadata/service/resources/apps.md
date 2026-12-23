# openmetadata-service/src/main/java/org/openmetadata/service/resources/apps

애플리케이션 관리 REST API. AppResource 가 앱 설치·실행 이력·스케줄과 런타임 비밀값 제거를 맡고, AppMarketPlaceResource 가 마켓플레이스 앱 정의를 다룬다.

## AppMapper.java
- 이 파일을 씀 (2): service:resources/apps/ AppResource.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:jdbi3/ AppMarketPlaceRepository.java, AppRepository.java, EntityRepository.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/applications/ app.json, createAppRequest.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json; schema:type/ entityReference.json, include.json

## AppMarketPlaceMapper.java
- 이 파일을 씀 (3): service:resources/apps/ AppMarketPlaceResource.java; service:util/ AppMarketPlaceUtil.java, OpenMetadataOperations.java
- 이 파일이 씀 (4): service:apps/ NativeApplication.java; service:mapper/ EntityMapper.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java
- 쓰는 스키마 (4): schema:entity/applications/ app.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json, createAppMarketPlaceDefinitionReq.json; schema:entity/services/ingestionPipelines/ pipelineServiceClientResponse.json

## AppMarketPlaceResource.java
- 이 파일을 씀 (1): service:jdbi3/ AppMarketPlaceRepository.java
- 이 파일이 씀 (14): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:apps/ ApplicationHandler.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:jdbi3/ AppMarketPlaceRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/apps/ AppMarketPlaceMapper.java; service:security/ Authorizer.java; service:util/ AppMarketPlaceUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java
- 쓰는 스키마 (6): schema:api/data/ restoreEntity.json; schema:entity/applications/ app.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json, createAppMarketPlaceDefinitionReq.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ applicationMarketPlaceAPI.ts

## AppResource.java
- 이 파일을 씀 (2): service:apps/ AbstractNativeApplication.java; service:jdbi3/ AppRepository.java
- 이 파일이 씀 (49): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:apps/ AppException.java, AppTrigger.java, ApplicationContext.java, ApplicationHandler.java, NativeApplication.java; service:apps/bundles/rdf/ RdfInitialIndexRun.java; service:apps/scheduler/ AppScheduler.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ AppRepository.java, CollectionDAO.java, EntityRepository.java, IngestionPipelineRepository.java, ListFilter.java, SearchReindexDAOs.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/apps/ AppMapper.java; service:search/ SearchIndexRetryQueue.java, SearchRepository.java; service:secrets/ SecretsManager.java, SecretsManagerFactory.java; service:secrets/masker/ EntityMaskerFactory.java; service:security/ AuthorizationException.java, AuthorizationLogic.java, Authorizer.java, ImpersonationContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java, ResourceContextInterface.java; service:util/ AsyncService.java, DeleteEntityResponse.java, EntityUtil.java, JsonPatchUtils.java, OpenMetadataConnectionBuilder.java, PipelineStatusUtils.java, RestUtil.java, TimezoneUtil.java, WebsocketNotificationHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java
- 쓰는 스키마 (12): schema:api/data/ restoreEntity.json; schema:entity/applications/ app.json, appExtension.json, appRunRecord.json, createAppRequest.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json, pipelineServiceClientResponse.json; schema:type/ entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ applicationAPI.ts
