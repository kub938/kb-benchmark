# 영역: ui-services

UI 가 서버와 통신하거나 서비스 로직을 처리하는 서비스 모듈 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:services
워크플로우 검증 서비스 WorkflowValidationService. buildWorkflowForSave 로 저장할 워크플로우를 만들고 testWorkflow 로 시험 실행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorkflowValidationService.ts); 이름은 그대로
- 이어진 모듈: schema:governance/workflows/elements, ui:utils, schema:governance/workflows, schema:governance/workflows/elements/triggers
