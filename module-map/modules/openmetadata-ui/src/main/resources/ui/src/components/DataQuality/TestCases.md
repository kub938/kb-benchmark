# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/TestCases

데이터 품질의 테스트 케이스 목록 탭. TestCases 컴포넌트와 useTestCaseList, useTestCaseFilters, useTestCaseActions 훅이 조회, 필터, 수정을 나눠 맡는다.

## FilterChip.interface.ts
- 이 파일을 씀 (4): ui:components/DataQuality/TestCases/ useTestCaseFilters.ts, useTestCaseListPage.tsx; ui:components/IncidentManager/ useIncidentFilterOptions.ts, useIncidentFilters.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## TestCaseListTableHeader.component.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/TestCases/ TestCases.component.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/ManageMenuButton/ ManageMenuButton.component.tsx

## TestCases.component.tsx
- 이 파일을 씀 (1): ui:pages/DataQuality/ DataQualityClassBase.ts
- 이 파일이 씀 (14): ui-core:components/application/empty-placeholder/ empty-placeholder-shell.tsx; ui:components/DataQuality/ DataQuality.interface.ts; ui:components/DataQuality/SummaryPannel/ PieChartSummaryPanel.component.tsx; ui:components/DataQuality/TestCases/ TestCaseListTableHeader.component.tsx, useTestCaseListPage.tsx; ui:components/Database/Profiler/DataQualityTab/ DataQualityTab.tsx; ui:components/common/DatePickerMenu/ DatePickerMenu.component.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:constants/ profiler.constant.ts; ui:enums/ common.enum.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts, DataQualityProvider.tsx; ui:utils/ ObservabilityRouterClassBase.ts, formPureUtils.ts

## useTestCaseActions.ts
- 이 파일을 씀 (1): ui:components/DataQuality/TestCases/ useTestCaseListPage.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## useTestCaseFilterOptions.tsx
- 이 파일을 씀 (2): ui:components/DataQuality/TestCases/ useTestCaseFilters.ts, useTestCaseListPage.tsx
- 이 파일이 씀 (8): ui:constants/ char.constants.ts, constants.ts, profiler.constant.ts; ui:enums/ search.enum.ts; ui:rest/ searchAPI.ts, tagAPI.ts; ui:utils/ EntityNameUtils.ts, TagClassBase.ts

## useTestCaseFilters.ts
- 이 파일을 씀 (1): ui:components/DataQuality/TestCases/ useTestCaseListPage.tsx
- 이 파일이 씀 (5): ui:components/DataQuality/ DataQuality.interface.ts; ui:components/DataQuality/TestCases/ FilterChip.interface.ts, useTestCaseFilterOptions.tsx; ui:constants/ profiler.constant.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts

## useTestCaseList.ts
- 설명: 테스트 케이스 목록 조회 훅. fetchTestCases 가 searchValue 를 *escape(searchValue)* 로 바꿔 getListTestCaseBySearch 의 q 로 보내고 실패하면 showErrorToast 를 띄운다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (1): ui:components/DataQuality/TestCases/ useTestCaseListPage.tsx
- 이 파일이 씀 (12): ui:components/DataQuality/ DataQuality.interface.ts; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:constants/ constants.ts, profiler.constant.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ entity.enum.ts; ui:hooks/paging/ usePaging.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:rest/ testAPI.ts; ui:utils/ PermissionsUtils.ts, ToastUtils.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 쓰는 스키마 (2): schema:entity/policies/ policy.json; schema:tests/ testCase.json

## useTestCaseListPage.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/TestCases/ TestCases.component.tsx
- 이 파일이 씀 (15): ui:components/DataQuality/TestCases/ FilterChip.interface.ts, useTestCaseActions.ts, useTestCaseFilterOptions.tsx, useTestCaseFilters.ts, useTestCaseList.ts; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:constants/ char.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:hooks/paging/ usePaging.ts; ui:pages/DataQuality/ DataQualityClassBase.ts, DataQualityPage.interface.ts, DataQualityProvider.tsx; ui:utils/ PermissionsUtils.ts, TestCaseUtils.tsx
- 쓰는 스키마 (1): schema:entity/policies/ policy.json
