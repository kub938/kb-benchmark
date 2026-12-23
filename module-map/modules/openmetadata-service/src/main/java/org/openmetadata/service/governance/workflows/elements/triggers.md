# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/triggers

워크플로 시작 트리거. EventBasedEntityTrigger 가 엔티티 이벤트로, PeriodicBatchEntityTrigger 가 주기적 배치로 시작하며 WorkflowTriggerFilters 가 필드와 엔티티 필터를 판정한다.

## EventBasedEntityTrigger.java
- 이 파일을 씀 (4): service:governance/approval/ GovernanceApprovalRegistry.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/inheritance/ InheritedChangeDispatcher.java
- 이 파일이 씀 (15): service:governance/approval/ ChangeRequestKeys.java, GovernanceApprovalRegistry.java; service:governance/workflows/ SubWorkflowFailureListener.java, Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, FieldExtensionBuilder.java, ServiceTaskBuilder.java, SignalBuilder.java, StartEventBuilder.java, FlowableElementBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json

## NoOpTrigger.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ TriggerFactory.java
- 이 파일이 씀 (9): service:governance/workflows/ SubWorkflowFailureListener.java, Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, StartEventBuilder.java, FlowableElementBuilder.java; service:tasks/ TaskWorkflowLifecycleResolver.java
- 쓰는 스키마 (1): schema:governance/workflows/elements/triggers/ noOpTrigger.json

## PeriodicBatchEntityTrigger.java
- 이 파일을 씀 (5): service:governance/workflows/ WorkflowHandler.java, WorkflowInstanceTerminator.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java; service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (16): service:apps/scheduler/ AppScheduler.java; service:exception/ BadRequestException.java; service:governance/workflows/ SubWorkflowFailureListener.java, Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, FieldExtensionBuilder.java, MultiInstanceLoopCharacteristicsBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, FlowableElementBuilder.java; service:util/ TimezoneUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/applications/ app.json; schema:governance/workflows/elements/triggers/ periodicBatchEntityTrigger.json

## WorkflowTriggerFilters.java
- 설명: 트리거와 ApprovalGate 가 공유하는 필드·엔티티 필터 의미. fieldTriggers 는 include/exclude 필드를, matchesExclusionFilter 는 엔티티 또는 미리 만든 Map 에 대해 RuleEngine.apply 를 부른다. ApprovalGate 가 호출한다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (5): service:governance/approval/ ApprovalGate.java, GovernanceApprovalRegistry.java; service:governance/workflows/ WorkflowEventConsumer.java, WorkflowRerun.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java
- 이 파일이 씀 (6): service:/ Entity.java; service:governance/workflows/ WorkflowTriggerFieldsRegistry.java; service:governance/workflows/elements/triggers/impl/ TriggerEntityFilter.java; service:rules/ RuleEngine.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
