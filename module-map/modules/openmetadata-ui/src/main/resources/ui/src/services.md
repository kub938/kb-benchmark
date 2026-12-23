# openmetadata-ui/src/main/resources/ui/src/services

워크플로를 저장하기 전에 검증하는 WorkflowValidationService. buildWorkflowForSave 와 testWorkflow 를 제공한다.

## WorkflowValidationService.ts
- 이 파일을 씀 (1): ui:hooks/ useWorkflowActions.ts
- 이 파일이 씀 (5): ui:constants/ WorkflowBuilder.constants.ts; ui:interface/ workflow-builder-components.interface.ts; ui:rest/ workflowDefinitionsAPI.ts; ui:utils/ ToastUtils.ts, WorkflowNodeConfigUtils.ts
- 쓰는 스키마 (4): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ nodeSubType.json, nodeType.json; schema:governance/workflows/elements/triggers/ periodicBatchEntityTrigger.json
