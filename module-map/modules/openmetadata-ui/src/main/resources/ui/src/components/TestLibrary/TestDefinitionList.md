# openmetadata-ui/src/main/resources/ui/src/components/TestLibrary/TestDefinitionList

테스트 라이브러리의 테스트 정의 목록 화면. 데이터, 필터, 모달, 행별 권한을 각 훅으로 나누고 TestDefinitionTable 이 표를 그린다.

## TestDefinitionList.component.tsx
- 이 파일을 씀 (1): ui:pages/TestLibrary/ TestLibraryPage.tsx
- 이 파일이 씀 (21): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Learning/LearningIcon/ LearningIcon.component.tsx; ui:components/TestLibrary/TestDefinitionDetailsPanel/ TestDefinitionDetailsPanel.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionForm.component.tsx; ui:components/TestLibrary/TestDefinitionList/ TestDefinitionTable.component.tsx, useTestDefinitionListPage.ts; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/EmptyPlaceholder/ PermissionPlaceholder.tsx; ui:components/common/atoms/filters/ useFilterSelection.tsx, useQuickFiltersWithComponent.tsx; ui:components/common/atoms/navigation/ useListSearchInput.tsx; ui:constants/ Learning.constants.ts, TestDefinition.constants.ts; ui:enums/ search.enum.ts; ui:utils/ EntityNameUtils.ts; ui:utils/common/ layout.utils.ts

## TestDefinitionTable.component.tsx
- 이 파일을 씀 (2): ui:components/TestLibrary/TestDefinitionList/ TestDefinitionList.component.tsx; ui:components/observability/TestLibrary/ TestLibraryPage.tsx
- 이 파일이 씀 (19): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, FileShield02.tsx, NoFilterFunnel.tsx, Trash01.tsx; ui:components/TestLibrary/TestDefinitionList/ TestDefinitionTable.interface.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoFilteredResultsPlaceholder.tsx; ui:components/common/NextPrevious/ NextPrevious.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewNew.tsx; ui:utils/ EntityNameUtils.ts, TestDefinitionUtils.ts
- 쓰는 스키마 (3): schema:entity/ bot.json; schema:entity/policies/ policy.json; schema:tests/ testDefinition.json

## TestDefinitionTable.interface.ts
- 이 파일을 씀 (1): ui:components/TestLibrary/TestDefinitionList/ TestDefinitionTable.component.tsx
- 이 파일이 씀 (2): ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts
- 쓰는 스키마 (1): schema:tests/ testDefinition.json

## useTestDefinitionData.ts
- 이 파일을 씀 (1): ui:components/TestLibrary/TestDefinitionList/ useTestDefinitionListPage.ts
- 이 파일이 씀 (3): ui:hooks/paging/ usePaging.ts; ui:rest/ testAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourcePermission.json; schema:tests/ testDefinition.json; schema:type/ paging.json

## useTestDefinitionFilters.ts
- 이 파일을 씀 (1): ui:components/TestLibrary/TestDefinitionList/ useTestDefinitionListPage.ts
- 이 파일이 씀 (6): ui:components/Explore/ ExplorePage.interface.ts; ui:constants/ TestDefinition.constants.ts, constants.ts; ui:hooks/ useTableFilters.ts; ui:hooks/paging/ usePaging.ts; ui:utils/ TestDefinitionUtils.ts

## useTestDefinitionListPage.ts
- 이 파일을 씀 (2): ui:components/TestLibrary/TestDefinitionList/ TestDefinitionList.component.tsx; ui:components/observability/TestLibrary/ TestLibraryPage.tsx
- 이 파일이 씀 (10): ui:components/TestLibrary/TestDefinitionList/ useTestDefinitionData.ts, useTestDefinitionFilters.ts, useTestDefinitionModals.ts, useTestDefinitionRowPermissions.ts; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:constants/ TestDefinition.constants.ts, constants.ts; ui:hooks/paging/ usePaging.ts; ui:utils/ PermissionDerivation.ts, PermissionsUtils.ts
- 쓰는 스키마 (1): schema:tests/ testDefinition.json

## useTestDefinitionModals.ts
- 이 파일을 씀 (1): ui:components/TestLibrary/TestDefinitionList/ useTestDefinitionListPage.ts
- 이 파일이 씀 (2): ui:rest/ testAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:tests/ testDefinition.json

## useTestDefinitionRowPermissions.ts
- 이 파일을 씀 (1): ui:components/TestLibrary/TestDefinitionList/ useTestDefinitionListPage.ts
- 이 파일이 씀 (5): ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:hooks/useEntityPermissions/ cacheInlinePermissions.utils.ts; ui:utils/ PermissionsUtils.ts
- 쓰는 스키마 (3): schema:entity/policies/ policy.json; schema:entity/policies/accessControl/ resourcePermission.json; schema:tests/ testDefinition.json
