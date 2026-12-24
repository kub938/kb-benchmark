# 영역: governance-workflows

노드와 연결선으로 거버넌스 워크플로우 정의를 편집하는 WorkflowBuilder 와 노드별 설정 폼 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/WorkflowDefinitions/WorkflowBuilder
워크플로 정의 빌더 캔버스. WorkflowCanvas, CustomNodes(시작·종료·자동·사용자 태스크 노드), 노드 설정 사이드바, 연결 조건 모달, 실행 이력, 헤더와 컨트롤을 구성한다.
- 파일 13개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(ConnectionConditionModal.tsx, NodeConfigSidebar.tsx, NodeFormSidebar.tsx, WorkflowHeader.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:interface, ui-core:components/foundations

## ui:components/WorkflowDefinitions/WorkflowBuilder/common
워크플로우 빌더 폼에서 공통으로 쓰는 FormField 와 InfoLabel 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(InfoLabel.tsx); 이름은 그대로
- 이어진 모듈: ui:components/WorkflowDefinitions/WorkflowBuilder/forms, ui-core:components/base/buttons, ui-core:components/foundations, ui-core:icons

## ui:components/WorkflowDefinitions/WorkflowBuilder/forms
워크플로 빌더의 노드·트리거 설정 폼. UserApprovalForm, CollectMetadataForm, CheckConditionForm, 트리거 설정과 Cron 빌더, 데이터 자산 필터 폼을 담는다.
- 파일 26개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui:contexts, ui:utils, schema:governance/workflows/elements, ui-core:components/foundations

## ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ConditionBuilder
워크플로우 조건 편집용 ConditionBuilder. conditionBuilderTransformer 가 행과 규칙 payload 를 서로 바꾸고, conditionBuilderValueFetchers 가 소유자, 태그, 도메인 등 선택지를 가져온다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(ConditionBuilder.constants.ts, ConditionBuilder.interface.ts, ConditionBuilder.tsx, conditionBuilderTransformer.ts, conditionBuilderValueFetchers.ts); 이름은 그대로
- 이어진 모듈: ui:components/WorkflowDefinitions/WorkflowBuilder/forms, ui:constants, ui:rest, ui:utils

## ui:components/WorkflowDefinitions/WorkflowCard
워크플로우 정의 하나를 카드로 보여주는 WorkflowCard 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorkflowCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:governance/workflows, ui-core:components/base/box, ui-core:components/base/card

## ui:components/governance/govern
Govern 사이드바 섹션 모듈. governModule 이 용어집, 온톨로지 스튜디오, 분류, 메트릭, 워크플로 메뉴와 라우트를 등록한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(govern.module.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/platform/ai-shell, ui:constants, ui:utils

## ui:pages/IntakeForms
Intake Form(수집 양식) 관리 페이지. IntakeFormsPage 와 IntakeFormsTable 로 목록을 보이고 IntakeFormDesignerModal 에서 양식을 설계하며 intakeFormFields 가 엔티티별 기본 필드를 정의한다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(IntakeFormDesignerBody.tsx, IntakeFormDesignerModal.tsx, IntakeFormsPage.tsx, IntakeFormsTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:governance, ui-core:components/base/box, ui-core:components/foundations

## ui:pages/WorkflowDefinitions/WorkflowBuilder
워크플로우를 노드로 설계하는 WorkflowBuilder. 워크플로우 정의를 편집하고 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorkflowBuilder.tsx); 새 이름: EmbeddedWorkflowBuilder
- 이어진 모듈: ui:hooks, ui:utils, ui:components/WorkflowDefinitions/WorkflowBuilder, ui:components/AppRouter

## ui:pages/WorkflowDefinitions/WorkflowDetails
워크플로우 상세 화면의 탭 종류를 정의하는 workflow-details.interface. WorkflowDetailsTabs 열거형을 선언한다.
- 파일 1개
- 이어진 모듈: ui:pages/WorkflowDefinitions/WorkflowsPage

## ui:pages/WorkflowDefinitions/WorkflowsPage
워크플로우 목록 페이지. WorkflowsPage, WorkflowList(WorkflowListItem), WorkflowsPageSection 으로 워크플로우 정의 목록과 상단 확장 영역을 구성한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(WorkflowList.tsx, WorkflowsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:components/common/EmptyPlaceholder, ui:enums
