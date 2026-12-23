# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline

(설명 없음)

## CreateAndRunIngestionPipelineTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (11): service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateIngestionPipelineDelegate.java, RunIngestionPipelineDelegate.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ createAndRunIngestionPipelineTask.json

## CreateIngestionPipelineDelegate.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java
- 이 파일이 씀 (8): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateIngestionPipelineImpl.java; service:resources/feeds/ MessageParser.java; service:resources/services/ingestionpipelines/ IngestionPipelineMapper.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ include.json

## CreateIngestionPipelineImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateIngestionPipelineDelegate.java
- 이 파일이 씀 (6): service:/ Entity.java; service:jdbi3/ IngestionPipelineRepository.java; service:resources/services/ingestionpipelines/ IngestionPipelineMapper.java; service:util/ OpenMetadataConnectionBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (20): schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json, pipelineServiceClientResponse.json; schema:metadataIngestion/ apiServiceMetadataPipeline.json, dashboardServiceMetadataPipeline.json, databaseServiceAutoClassificationPipeline.json, databaseServiceMetadataPipeline.json, databaseServiceProfilerPipeline.json, databaseServiceQueryLineagePipeline.json, databaseServiceQueryUsagePipeline.json, messagingServiceAutoClassificationPipeline.json, messagingServiceMetadataPipeline.json, mlmodelServiceMetadataPipeline.json, pipelineServiceMetadataPipeline.json, searchServiceMetadataPipeline.json, storageServiceAutoClassificationPipeline.json, storageServiceMetadataPipeline.json, workflow.json; schema:type/ basic.json, filterPattern.json

## RunIngestionPipelineDelegate.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java
- 이 파일이 씀 (5): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ RunIngestionPipelineImpl.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java

## RunIngestionPipelineImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ RunIngestionPipelineDelegate.java
- 이 파일이 씀 (7): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:exception/ IngestionPipelineDeploymentException.java; service:jdbi3/ IngestionPipelineRepository.java; service:util/ EntityUtil.java, OpenMetadataConnectionBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java
- 쓰는 스키마 (3): schema:entity/services/ingestionPipelines/ ingestionPipeline.json, pipelineServiceClientResponse.json; schema:type/ include.json
