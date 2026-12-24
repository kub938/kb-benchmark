# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/ingestionpipelines

수집 파이프라인(IngestionPipeline) REST API. IngestionPipelineResource 가 생성, 조회, 배포, 실행을 맡고 IngestionPipelineSecrets, IngestionPipelineTriggers, ProgressSseManager 로 비밀값, 실행 권한, 진행률 SSE 를 처리한다.

## AgentTypeResolver.java
- 이 파일을 씀 (1): service:resources/services/ingestionpipelines/ IngestionPipelineResource.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ agentType.json, ingestionPipeline.json

## IngestionPipelineMapper.java
- 이 파일을 씀 (5): service:governance/workflows/ WorkflowHandler.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateIngestionPipelineDelegate.java, CreateIngestionPipelineImpl.java; service:jdbi3/ DataContractRepository.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java
- 이 파일이 씀 (3): service:/ OpenMetadataApplicationConfig.java; service:mapper/ EntityMapper.java; service:util/ OpenMetadataConnectionBuilder.java
- 쓰는 스키마 (3): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## IngestionPipelineResource.java
- 이 파일을 씀 (2): service:jdbi3/ IngestionPipelineRepository.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (43): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:jdbi3/ IngestionPipelineRepository.java, ListFilter.java; service:limits/ Limits.java; service:logstorage/ LogStorageFactory.java; service:logstorage/stream/ IngestionLogStreamFactory.java, IngestionLogStreamManager.java; service:monitoring/ IngestionProgressTracker.java, MicrometerBundle.java, StreamableLogsMetrics.java; service:resources/ Collection.java, EntityResource.java; service:resources/services/ingestionpipelines/ AgentTypeResolver.java, IngestionPipelineMapper.java, IngestionPipelineSecrets.java, IngestionPipelineTriggers.java, LogBatch.java, ServiceProgressSubscriber.java; service:resources/services/ingestionpipelines/run/ EntityPipelineRunner.java; service:secrets/masker/ ConnectionSecretsGuard.java, EntityMaskerFactory.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java; service:util/ EntityUtil.java, JsonPatchUtils.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java, RunOptions.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ PipelineServiceClientException.java; openmetadata-spec/src/main/java/org/openmetadata/service/logstorage/ LogStorageInterface.java
- 쓰는 스키마 (16): schema:api/data/ restoreEntity.json; schema:api/services/ingestionPipelines/ createIngestionPipeline.json, lookupIngestionPipelineCheckpoints.json, runIngestionPipelineForEntity.json; schema:configuration/ logStorageConfiguration.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ingestionPipelines/ agentType.json, ingestionPipeline.json, ingestionPipelineCheckpoint.json, pipelineServiceClientPlatform.json, pipelineServiceClientResponse.json; schema:type/ basic.json, changeEvent.json, changeSummaryMap.json, entityHistory.json, include.json
- API (1): ui:rest/ ingestionPipelineAPI.ts

## IngestionPipelineSecrets.java
- 이 파일을 씀 (4): service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateIngestionPipelineImpl.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java, ServiceProgressSubscriber.java; service:resources/services/ingestionpipelines/run/ EntityPipelineRunner.java
- 이 파일이 씀 (10): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:secrets/ SecretsManager.java, SecretsManagerFactory.java; service:secrets/masker/ EntityMaskerFactory.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ OpenMetadataConnectionBuilder.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## IngestionPipelineTriggers.java
- 이 파일을 씀 (2): service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/services/ingestionpipelines/run/ EntityPipelineRunner.java
- 이 파일이 씀 (6): service:/ Entity.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## LogBatch.java
- 이 파일을 씀 (1): service:resources/services/ingestionpipelines/ IngestionPipelineResource.java

## ProgressSseManager.java
- 이 파일을 씀 (2): service:jdbi3/ IngestionPipelineRepository.java; service:monitoring/ ServiceProgressStreamer.java
- 이 파일이 씀 (1): service:sse/ SseConnectionRegistry.java

## ServiceProgressSubscriber.java
- 이 파일을 씀 (1): service:resources/services/ingestionpipelines/ IngestionPipelineResource.java
- 이 파일이 씀 (13): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:exception/ EntityNotFoundException.java; service:monitoring/ IngestionProgressTracker.java; service:resources/services/ingestionpipelines/ IngestionPipelineSecrets.java; service:security/ ActivePersonaContext.java, AuthorizationException.java, Authorizer.java, ImpersonationContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json, serviceProgressEvent.json; schema:type/ entityReference.json, include.json
