# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/TestCases

데이터 품질 테스트 케이스 목록. TestCases 컴포넌트와 필터(useTestCaseFilters), 목록 조회(useTestCaseList), 행 상태 수정(useTestCaseActions) 훅이 있다.

## FilterChip.interface.ts
- 이 파일을 씀 (6): ui:components/DataQuality/TestCases/ useTestCaseFilters.ts, useTestCaseListPage.tsx; ui:components/IncidentManager/ useIncidentFilterOptions.ts, useIncidentFilters.ts; ui:components/observability/common/FilterChip/ FilterBar.tsx, FilterChip.tsx
- 쓰는 스키마 (1): schema:entity/ type.json

## TestCaseListTableHeader.component.tsx
- 이 파일을 씀 (2): ui:components/DataQuality/TestCases/ TestCases.component.tsx; ui:components/observability/DataQuality/TestCases/ TestCases.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/ManageMenuButton/ ManageMenuButton.component.tsx

## TestCases.component.tsx
- 이 파일을 씀 (1): ui:pages/DataQuality/ DataQualityClassBase.ts
- 이 파일이 씀 (18): ui-core:components/application/empty-placeholder/ empty-placeholder-shell.tsx; ui:components/DataQuality/ DataQuality.interface.ts; ui:components/DataQuality/SummaryPannel/ PieChartSummaryPanel.component.tsx; ui:components/DataQuality/TestCases/ TestCaseListTableHeader.component.tsx, TestCases.utils.ts, useTestCaseListPage.tsx; ui:components/Database/Profiler/DataQualityTab/ DataQualityTab.tsx; ui:components/common/DatePickerMenu/ DatePickerMenu.component.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:constants/ DataQuality.constants.ts, profiler.constant.ts; ui:enums/ common.enum.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts, DataQualityProvider.tsx; ui:utils/ ObservabilityRouterClassBase.ts, PermissionDerivation.ts, PermissionsUtils.ts, formPureUtils.ts

## TestCases.utils.ts
- 이 파일을 씀 (1): ui:components/DataQuality/TestCases/ TestCases.component.tsx
- 이 파일이 씀 (1): ui-core:components/application/empty-placeholder/ empty-placeholder-shell.tsx

## useTestCaseActions.ts
- 이 파일을 씀 (1): ui:components/DataQuality/TestCases/ useTestCaseListPage.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## useTestCaseFilterOptions.tsx
- 이 파일을 씀 (2): ui:components/DataQuality/TestCases/ useTestCaseFilters.ts, useTestCaseListPage.tsx
- 이 파일이 씀 (10): ui:constants/ char.constants.ts, constants.ts, profiler.constant.ts; ui:enums/ DataQuality.enum.ts, search.enum.ts; ui:rest/ dataQualityDimensionAPI.ts, searchAPI.ts, tagAPI.ts; ui:utils/ EntityNameUtils.ts, TagClassBase.ts

## useTestCaseFilters.ts
- 이 파일을 씀 (1): ui:components/DataQuality/TestCases/ useTestCaseListPage.tsx
- 이 파일이 씀 (6): ui:components/DataQuality/ DataQuality.interface.ts; ui:components/DataQuality/TestCases/ FilterChip.interface.ts, useTestCaseFilterOptions.tsx; ui:constants/ constants.ts, profiler.constant.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts

## useTestCaseList.ts
- 설명: 테스트 케이스 목록 조회 훅. fetchTestCases 가 searchValue 를 *escape(searchValue)* 로 바꿔 getListTestCaseBySearch 의 q 로 보내고 실패하면 showErrorToast 를 띄운다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (1): ui:components/DataQuality/TestCases/ useTestCaseListPage.tsx
- 이 파일이 씀 (12): ui:components/DataQuality/ DataQuality.interface.ts; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:constants/ constants.ts, profiler.constant.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ entity.enum.ts; ui:hooks/paging/ usePaging.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:rest/ testAPI.ts; ui:utils/ PermissionDerivation.ts, ToastUtils.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourcePermission.json; schema:tests/ testCase.json; schema:type/ include.json

## useTestCaseListPage.tsx
- 이 파일을 씀 (2): ui:components/DataQuality/TestCases/ TestCases.component.tsx; ui:components/observability/DataQuality/TestCases/ TestCases.tsx
- 이 파일이 씀 (15): ui:components/DataQuality/TestCases/ FilterChip.interface.ts, useTestCaseActions.ts, useTestCaseFilterOptions.tsx, useTestCaseFilters.ts, useTestCaseList.ts; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:constants/ char.constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:hooks/paging/ usePaging.ts; ui:pages/DataQuality/ DataQualityClassBase.ts, DataQualityPage.interface.ts, DataQualityProvider.tsx; ui:utils/ PermissionsUtils.ts, TestCaseUtils.tsx
- 쓰는 스키마 (1): schema:entity/policies/ policy.json
