# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/ingestionpipelines

수집 파이프라인 REST API. IngestionPipelineResource 가 파이프라인 생성·목록·실행 상태를 처리하고 AgentTypeResolver 가 agentType 필터를 pipelineType 으로 바꾼다.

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
- 이 파일이 씀 (35): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:jdbi3/ IngestionPipelineRepository.java, ListFilter.java; service:limits/ Limits.java; service:logstorage/ LogStorageFactory.java; service:logstorage/stream/ IngestionLogStreamFactory.java, IngestionLogStreamManager.java; service:monitoring/ IngestionProgressTracker.java, MicrometerBundle.java, StreamableLogsMetrics.java; service:resources/ Collection.java, EntityResource.java; service:resources/services/ingestionpipelines/ AgentTypeResolver.java, IngestionPipelineMapper.java, LogBatch.java; service:secrets/ SecretsManager.java, SecretsManagerFactory.java; service:secrets/masker/ EntityMaskerFactory.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java; service:util/ EntityUtil.java, OpenMetadataConnectionBuilder.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ PipelineServiceClientException.java; openmetadata-spec/src/main/java/org/openmetadata/service/logstorage/ LogStorageInterface.java
- 쓰는 스키마 (12): schema:api/data/ restoreEntity.json; schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:configuration/ logStorageConfiguration.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ agentType.json, ingestionPipeline.json, pipelineServiceClientResponse.json; schema:type/ basic.json, changeEvent.json, entityHistory.json, include.json
- API (1): ui:rest/ ingestionPipelineAPI.ts

## LogBatch.java
- 이 파일을 씀 (1): service:resources/services/ingestionpipelines/ IngestionPipelineResource.java

## ProgressSseManager.java
- 이 파일을 씀 (2): service:jdbi3/ IngestionPipelineRepository.java; service:monitoring/ ServiceProgressStreamer.java
- 이 파일이 씀 (1): service:sse/ SseConnectionRegistry.java
