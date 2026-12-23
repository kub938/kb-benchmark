# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/triggers

워크플로 트리거 구현. EventBasedEntityTrigger 는 엔티티 이벤트로, PeriodicBatchEntityTrigger 는 타이머로 시작하고 NoOpTrigger 는 아무것도 하지 않는다.

## EventBasedEntityTrigger.java
- 이 파일을 씀 (2): service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java
- 이 파일이 씀 (12): service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, SignalBuilder.java, StartEventBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json

## NoOpTrigger.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ TriggerFactory.java
- 이 파일이 씀 (8): service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, StartEventBuilder.java, FlowableElementBuilder.java; service:tasks/ TaskWorkflowLifecycleResolver.java
- 쓰는 스키마 (1): schema:governance/workflows/elements/triggers/ noOpTrigger.json

## PeriodicBatchEntityTrigger.java
- 이 파일을 씀 (2): service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java
- 이 파일이 씀 (13): service:apps/scheduler/ AppScheduler.java; service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, FieldExtensionBuilder.java, MultiInstanceLoopCharacteristicsBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/applications/ app.json; schema:governance/workflows/elements/triggers/ periodicBatchEntityTrigger.json
