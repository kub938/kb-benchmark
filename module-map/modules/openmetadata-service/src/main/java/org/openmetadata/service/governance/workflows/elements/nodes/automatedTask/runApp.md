# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/automatedTask/runApp

워크플로에서 앱을 실행하는 노드. RunAppImpl 이 앱 실행 여부를 확인하고 실행한 뒤 완료를 기다리며 RunAppTask 와 RunAppDelegate 가 이를 잇는다.

## RunAppDelegate.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppTask.java
- 이 파일이 씀 (6): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppImpl.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java

## RunAppImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppDelegate.java
- 이 파일이 씀 (19): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:apps/ ApplicationHandler.java; service:exception/ EntityNotFoundException.java, UnhandledServerException.java; service:governance/workflows/ WorkflowEventConsumer.java; service:jdbi3/ AppRepository.java, IngestionPipelineRepository.java, EntityRepository.java; service:resources/feeds/ MessageParser.java; service:util/ EntityUtil.java, OpenMetadataConnectionBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java
- 쓰는 스키마 (7): schema:entity/applications/ app.json, appRunRecord.json; schema:entity/applications/configuration/internal/ dataInsightsAppConfig.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json, pipelineServiceClientResponse.json; schema:type/ entityReference.json, include.json

## RunAppTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (10): service:governance/workflows/ Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppDelegate.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ runAppTask.json
