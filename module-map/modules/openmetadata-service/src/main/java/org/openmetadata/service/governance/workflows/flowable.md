# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/flowable

Flowable 워크플로 공통 기반. BaseDelegate 가 예외 처리를 감싸고 MainWorkflow 가 워크플로 그래프의 입력과 도달 가능성을 검증하며 TriggerWorkflow 가 있다.

## BaseDelegate.java
- 이 파일이 씀 (4): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## MainWorkflow.java
- 이 파일을 씀 (3): service:governance/workflows/ Workflow.java, WorkflowHandler.java; service:migration/utils/v170/ MigrationUtil.java
- 이 파일이 씀 (9): service:governance/approval/ GovernanceApprovalRegistry.java; service:governance/workflows/ BatchExecutionPlan.java, Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ Edge.java, NodeFactory.java, NodeInterface.java; service:governance/workflows/elements/nodes/endEvent/ EndEvent.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ edge.json

## TriggerWorkflow.java
- 이 파일을 씀 (1): service:governance/workflows/ Workflow.java
- 이 파일이 씀 (2): service:governance/workflows/elements/ TriggerFactory.java, TriggerInterface.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowDefinition.json
