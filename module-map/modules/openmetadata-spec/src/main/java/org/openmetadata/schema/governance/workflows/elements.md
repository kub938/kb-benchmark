# openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements

거버넌스 워크플로 정의 인터페이스. WorkflowNodeDefinitionInterface가 노드의 config, input, output, 노드 유형을 다루고 WorkflowTriggerInterface가 트리거를 나타낸다.

## WorkflowNodeDefinitionInterface.java
- 이 파일을 씀 (13): service:governance/workflows/ BatchExecutionPlan.java, EntityStatusWorkflows.java, SinkEntityTypeRule.java; service:governance/workflows/elements/ NodeFactory.java, NodeFactoryRegistry.java, TriggerFactory.java; service:governance/workflows/flowable/ MainWorkflow.java; service:jdbi3/ WorkflowDefinitionRepository.java; service:migration/utils/v1105/ MigrationUtil.java; service:migration/utils/v170/ MigrationUtil.java; service:migration/utils/v190/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:tasks/ TaskWorkflowLifecycleResolver.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (20): schema:governance/workflows/elements/nodes/automatedTask/ applyRecognizerFeedbackTask.json, checkChangeDescriptionTask.json, checkEntityAttributesTask.json, collectMetadataTask.json, createAndRunAIAutomationTask.json, createAndRunIngestionPipelineTask.json, dataCompletenessTask.json, policyAgentTaskDefinition.json, rejectRecognizerFeedbackTask.json, rollbackEntityTask.json, runAppTask.json, setEntityAttributeTask.json, setEntityCertificationTask.json, setGlossaryTermStatusTask.json, sinkTask.json; schema:governance/workflows/elements/nodes/endEvent/ endEvent.json; schema:governance/workflows/elements/nodes/gateway/ parallelGateway.json; schema:governance/workflows/elements/nodes/startEvent/ startEvent.json; schema:governance/workflows/elements/nodes/userTask/ createRecognizerFeedbackApprovalTask.json, userApprovalTask.json

## WorkflowTriggerInterface.java
- 이 파일을 씀 (3): service:governance/workflows/ SinkEntityTypeRule.java, WorkflowHandler.java; service:migration/utils/v190/ MigrationUtil.java
- 쓰는 스키마 (3): schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json, noOpTrigger.json, periodicBatchEntityTrigger.json
