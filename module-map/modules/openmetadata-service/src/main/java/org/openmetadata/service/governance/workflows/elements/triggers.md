# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/triggers

(설명 없음)

## EventBasedEntityTrigger.java
- 이 파일을 씀 (2): service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java
- 이 파일이 씀 (11): service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, SignalBuilder.java, StartEventBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json

## NoOpTrigger.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ TriggerFactory.java
- 이 파일이 씀 (7): service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, StartEventBuilder.java; service:tasks/ TaskWorkflowLifecycleResolver.java
- 쓰는 스키마 (1): schema:governance/workflows/elements/triggers/ noOpTrigger.json

## PeriodicBatchEntityTrigger.java
- 이 파일을 씀 (2): service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java
- 이 파일이 씀 (12): service:apps/scheduler/ AppScheduler.java; service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, FieldExtensionBuilder.java, MultiInstanceLoopCharacteristicsBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/applications/ app.json; schema:governance/workflows/elements/triggers/ periodicBatchEntityTrigger.json
