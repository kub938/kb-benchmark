# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/TestSuite/TestSuiteList

데이터 품질의 테스트 스위트 목록 탭. TestSuites 와 TestSuitesTable, useTestSuitesData·useTestSuiteFilters 훅이 조회, 필터, 정렬을 맡는다.

## TestSuiteListPanel.component.tsx
- 이 파일을 씀 (2): ui:components/DataQuality/TestSuite/TestSuiteList/ TestSuites.component.tsx; ui:components/observability/DataQuality/TestSuites/ TestSuites.tsx
- 이 파일이 씀 (6): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ Search.tsx; ui:components/DataQuality/TestSuite/TestSuiteList/ TestSuitesTable.component.tsx; ui:pages/DataQuality/ DataQualityPage.interface.ts

## TestSuites.component.tsx
- 이 파일을 씀 (1): ui:pages/DataQuality/ DataQualityClassBase.ts
- 이 파일이 씀 (15): ui-core:components/application/empty-placeholder/ empty-placeholder-shell.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronDown.tsx, Plus.tsx; ui:components/DataQuality/SummaryPannel/ PieChartSummaryPanel.component.tsx; ui:components/DataQuality/TestSuite/TestSuiteList/ TestSuiteListPanel.component.tsx, useTestSuitesListPage.ts; ui:components/common/EmptyPlaceholder/ PermissionPlaceholder.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:pages/DataQuality/ DataQualityProvider.tsx; ui:utils/ PermissionDerivation.ts, PermissionsUtils.ts

## TestSuitesTable.component.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/TestSuite/TestSuiteList/ TestSuiteListPanel.component.tsx
- 이 파일이 씀 (19): ui-core:/ index.ts; ui-core:components/application/empty-placeholder/ empty-placeholder-shell.tsx; ui-core:components/application/owner/ owner.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ EmptyTableSuite.tsx; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/Database/Profiler/TableProfiler/ProfilerProgressWidget/ ProfilerProgressWidget.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoFilteredResultsPlaceholder.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts, NextPrevious.tsx; ui:constants/ Color.constants.ts; ui:enums/ entity.enum.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:utils/ EntityNameUtils.ts, ObservabilityRouterClassBase.ts, RouterUtils.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json; schema:type/ paging.json

## useTestSuiteFilters.ts
- 이 파일을 씀 (1): ui:components/DataQuality/TestSuite/TestSuiteList/ useTestSuitesListPage.ts
- 이 파일이 씀 (6): ui:components/DataQuality/ DataQuality.interface.ts; ui:constants/ constants.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:utils/ EntityNameUtils.ts, ObservabilityRouterClassBase.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## useTestSuiteSortedTable.ts
- 이 파일을 씀 (1): ui:components/DataQuality/TestSuite/TestSuiteList/ useTestSuitesListPage.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## useTestSuitesData.ts
- 설명: 테스트 스위트 목록 조회 훅. fetchTestSuites 가 q 를 *escape(searchValue)* 로 만들어 getListTestSuitesBySearch 를 부르고 요청 파라미터를 키로 한 응답 캐시를 쓴다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (1): ui:components/DataQuality/TestSuite/TestSuiteList/ useTestSuitesListPage.ts
- 이 파일이 씀 (11): ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ TestSuite.enum.ts, common.enum.ts, entity.enum.ts; ui:hooks/paging/ usePaging.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:rest/ testAPI.ts; ui:utils/ PermissionDerivation.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## useTestSuitesListPage.ts
- 이 파일을 씀 (2): ui:components/DataQuality/TestSuite/TestSuiteList/ TestSuites.component.tsx; ui:components/observability/DataQuality/TestSuites/ TestSuites.tsx
- 이 파일이 씀 (7): ui:components/DataQuality/TestSuite/TestSuiteList/ useTestSuiteFilters.ts, useTestSuiteSortedTable.ts, useTestSuitesData.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/paging/ usePaging.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts, DataQualityProvider.tsx
