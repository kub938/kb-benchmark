# openmetadata-ui/src/main/resources/ui/src/components/IncidentManager

인시던트 매니저 목록 화면. 테이블 컴포넌트와 필터, 목록 조회, 행 권한, 담당자·심각도 변경을 나눈 useIncident* 훅들을 담는다.

## IncidentManager.component.tsx
- 이 파일을 씀 (2): ui:components/Database/Profiler/TableProfiler/IncidentsTab/ IncidentsTab.component.tsx; ui:pages/IncidentManager/ IncidentManagerPage.tsx
- 이 파일이 씀 (14): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui:components/IncidentManager/ IncidentManager.interface.ts, IncidentManagerTable.component.tsx, useIncidentManagerListPage.ts; ui:components/common/AsyncSelect/ AsyncSelect.tsx; ui:components/common/DatePickerMenu/ DatePickerMenu.component.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:constants/ TestSuite.constant.ts; ui:enums/ common.enum.ts; ui:pages/TasksPage/shared/ Assignees.tsx; ui:utils/ ObservabilityRouterClassBase.ts, PermissionDerivation.ts, PermissionsUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCaseResolutionStatus.json

## IncidentManager.interface.ts
- 이 파일을 씀 (1): ui:components/IncidentManager/ IncidentManager.component.tsx
- 쓰는 스키마 (1): schema:entity/data/ table.json

## IncidentManagerTable.component.tsx
- 이 파일을 씀 (2): ui:components/IncidentManager/ IncidentManager.component.tsx; ui:components/observability/IncidentManager/ IncidentManagerPage.tsx
- 이 파일이 씀 (22): ui-core:/ index.ts; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/owner/ owner.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui:components/DataQuality/IncidentManager/Severity/ Severity.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseStatus/ TestCaseIncidentManagerStatus.component.tsx; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/common/DateTimeDisplay/ DateTimeDisplay.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts, NextPrevious.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.interface.ts; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:enums/ entity.enum.ts; ui:pages/IncidentManager/ IncidentManager.interface.ts; ui:utils/ EntityNameUtils.ts, FqnUtils.ts, ObservabilityRouterClassBase.ts, PermissionDerivation.ts, PermissionsUtils.ts, RouterUtils.ts
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:entity/policies/ policy.json; schema:tests/ testCase.json, testCaseResolutionStatus.json

## useIncidentActions.ts
- 이 파일을 씀 (1): ui:components/IncidentManager/ useIncidentManagerListPage.ts
- 이 파일이 씀 (3): ui:pages/IncidentManager/ IncidentManager.interface.ts; ui:rest/ incidentManagerAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json, testCaseResolutionStatus.json

## useIncidentFilterOptions.ts
- 이 파일을 씀 (1): ui:components/IncidentManager/ useIncidentManagerListPage.ts
- 이 파일이 씀 (10): ui:components/DataQuality/TestCases/ FilterChip.interface.ts; ui:constants/ char.constants.ts, constants.ts; ui:enums/ search.enum.ts; ui:interface/ search.interface.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:rest/ incidentManagerAPI.ts, miscAPI.ts, searchAPI.ts; ui:utils/ EntityNameUtils.ts

## useIncidentFilters.ts
- 이 파일을 씀 (1): ui:components/IncidentManager/ useIncidentManagerListPage.ts
- 이 파일이 씀 (5): ui:components/DataQuality/TestCases/ FilterChip.interface.ts; ui:constants/ TestSuite.constant.ts; ui:pages/IncidentManager/ IncidentManager.interface.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:rest/ incidentManagerAPI.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json, testCaseResolutionStatus.json

## useIncidentList.ts
- 이 파일을 씀 (1): ui:components/IncidentManager/ useIncidentManagerListPage.ts
- 이 파일이 씀 (12): ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:hooks/ useDomainStore.ts; ui:hooks/paging/ usePaging.ts; ui:pages/IncidentManager/ IncidentManager.interface.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:rest/ incidentManagerAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ include.json

## useIncidentManagerListPage.ts
- 이 파일을 씀 (2): ui:components/IncidentManager/ IncidentManager.component.tsx; ui:components/observability/IncidentManager/ IncidentManagerPage.tsx
- 이 파일이 씀 (8): ui:components/IncidentManager/ useIncidentActions.ts, useIncidentFilterOptions.ts, useIncidentFilters.ts, useIncidentList.ts, useIncidentRowPermissions.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:rest/ incidentManagerAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## useIncidentRowPermissions.ts
- 이 파일을 씀 (1): ui:components/IncidentManager/ useIncidentManagerListPage.ts
- 이 파일이 씀 (4): ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ permissions.enum.ts; ui:pages/IncidentManager/ IncidentManager.interface.ts
