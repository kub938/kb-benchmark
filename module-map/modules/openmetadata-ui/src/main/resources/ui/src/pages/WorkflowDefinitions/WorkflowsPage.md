# openmetadata-ui/src/main/resources/ui/src/pages/WorkflowDefinitions/WorkflowsPage

워크플로우 목록 페이지. WorkflowsPage, WorkflowList(WorkflowListItem), WorkflowsPageSection 으로 워크플로우 정의 목록과 상단 확장 영역을 구성한다.

## WorkflowList.tsx
- 이 파일을 씀 (1): ui:pages/WorkflowDefinitions/WorkflowsPage/ WorkflowsPage.tsx
- 이 파일이 씀 (6): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui:components/WorkflowDefinitions/WorkflowCard/ WorkflowCard.component.tsx; ui:utils/ GlobalSettingsUtils.tsx, WorkflowClassBase.ts
- 쓰는 스키마 (1): schema:governance/workflows/ workflowDefinition.json

## WorkflowsPage.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ AuthenticatedAppRouter.tsx, SettingsRouter.tsx
- 이 파일이 씀 (41): ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:icons/ CursorClick01.tsx, Plus.tsx, Settings01.tsx, Workflow.tsx, ZapFast.tsx; ui:components/Learning/LearningIcon/ LearningIcon.component.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/EmptyPlaceholder/ FeaturesPlaceholder.tsx, PermissionPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx, HeaderBreadcrumb.utils.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts, NextPrevious.tsx; ui:components/common/atoms/drawer/ useDrawerFooter.tsx, useDrawerHeader.tsx; ui:constants/ Learning.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ Axios.enum.ts, pagination.enum.ts, permissions.enum.ts; ui:hooks/ useAppMode.ts; ui:hooks/paging/ useSavedPageSize.ts; ui:pages/WorkflowDefinitions/WorkflowDetails/ workflow-details.interface.ts; ui:pages/WorkflowDefinitions/WorkflowsPage/ WorkflowList.tsx, WorkflowsPageSection.tsx; ui:rest/ workflowDefinitionsAPI.ts; ui:utils/ PermissionsUtils.ts, ToastUtils.ts, WorkflowClassBase.ts, WorkflowRouterUtils.ts, WorkflowValidationUtils.ts
- 쓰는 스키마 (3): schema:entity/policies/ policy.json; schema:governance/workflows/ workflowDefinition.json; schema:type/ paging.json

## WorkflowsPageSection.tsx
- 이 파일을 씀 (1): ui:pages/WorkflowDefinitions/WorkflowsPage/ WorkflowsPage.tsx
- 이 파일이 씀 (1): ui:utils/ WorkflowClassBase.ts
