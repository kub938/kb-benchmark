# 영역: ui-services

UI 서비스 계층. WorkflowValidationService 가 워크플로를 저장하기 전에 검증하고 테스트한다.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:services
워크플로를 저장하기 전에 검증하는 WorkflowValidationService. buildWorkflowForSave 와 testWorkflow 를 제공한다.
- 파일 1개
- 이어진 모듈: schema:governance/workflows/elements, ui:utils, schema:governance/workflows, schema:governance/workflows/elements/triggers
