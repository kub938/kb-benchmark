# 영역: governance-workflows

노드와 연결선으로 거버넌스 워크플로우 정의를 편집하는 WorkflowBuilder 와 노드별 설정 폼 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/WorkflowDefinitions/WorkflowBuilder
워크플로우 정의를 노드와 연결선으로 편집하는 WorkflowBuilder 화면. WorkflowCanvas, CustomNodes, 사이드바, 실행 이력, 연결 조건 모달을 포함한다.
- 파일 14개
- 이어진 모듈: ui:utils, ui-core:components/foundations, ui:interface, schema:governance/workflows/elements

## ui:components/WorkflowDefinitions/WorkflowBuilder/common
워크플로우 빌더 폼에서 공통으로 쓰는 FormField 와 InfoLabel 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:components/WorkflowDefinitions/WorkflowBuilder/forms, ui-core:components/foundations

## ui:components/WorkflowDefinitions/WorkflowBuilder/forms
워크플로우 빌더의 노드별 설정 폼 모음. UserApprovalForm, SetActionForm, CheckConditionForm, CronExpressionBuilder, WorkflowConfigFormV1 등이 있다.
- 파일 20개
- 이어진 모듈: ui:contexts, schema:governance/workflows/elements, ui:enums, ui:utils

## ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ConditionBuilder
워크플로우 조건 편집용 ConditionBuilder. conditionBuilderTransformer 가 행과 규칙 payload 를 서로 바꾸고, conditionBuilderValueFetchers 가 소유자, 태그, 도메인 등 선택지를 가져온다.
- 파일 6개
- 이어진 모듈: ui:components/WorkflowDefinitions/WorkflowBuilder/forms, ui:rest, ui:utils, schema:type

## ui:components/WorkflowDefinitions/WorkflowCard
워크플로우 정의 하나를 카드로 보여주는 WorkflowCard 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/divider, ui-core:components/foundations

## ui:components/WorkflowDefinitions/Workflows
워크플로우 편집 상태를 담는 zustand 스토어 useWorkflowStore 와 WorkflowState, WorkflowNodeData 타입.
- 파일 2개
- 이어진 모듈: schema:governance/workflows, schema:governance/workflows/elements/nodes/startEvent, ui:components/WorkflowDefinitions/Workflows/Nodes/GatewayNode, ui:hooks

## ui:components/WorkflowDefinitions/Workflows/Nodes/GatewayNode
워크플로우 캔버스에서 분기를 나타내는 게이트웨이 노드 GatewayNode 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/WorkflowDefinitions/Workflows, ui:utils

## ui:pages/IntakeForms
인테이크 폼 관리 페이지. IntakeFormsPage 가 폼 목록을 보이고, IntakeFormDesignerModal 이 엔티티별 기본 필드(intakeFormFields)로 폼을 설계한다.
- 파일 5개
- 이어진 모듈: schema:governance, ui:utils, schema:api/governance, ui-core:components/base/badges

## ui:pages/WorkflowDefinitions/WorkflowBuilder
워크플로우를 노드로 설계하는 WorkflowBuilder. 워크플로우 정의를 편집하고 저장한다.
- 파일 1개
- 이어진 모듈: ui:hooks, ui:utils, ui:components/AppRouter, ui:components/WorkflowDefinitions/WorkflowBuilder

## ui:pages/WorkflowDefinitions/WorkflowDetails
워크플로우 상세 화면의 탭 종류를 정의하는 workflow-details.interface. WorkflowDetailsTabs 열거형을 선언한다.
- 파일 1개
- 이어진 모듈: ui:pages/WorkflowDefinitions/WorkflowsPage

## ui:pages/WorkflowDefinitions/WorkflowsPage
워크플로우 정의 목록 화면 WorkflowsPage. 워크플로우를 나열하고 생성, 상세 이동을 연결한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/AppRouter, ui:components/common/HeaderBreadcrumb, ui:components/common/NextPrevious
