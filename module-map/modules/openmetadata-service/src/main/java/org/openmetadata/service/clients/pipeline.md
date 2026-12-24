# openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline

수집 파이프라인 서비스 클라이언트 공통부. PipelineServiceClientFactory 가 클라이언트를 만들고 MeteredPipelineServiceClient 가 호출에 메트릭을 붙인다.

## MeteredPipelineServiceClient.java
- 이 파일을 씀 (2): service:clients/pipeline/ PipelineServiceClientFactory.java; service:jdbi3/ IngestionPipelineRepository.java
- 이 파일이 씀 (5): openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java, RunOptions.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ PipelineServiceClientException.java, WebServiceException.java
- 쓰는 스키마 (5): schema:entity/applications/ app.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json; schema:entity/automations/ workflow.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json, pipelineServiceClientResponse.json

## PipelineServiceAPIClientConfig.java
- 이 파일을 씀 (1): service:resources/system/ ConfigResource.java

## PipelineServiceClientFactory.java
- 이 파일을 씀 (10): service:events/consumer/schedule/ EventSubscriptionScheduler.java; service:governance/workflows/ WorkflowHandler.java; service:jdbi3/ SystemRepository.java; service:migration/api/ MigrationProcessImpl.java; service:resources/apps/ AppMarketPlaceResource.java, AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/data/ DataContractResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:clients/pipeline/ MeteredPipelineServiceClient.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ PipelineServiceClientException.java; openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline/ PipelineServiceClient.java
- 쓰는 스키마 (1): schema:configuration/ pipelineServiceClientConfiguration.json
