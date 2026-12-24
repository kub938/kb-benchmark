# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements

워크플로 정의를 Flowable 요소로 만드는 계층. NodeFactory 와 NodeFactoryRegistry 가 노드를 생성하고 TriggerFactory 가 트리거를 만들며 Edge 가 연결 조건을 추가한다.

## Edge.java
- 이 파일을 씀 (1): service:governance/workflows/flowable/ MainWorkflow.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:governance/workflows/ Workflow.java, WorkflowExpressionValidator.java, WorkflowVariableHandler.java

## NodeFactory.java
- 이 파일을 씀 (1): service:governance/workflows/flowable/ MainWorkflow.java
- 이 파일이 씀 (23): service:governance/workflows/ BatchExecutionPlan.java; service:governance/workflows/elements/ NodeFactoryRegistry.java, NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java, CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, CollectMetadataTask.java, DataCompletenessTask.java, RejectRecognizerFeedbackTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java, SinkTask.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppTask.java; service:governance/workflows/elements/nodes/endEvent/ EndEvent.java; service:governance/workflows/elements/nodes/gateway/ ParallelGateway.java; service:governance/workflows/elements/nodes/startEvent/ StartEvent.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java; service:tasks/ TaskWorkflowLifecycleResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java
- 쓰는 스키마 (22): schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ edge.json, nodeSubType.json; schema:governance/workflows/elements/nodes/automatedTask/ applyRecognizerFeedbackTask.json, checkChangeDescriptionTask.json, checkEntityAttributesTask.json, collectMetadataTask.json, createAndRunIngestionPipelineTask.json, dataCompletenessTask.json, rejectRecognizerFeedbackTask.json, rollbackEntityTask.json, runAppTask.json, setEntityAttributeTask.json, setEntityCertificationTask.json, setGlossaryTermStatusTask.json, sinkTask.json; schema:governance/workflows/elements/nodes/endEvent/ endEvent.json; schema:governance/workflows/elements/nodes/gateway/ parallelGateway.json; schema:governance/workflows/elements/nodes/startEvent/ startEvent.json; schema:governance/workflows/elements/nodes/userTask/ createRecognizerFeedbackApprovalTask.json, userApprovalTask.json

## NodeFactoryProvider.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactoryRegistry.java
- 이 파일이 씀 (1): service:governance/workflows/elements/ NodeFactoryRegistry.java
- 쓰는 스키마 (1): schema:governance/workflows/elements/ nodeSubType.json

## NodeFactoryRegistry.java
- 이 파일을 씀 (2): service:governance/workflows/elements/ NodeFactory.java, NodeFactoryProvider.java
- 이 파일이 씀 (3): service:governance/workflows/elements/ NodeFactoryProvider.java, NodeInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ nodeSubType.json

## NodeInterface.java
- 이 파일을 씀 (21): service:governance/workflows/elements/ NodeFactory.java, NodeFactoryRegistry.java; service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java, CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, CollectMetadataTask.java, DataCompletenessTask.java, RejectRecognizerFeedbackTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java, SinkTask.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppTask.java; service:governance/workflows/elements/nodes/endEvent/ EndEvent.java; service:governance/workflows/elements/nodes/gateway/ ParallelGateway.java; service:governance/workflows/elements/nodes/startEvent/ StartEvent.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java; service:governance/workflows/flowable/ MainWorkflow.java
- 이 파일이 씀 (5): service:governance/workflows/ MainWorkflowTerminationListener.java, Workflow.java, WorkflowInstanceExecutionIdSetterListener.java, WorkflowInstanceStageListener.java; service:governance/workflows/flowable/builders/ FlowableListenerBuilder.java

## TriggerFactory.java
- 이 파일을 씀 (13): service:apps/bundles/autoPilot/ AutoPilotApp.java; service:governance/workflows/ BatchExecutionPlan.java, WorkflowFailureListener.java, WorkflowHandler.java, WorkflowInstanceListener.java, WorkflowSignalDispatcher.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java, FilterEntityImpl.java; service:governance/workflows/flowable/ TriggerWorkflow.java; service:jdbi3/ TaskRepository.java; service:migration/utils/v200/ MigrationUtil.java; service:util/ FlowableCleanup.java
- 이 파일이 씀 (9): service:/ Entity.java; service:governance/approval/ GovernanceApprovalRegistry.java; service:governance/workflows/ SinkEntityTypeRule.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ nodeSubType.json; schema:governance/workflows/elements/nodes/automatedTask/ sinkTask.json; schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json, noOpTrigger.json, periodicBatchEntityTrigger.json

## TriggerInterface.java
- 이 파일을 씀 (5): service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java; service:governance/workflows/flowable/ TriggerWorkflow.java
- 이 파일이 씀 (2): service:governance/workflows/ WorkflowInstanceListener.java; service:governance/workflows/flowable/builders/ FlowableListenerBuilder.java
