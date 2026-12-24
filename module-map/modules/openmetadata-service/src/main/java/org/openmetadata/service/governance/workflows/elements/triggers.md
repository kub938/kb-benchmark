# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/triggers

워크플로 시작 트리거. EventBasedEntityTrigger 가 엔티티 이벤트로, PeriodicBatchEntityTrigger 가 주기적 배치로 시작하며 WorkflowTriggerFilters 가 필드와 엔티티 필터를 판정한다.

## EventBasedEntityTrigger.java
- 이 파일을 씀 (4): service:governance/approval/ GovernanceApprovalRegistry.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/inheritance/ InheritedChangeDispatcher.java
- 이 파일이 씀 (16): service:governance/approval/ ChangeRequestKeys.java, GovernanceApprovalRegistry.java; service:governance/workflows/ LifecycleRestart.java, SubWorkflowFailureListener.java, Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, SignalBuilder.java, StartEventBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json

## NoOpTrigger.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ TriggerFactory.java
- 이 파일이 씀 (9): service:governance/workflows/ SubWorkflowFailureListener.java, Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, StartEventBuilder.java, FlowableElementBuilder.java; service:tasks/ TaskWorkflowLifecycleResolver.java
- 쓰는 스키마 (1): schema:governance/workflows/elements/triggers/ noOpTrigger.json

## PeriodicBatchEntityTrigger.java
- 이 파일을 씀 (5): service:governance/workflows/ WorkflowHandler.java, WorkflowInstanceTerminator.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java; service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (17): service:apps/scheduler/ AppScheduler.java; service:exception/ BadRequestException.java; service:governance/workflows/ SubWorkflowFailureListener.java, Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/elements/triggers/ PeriodicBatchFilters.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, FieldExtensionBuilder.java, MultiInstanceLoopCharacteristicsBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, FlowableElementBuilder.java; service:util/ TimezoneUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/applications/ app.json; schema:governance/workflows/elements/triggers/ periodicBatchEntityTrigger.json

## PeriodicBatchFilters.java
- 이 파일을 씀 (2): service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java; service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:governance/workflows/elements/triggers/ WorkflowTriggerFilters.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## WorkflowTriggerFilters.java
- 이 파일을 씀 (7): service:governance/approval/ ApprovalGate.java, GovernanceApprovalRegistry.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, WorkflowEventConsumer.java, WorkflowRerun.java; service:governance/workflows/elements/triggers/ PeriodicBatchFilters.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java
- 이 파일이 씀 (6): service:/ Entity.java; service:governance/workflows/ WorkflowTriggerFieldsRegistry.java; service:governance/workflows/elements/triggers/impl/ TriggerEntityFilter.java; service:rules/ RuleEngine.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
