# openmetadata-ui/src/main/resources/ui/src/components/WorkflowDefinitions/WorkflowBuilder

워크플로우 정의를 노드와 연결선으로 편집하는 WorkflowBuilder 화면. WorkflowCanvas, CustomNodes, 사이드바, 실행 이력, 연결 조건 모달을 포함한다.

## ConnectionConditionModal.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ index.ts; ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx
- 이 파일이 씀 (7): ui-core:/ index.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui:constants/ WorkflowBuilder.constants.ts; ui:interface/ workflow-builder-components.interface.ts
- 쓰는 스키마 (1): schema:governance/workflows/elements/ nodeSubType.json

## CustomControls.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/ WorkflowCanvas.tsx
- 이 파일이 씀 (11): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ GitBranch01.tsx, Maximize01.tsx, Minus.tsx, Plus.tsx, WorkflowRedo.tsx, WorkflowUndo.tsx; ui:interface/ workflow-builder-components.interface.ts

## CustomNodes.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/ WorkflowCanvas.tsx
- 이 파일이 씀 (6): ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui:interface/ WorkflowBuilder.interface.ts; ui:utils/ NodeIconUtils.tsx, NodeUtils.ts
- 쓰는 스키마 (2): schema:governance/workflows/elements/ nodeSubType.json, nodeType.json

## EmptyCanvasMessage.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ WorkflowCanvas.tsx, index.ts
- 이 파일이 씀 (4): ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:interface/ workflow-builder-components.interface.ts

## ModeAwareFormField.tsx
- 이 파일을 씀 (3): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CollectMetadataForm.tsx, UserApprovalForm.tsx, index.ts
- 이 파일이 씀 (1): ui:contexts/ WorkflowModeContext.tsx

## NodeConfigSidebar.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ NodeFormSidebar.tsx, index.ts
- 이 파일이 씀 (13): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, WorkflowConfigFormV1.tsx; ui:constants/ WorkflowBuilder.constants.ts; ui:contexts/ WorkflowModeContext.tsx; ui:interface/ workflow-builder-components.interface.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ NodeUtils.ts, ToastUtils.ts, WorkflowConfigUtils.ts, WorkflowSerializationUtils.ts

## NodeFormSidebar.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ index.ts; ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx
- 이 파일이 씀 (8): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/ NodeConfigSidebar.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx; ui:enums/ entity.enum.ts; ui:interface/ workflow-builder-components.interface.ts; ui:rest/ metadataTypeAPI.ts
- 쓰는 스키마 (3): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ nodeSubType.json, nodeType.json

## StraightEdge.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/ WorkflowCanvas.tsx
- 이 파일이 씀 (4): ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ XClose.tsx; ui:contexts/ WorkflowModeContext.tsx

## WorkflowCanvas.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ index.ts; ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx
- 이 파일이 씀 (8): ui-core:components/base/card/ card.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/ CustomControls.tsx, CustomNodes.tsx, EmptyCanvasMessage.tsx, StraightEdge.tsx; ui:constants/ Lineage.constants.ts; ui:contexts/ WorkflowModeContext.tsx; ui:interface/ workflow-builder-components.interface.ts

## WorkflowControls.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ WorkflowHeader.tsx, index.ts
- 이 파일이 씀 (5): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:interface/ workflow-builder-components.interface.ts

## WorkflowExecutionHistory.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ index.ts; ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx
- 이 파일이 씀 (21): ui-core:components/foundations/ typography.tsx; ui-core:icons/ ClockRewind.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts, NextPrevious.tsx; ui:components/common/StatusBadge/ StatusBadge.interface.ts, StatusBadgeV2.component.tsx; ui:components/common/Table/ TableV2.tsx; ui:constants/ WorkflowBuilder.constants.ts, constants.ts; ui:enums/ Axios.enum.ts, entity.enum.ts, pagination.enum.ts; ui:hooks/ useFqn.ts; ui:rest/ workflowDefinitionsAPI.ts; ui:utils/ EntityLink.ts, EntityLinkUtils.ts, FqnUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:governance/workflows/ workflowInstance.json; schema:type/ paging.json

## WorkflowHeader.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ index.ts; ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx
- 이 파일이 씀 (17): ui-core:components/application/modals/ modal.tsx; ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ DotsVertical.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/ WorkflowControls.tsx; ui:components/common/IconButtons/ EditIconButton.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:interface/ workflow-builder-components.interface.ts; ui:utils/ ToastUtils.ts

## WorkflowSidebar.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ index.ts; ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx
- 이 파일이 씀 (7): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui:constants/ WorkflowBuilder.constants.ts; ui:interface/ workflow-builder-components.interface.ts; ui:utils/ NodeIconUtils.tsx
- 쓰는 스키마 (2): schema:governance/workflows/elements/ nodeSubType.json, nodeType.json

## index.ts
- 이 파일이 씀 (9): ui:components/WorkflowDefinitions/WorkflowBuilder/ ConnectionConditionModal.tsx, EmptyCanvasMessage.tsx, NodeConfigSidebar.tsx, NodeFormSidebar.tsx, WorkflowCanvas.tsx, WorkflowControls.tsx, WorkflowExecutionHistory.tsx, WorkflowHeader.tsx, WorkflowSidebar.tsx
