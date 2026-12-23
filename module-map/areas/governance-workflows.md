# 영역: governance-workflows

노드와 연결선으로 거버넌스 워크플로우 정의를 편집하는 WorkflowBuilder 와 노드별 설정 폼 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/WorkflowDefinitions/WorkflowBuilder
워크플로우 정의를 노드와 연결선으로 편집하는 WorkflowBuilder 화면. WorkflowCanvas, CustomNodes, 사이드바, 실행 이력, 연결 조건 모달을 포함한다.
- 파일 14개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(CustomControls.tsx, CustomNodes.tsx, NodeConfigSidebar.tsx, NodeFormSidebar.tsx, StraightEdge.tsx, WorkflowCanvas.tsx 외 3개); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/foundations, ui:interface, schema:governance/workflows/elements

## ui:components/WorkflowDefinitions/WorkflowBuilder/common
워크플로우 빌더 폼에서 공통으로 쓰는 FormField 와 InfoLabel 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(InfoLabel.tsx); 이름은 그대로
- 이어진 모듈: ui:components/WorkflowDefinitions/WorkflowBuilder/forms, ui-core:components/foundations

## ui:components/WorkflowDefinitions/WorkflowBuilder/forms
워크플로우 빌더의 노드별 설정 폼 모음. UserApprovalForm, SetActionForm, CheckConditionForm, CronExpressionBuilder, WorkflowConfigFormV1 등이 있다.
- 파일 20개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 16개 바뀜(CheckChangeDescriptionForm.tsx, CheckConditionForm.tsx, CronExpressionBuilder.tsx, DataAssetFiltersSection.tsx, DataCompletenessForm.tsx, EndNodeForm.tsx 외 10개); 이름은 그대로
- 이어진 모듈: ui:contexts, ui:utils, schema:governance/workflows/elements, ui:enums

## ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ConditionBuilder
워크플로우 조건 편집용 ConditionBuilder. conditionBuilderTransformer 가 행과 규칙 payload 를 서로 바꾸고, conditionBuilderValueFetchers 가 소유자, 태그, 도메인 등 선택지를 가져온다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ConditionBuilder.tsx, conditionBuilderTransformer.ts, conditionBuilderValueFetchers.ts); 이름은 그대로
- 이어진 모듈: ui:components/WorkflowDefinitions/WorkflowBuilder/forms, schema:type, ui:components/common/GlossaryTermPicker, ui:rest

## ui:components/WorkflowDefinitions/WorkflowCard
워크플로우 정의 하나를 카드로 보여주는 WorkflowCard 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorkflowCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/divider, ui-core:components/foundations

## ui:components/WorkflowDefinitions/Workflows
워크플로우 편집 상태를 담는 zustand 스토어 useWorkflowStore 와 WorkflowState, WorkflowNodeData 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(useWorkflowStore.ts, workflows.interface.ts); 없어진 이름: useWorkflowStore, WorkflowState
- 이어진 모듈: ui:hooks, ui:interface

## ui:components/governance/govern
Govern 사이드바 섹션 모듈. governModule 이 용어집, 온톨로지 스튜디오, 분류, 메트릭, 워크플로 메뉴와 라우트를 등록한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/platform/ai-shell, ui:constants

## ui:pages/IntakeForms
인테이크 폼 관리 페이지. IntakeFormsPage 가 폼 목록을 보이고, IntakeFormDesignerModal 이 엔티티별 기본 필드(intakeFormFields)로 폼을 설계한다.
- 파일 5개
- 이어진 모듈: schema:governance, ui:utils, schema:api/governance, ui-core:components/base/badges

## ui:pages/WorkflowDefinitions/WorkflowBuilder
워크플로우를 노드로 설계하는 WorkflowBuilder. 워크플로우 정의를 편집하고 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorkflowBuilder.tsx); 이름은 그대로
- 이어진 모듈: ui:components/WorkflowDefinitions/WorkflowBuilder, ui:hooks, ui:utils, ui:components/AppRouter

## ui:pages/WorkflowDefinitions/WorkflowDetails
워크플로우 상세 화면의 탭 종류를 정의하는 workflow-details.interface. WorkflowDetailsTabs 열거형을 선언한다.
- 파일 1개
- 이어진 모듈: ui:pages/WorkflowDefinitions/WorkflowsPage

## ui:pages/WorkflowDefinitions/WorkflowsPage
워크플로우 정의 목록 화면 WorkflowsPage. 워크플로우를 나열하고 생성, 상세 이동을 연결한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorkflowsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/AppRouter, ui:components/common/HeaderBreadcrumb, ui:components/common/NextPrevious
