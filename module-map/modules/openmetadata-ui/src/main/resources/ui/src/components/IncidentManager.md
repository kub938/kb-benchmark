# openmetadata-ui/src/main/resources/ui/src/components/IncidentManager

인시던트 관리자 목록 화면(IncidentManager). 목록 조회, URL 필터, 담당자 옵션, 행별 권한, 심각도·상태·담당자 변경을 각각 훅으로 나눠 맡는다.

## IncidentManager.component.tsx
- 이 파일을 씀 (2): ui:components/Database/Profiler/TableProfiler/IncidentsTab/ IncidentsTab.component.tsx; ui:pages/IncidentManager/ IncidentManagerPage.tsx
- 이 파일이 씀 (24): ui-core:/ index.ts; ui-core:components/application/filter-select/ filter-select.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/IncidentManager/ IncidentManager.interface.ts, IncidentManagerTable.component.tsx, useIncidentFilterOptions.ts, useIncidentManagerListPage.ts; ui:components/common/DateRangeFilter/ DateRangeFilter.tsx; ui:components/common/EmptyPlaceholder/ PermissionPlaceholder.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:constants/ TestSuite.constant.ts, char.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/common/ useDebouncedValue.ts; ui:rest/ teamsAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, EntityReferenceUtils.ts, FqnUtils.ts, ObservabilityRouterClassBase.ts, PermissionDerivation.ts, PermissionsUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:tests/ testCaseResolutionStatus.json

## IncidentManager.interface.ts
- 이 파일을 씀 (1): ui:components/IncidentManager/ IncidentManager.component.tsx
- 쓰는 스키마 (1): schema:entity/data/ table.json

## IncidentManager.utils.ts
- 이 파일을 씀 (2): ui:components/IncidentManager/ useIncidentActions.ts; ui:components/observability/IncidentManager/IncidentGroups/ IncidentList.tsx
- 이 파일이 씀 (2): ui:rest/ incidentManagerAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCaseResolutionStatus.json

## IncidentManagerTable.component.tsx
- 이 파일을 씀 (1): ui:components/IncidentManager/ IncidentManager.component.tsx
- 이 파일이 씀 (23): ui-core:/ index.ts; ui-core:components/application/owner/ owner.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ ShieldTick.tsx; ui:components/DataQuality/IncidentManager/Severity/ Severity.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseStatus/ TestCaseIncidentManagerStatus.component.tsx; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/common/DateTimeDisplay/ DateTimeDisplay.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts, NextPrevious.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.interface.ts; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:enums/ entity.enum.ts; ui:pages/IncidentManager/ IncidentManager.interface.ts; ui:utils/ EntityNameUtils.ts, FqnUtils.ts, ObservabilityRouterClassBase.ts, PermissionDerivation.ts, PermissionsUtils.ts, RouterUtils.ts
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:entity/policies/ policy.json; schema:tests/ testCase.json, testCaseResolutionStatus.json

## useIncidentActions.ts
- 이 파일을 씀 (1): ui:components/IncidentManager/ useIncidentManagerListPage.ts
- 이 파일이 씀 (4): ui:components/IncidentManager/ IncidentManager.utils.ts; ui:pages/IncidentManager/ IncidentManager.interface.ts; ui:rest/ incidentManagerAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json, testCaseResolutionStatus.json

## useIncidentFilterOptions.ts
- 이 파일을 씀 (3): ui:components/IncidentManager/ IncidentManager.component.tsx, useIncidentManagerListPage.ts; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsFilters.tsx
- 이 파일이 씀 (12): ui:constants/ char.constants.ts, constants.ts; ui:enums/ search.enum.ts; ui:hooks/ useDomainStore.ts; ui:interface/ search.interface.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:rest/ incidentManagerAPI.ts, miscAPI.ts, searchAPI.ts; ui:utils/ DomainFilterUtils.ts, EntityNameUtils.ts, ExplorePureUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:search/ aggregationRequest.json

## useIncidentFilters.ts
- 이 파일을 씀 (1): ui:components/IncidentManager/ useIncidentManagerListPage.ts
- 이 파일이 씀 (3): ui:constants/ constants.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:rest/ incidentManagerAPI.ts

## useIncidentList.ts
- 이 파일을 씀 (1): ui:components/IncidentManager/ useIncidentManagerListPage.ts
- 이 파일이 씀 (12): ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:hooks/ useDomainStore.ts; ui:hooks/paging/ usePaging.ts; ui:pages/IncidentManager/ IncidentManager.interface.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:rest/ incidentManagerAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ include.json

## useIncidentManagerListPage.ts
- 이 파일을 씀 (1): ui:components/IncidentManager/ IncidentManager.component.tsx
- 이 파일이 씀 (9): ui:components/IncidentManager/ useIncidentActions.ts, useIncidentFilterOptions.ts, useIncidentFilters.ts, useIncidentList.ts, useIncidentRowPermissions.ts; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:rest/ incidentManagerAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## useIncidentRowPermissions.ts
- 이 파일을 씀 (1): ui:components/IncidentManager/ useIncidentManagerListPage.ts
- 이 파일이 씀 (4): ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ permissions.enum.ts; ui:pages/IncidentManager/ IncidentManager.interface.ts
