# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/automatedTask

워크플로 자동 작업 노드 정의. SetEntityAttributeTask, CheckEntityAttributesTask, RollbackEntityTask, SinkTask 등이 Flowable 서비스 태스크와 예외 경계 이벤트를 워크플로에 추가한다.

## ApplyRecognizerFeedbackTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (10): service:governance/workflows/ Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/impl/ ApplyRecognizerFeedbackImpl.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ applyRecognizerFeedbackTask.json

## CheckChangeDescriptionTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (11): service:governance/workflows/ BatchExecutionPlan.java, Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CheckChangeDescriptionTaskImpl.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ checkChangeDescriptionTask.json

## CheckEntityAttributesTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (11): service:governance/workflows/ BatchExecutionPlan.java, Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CheckEntityAttributesImpl.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ checkEntityAttributesTask.json

## CollectMetadataTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (10): service:governance/workflows/ Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CollectMetadataImpl.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ collectMetadataTask.json

## DataCompletenessTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (10): service:governance/workflows/ Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/impl/ DataCompletenessImpl.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ dataCompletenessTask.json

## RejectRecognizerFeedbackTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (10): service:governance/workflows/ Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/impl/ RejectRecognizerFeedbackImpl.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ rejectRecognizerFeedbackTask.json

## RollbackEntityTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (11): service:governance/workflows/ BatchExecutionPlan.java, Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/impl/ RollbackEntityImpl.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ rollbackEntityTask.json

## SetEntityAttributeTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (11): service:governance/workflows/ BatchExecutionPlan.java, Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/impl/ SetEntityAttributeImpl.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ setEntityAttributeTask.json

## SetEntityCertificationTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (11): service:governance/workflows/ BatchExecutionPlan.java, Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/impl/ SetEntityCertificationImpl.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ setEntityCertificationTask.json

## SetGlossaryTermStatusTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (11): service:governance/workflows/ BatchExecutionPlan.java, Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/impl/ SetGlossaryTermStatusImpl.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ setGlossaryTermStatusTask.json

## SinkTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (10): service:governance/workflows/ Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ edge.json; schema:governance/workflows/elements/nodes/automatedTask/ sinkTask.json
