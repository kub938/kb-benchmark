# openmetadata-ui/src/main/resources/ui/src/services

워크플로우 검증 서비스 WorkflowValidationService. buildWorkflowForSave 로 저장할 워크플로우를 만들고 testWorkflow 로 시험 실행한다.

## WorkflowValidationService.ts
- 이 파일을 씀 (1): ui:hooks/ useWorkflowActions.ts
- 이 파일이 씀 (7): ui:constants/ WorkflowBuilder.constants.ts; ui:interface/ workflow-builder-components.interface.ts; ui:rest/ workflowDefinitionsAPI.ts; ui:utils/ ToastUtils.ts, WorkflowConfigUtils.ts, WorkflowNodeConfigUtils.ts, WorkflowSerializationUtils.ts
- 쓰는 스키마 (5): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ nodeSubType.json, nodeType.json; schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json, periodicBatchEntityTrigger.json
