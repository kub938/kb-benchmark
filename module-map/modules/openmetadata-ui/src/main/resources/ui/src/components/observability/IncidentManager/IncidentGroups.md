# openmetadata-ui/src/main/resources/ui/src/components/observability/IncidentManager/IncidentGroups

인시던트 관리의 그룹 보기. 차원별로 묶은 IncidentGroupsView, 그룹 상세·드로어, 필터, 추세 스파크라인, 상태 일괄 변경(useIncidentGroupBulkUpdate)과 실패 모달을 맡는다.

## IncidentGroupBulk.utils.ts
- 이 파일을 씀 (2): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupBulkStatusModal.tsx, useIncidentGroupBulkUpdate.ts
- 이 파일이 씀 (3): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.types.ts; ui:constants/ TestSuite.constant.ts; ui:rest/ incidentManagerAPI.ts
- 쓰는 스키마 (4): schema:api/tests/ createTestCaseResolutionStatus.json; schema:tests/ testCaseResolutionStatus.json; schema:type/ bulkOperationResult.json, entityReference.json

## IncidentGroupBulkFailuresModal.tsx
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsView.tsx
- 이 파일이 씀 (5): ui-core:components/application/modals/ simple-modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.types.ts

## IncidentGroupBulkStatusModal.tsx
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsView.tsx
- 이 파일이 씀 (13): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/application/modals/ simple-modal.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Glossary/hooks/ useEntityReferenceOptions.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupBulk.utils.ts, IncidentGroups.constants.ts, IncidentGroups.types.ts, IncidentSeverityBadge.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:utils/ EntityReferenceUtils.ts
- 쓰는 스키마 (1): schema:api/tests/ createTestCaseResolutionStatus.json

## IncidentGroupByDropdown.tsx
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsView.tsx
- 이 파일이 씀 (7): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ ChevronDown.tsx, LayersTwo01.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.constants.ts, IncidentGroups.types.ts, IncidentGroups.utils.ts

## IncidentGroupDetail.tsx
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsView.tsx
- 이 파일이 씀 (19): ui-core:/ index.ts; ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowLeft.tsx, FilterLines.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupRelatedBadge.tsx, IncidentGroups.constants.ts, IncidentGroups.types.ts, IncidentGroups.utils.ts, IncidentGroupsLoadError.tsx, IncidentList.tsx, IncidentSeverityBadge.tsx, useIncidentGroupIncidents.ts; ui:constants/ constants.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/i18next/ LocalUtil.tsx

## IncidentGroupDrawer.tsx
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsView.tsx
- 이 파일이 씀 (23): ui-core:/ index.ts; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Alert.tsx, ArrowRight.tsx, Calendar.tsx, Clock.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupRelatedBadge.tsx, IncidentGroups.constants.ts, IncidentGroups.types.ts, IncidentGroups.utils.ts, IncidentGroupsLoadError.tsx, IncidentList.tsx, IncidentSeverityBadge.tsx, useIncidentGroupIncidents.ts; ui:constants/ constants.ts; ui:utils/date-time/ DateTimeUtils.ts

## IncidentGroupIncidents.utils.ts
- 이 파일을 씀 (2): ui:components/observability/IncidentManager/IncidentGroups/ useIncidentGroupBulkUpdate.ts, useIncidentGroupIncidents.ts
- 이 파일이 씀 (5): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.constants.ts, IncidentGroups.types.ts, IncidentGroups.utils.ts; ui:rest/ incidentManagerAPI.ts; ui:utils/ PaginationUtils.ts
- 쓰는 스키마 (2): schema:tests/ testCaseIncidentGroup.json; schema:type/ paging.json

## IncidentGroupRelatedBadge.tsx
- 이 파일을 씀 (3): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupDetail.tsx, IncidentGroupDrawer.tsx, IncidentGroupsTable.tsx
- 이 파일이 씀 (3): ui-core:components/base/badges/ badges.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.types.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCaseIncidentGroup.json

## IncidentGroups.constants.ts
- 이 파일을 씀 (16): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupBulkStatusModal.tsx, IncidentGroupByDropdown.tsx, IncidentGroupDetail.tsx, IncidentGroupDrawer.tsx, IncidentGroupIncidents.utils.ts, IncidentGroups.utils.ts, IncidentGroupsFilters.tsx, IncidentGroupsSelectionBar.tsx, IncidentGroupsTable.tsx, IncidentGroupsView.tsx, IncidentList.tsx, IncidentSeverityBadge.tsx, IncidentStatusBreakdown.tsx, IncidentTrendSparkline.tsx, useIncidentGroupBulkUpdate.ts, useIncidentGroups.ts
- 이 파일이 씀 (7): ui-core:components/base/badges/ badge-types.ts, badges.tsx; ui-core:icons/ CheckCircle.tsx, Table.tsx, User01.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.types.ts; ui:rest/ incidentManagerAPI.ts
- 쓰는 스키마 (3): schema:api/tests/ createTestCaseResolutionStatus.json; schema:tests/ testCaseIncidentGroup.json, testCaseResolutionStatus.json

## IncidentGroups.types.ts
- 이 파일을 씀 (22): ui:components/observability/IncidentManager/ IncidentManagerPageWidgets.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupBulk.utils.ts, IncidentGroupBulkFailuresModal.tsx, IncidentGroupBulkStatusModal.tsx, IncidentGroupByDropdown.tsx, IncidentGroupDetail.tsx, IncidentGroupDrawer.tsx, IncidentGroupIncidents.utils.ts, IncidentGroupRelatedBadge.tsx, IncidentGroups.constants.ts, IncidentGroups.utils.ts, IncidentGroupsFilters.tsx, IncidentGroupsLoadError.tsx, IncidentGroupsSelectionBar.tsx, IncidentGroupsTable.tsx, IncidentGroupsView.tsx, IncidentList.tsx, IncidentStatusBreakdown.tsx, IncidentTrendSparkline.tsx, useIncidentGroupBulkUpdate.ts, useIncidentGroupIncidents.ts, useIncidentGroups.ts
- 이 파일이 씀 (2): ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:rest/ incidentManagerAPI.ts
- 쓰는 스키마 (5): schema:api/tests/ createTestCaseResolutionStatus.json; schema:tests/ testCaseIncidentGroup.json, testCaseResolutionStatus.json; schema:type/ bulkOperationResult.json, entityReference.json

## IncidentGroups.utils.ts
- 이 파일을 씀 (11): ui:components/observability/IncidentManager/ IncidentManagerPage.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupByDropdown.tsx, IncidentGroupDetail.tsx, IncidentGroupDrawer.tsx, IncidentGroupIncidents.utils.ts, IncidentGroupsTable.tsx, IncidentGroupsView.tsx, IncidentStatusBreakdown.tsx, IncidentTrendSparkline.tsx, useIncidentGroupIncidents.ts, useIncidentGroups.ts
- 이 파일이 씀 (5): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.constants.ts, IncidentGroups.types.ts; ui:rest/ incidentManagerAPI.ts; ui:utils/ EntityNameUtils.ts, PaginationUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCaseIncidentGroup.json

## IncidentGroupsFilters.tsx
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsView.tsx
- 이 파일이 씀 (20): ui-core:/ index.ts; ui-core:components/application/filter-select/ filter-select.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ dot-icon.tsx; ui:components/DataQuality/IncidentManager/Severity/ Severity.utils.ts; ui:components/IncidentManager/ useIncidentFilterOptions.ts; ui:components/common/DateRangeFilter/ DateRangeFilter.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.constants.ts, IncidentGroups.types.ts; ui:constants/ TestSuite.constant.ts, char.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/common/ useDebouncedValue.ts; ui:rest/ incidentManagerAPI.ts, teamsAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, EntityReferenceUtils.ts, FqnUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## IncidentGroupsLoadError.tsx
- 이 파일을 씀 (3): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupDetail.tsx, IncidentGroupDrawer.tsx, IncidentGroupsView.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:icons/ AlertCircle.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.types.ts

## IncidentGroupsSelectionBar.tsx
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsView.tsx
- 이 파일이 씀 (11): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ dot-icon.tsx, typography.tsx; ui-core:icons/ CheckCircle.tsx; ui:components/DataQuality/IncidentManager/Severity/ Severity.utils.ts; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.constants.ts, IncidentGroups.types.ts; ui:constants/ TestSuite.constant.ts
- 쓰는 스키마 (2): schema:api/tests/ createTestCaseResolutionStatus.json; schema:tests/ testCaseResolutionStatus.json

## IncidentGroupsTable.tsx
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsView.tsx
- 이 파일이 씀 (21): ui-core:/ index.ts; ui-core:components/application/owner/ owner-utils.ts; ui-core:components/base/avatar/ avatar-group.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronRight.tsx, Cube01.tsx, LayersTwo01.tsx, User01.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupRelatedBadge.tsx, IncidentGroups.constants.ts, IncidentGroups.types.ts, IncidentGroups.utils.ts, IncidentSeverityBadge.tsx, IncidentStatusBreakdown.tsx, IncidentTrendSparkline.tsx; ui:constants/ constants.ts; ui:rest/ incidentManagerAPI.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCaseIncidentGroup.json

## IncidentGroupsView.tsx
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/ IncidentManagerPage.tsx
- 이 파일이 씀 (33): ui-core:/ index.ts; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Search.tsx, ShieldTick.tsx, TrendUp01.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoFilteredResultsPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupBulkFailuresModal.tsx, IncidentGroupBulkStatusModal.tsx, IncidentGroupByDropdown.tsx, IncidentGroupDetail.tsx, IncidentGroupDrawer.tsx, IncidentGroups.constants.ts, IncidentGroups.types.ts, IncidentGroups.utils.ts, IncidentGroupsFilters.tsx, IncidentGroupsLoadError.tsx, IncidentGroupsSelectionBar.tsx, IncidentGroupsTable.tsx, useIncidentGroupBulkUpdate.ts, useIncidentGroups.ts; ui:constants/ constants.ts; ui:context/RouteVisibilityProvider/ RouteVisibilityProvider.tsx; ui:hooks/ useDomainStore.ts; ui:utils/ PaginationUtils.ts, ToastUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:tests/ testCaseIncidentGroup.json

## IncidentList.tsx
- 이 파일을 씀 (2): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupDetail.tsx, IncidentGroupDrawer.tsx
- 이 파일이 씀 (26): ui-core:/ index.ts; ui-core:components/application/owner/ owner-chip.tsx, owner-utils.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Alert.tsx, Database.tsx, ShieldTick.tsx; ui:components/DataQuality/IncidentManager/Severity/ InlineSeverity.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseStatus/ InlineTestCaseIncidentStatus.component.tsx; ui:components/IncidentManager/ IncidentManager.utils.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.constants.ts, IncidentGroups.types.ts, IncidentSeverityBadge.tsx; ui:constants/ TestSuite.constant.ts, constants.ts; ui:enums/ entity.enum.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:utils/ EntityNameUtils.ts, FqnUtils.ts, ObservabilityRouterClassBase.ts, PermissionDerivation.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCaseResolutionStatus.json

## IncidentSeverityBadge.tsx
- 이 파일을 씀 (6): ui:components/DataQuality/IncidentManager/Severity/ Severity.component.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupBulkStatusModal.tsx, IncidentGroupDetail.tsx, IncidentGroupDrawer.tsx, IncidentGroupsTable.tsx, IncidentList.tsx
- 이 파일이 씀 (3): ui-core:components/base/badges/ badges.tsx; ui:components/DataQuality/IncidentManager/Severity/ Severity.utils.ts; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.constants.ts
- 쓰는 스키마 (1): schema:tests/ testCaseIncidentGroup.json

## IncidentStatusBreakdown.tsx
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsTable.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.constants.ts, IncidentGroups.types.ts, IncidentGroups.utils.ts; ui:constants/ constants.ts

## IncidentTrendSparkline.tsx
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsTable.tsx
- 이 파일이 씀 (7): ui-core:components/base/box/ box.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.constants.ts, IncidentGroups.types.ts, IncidentGroups.utils.ts; ui:utils/date-time/ DateTimeUtils.ts

## useIncidentGroupBulkUpdate.ts
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsView.tsx
- 이 파일이 씀 (8): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupBulk.utils.ts, IncidentGroupIncidents.utils.ts, IncidentGroups.constants.ts, IncidentGroups.types.ts; ui:constants/ constants.ts; ui:hooks/ useDomainStore.ts; ui:rest/ incidentManagerAPI.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (4): schema:api/tests/ createTestCaseResolutionStatus.json; schema:tests/ testCaseIncidentGroup.json, testCaseResolutionStatus.json; schema:type/ bulkOperationResult.json

## useIncidentGroupIncidents.ts
- 이 파일을 씀 (2): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupDetail.tsx, IncidentGroupDrawer.tsx
- 이 파일이 씀 (11): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupIncidents.utils.ts, IncidentGroups.types.ts, IncidentGroups.utils.ts; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ permissions.enum.ts; ui:hooks/ useDomainStore.ts; ui:hooks/paging/ usePageSizeState.ts; ui:hooks/useEntityPermissions/ cacheInlinePermissions.utils.ts; ui:rest/ incidentManagerAPI.ts; ui:rest/queries/ incidentGroupsQuery.ts
- 쓰는 스키마 (2): schema:tests/ testCaseIncidentGroup.json, testCaseResolutionStatus.json

## useIncidentGroups.ts
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsView.tsx
- 이 파일이 씀 (10): ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroups.constants.ts, IncidentGroups.types.ts, IncidentGroups.utils.ts, useIncidentPaging.ts; ui:constants/ constants.ts; ui:hooks/ useDomainStore.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:rest/ incidentManagerAPI.ts; ui:rest/queries/ incidentGroupsQuery.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCaseIncidentGroup.json

## useIncidentPaging.ts
- 이 파일을 씀 (1): ui:components/observability/IncidentManager/IncidentGroups/ useIncidentGroups.ts
- 이 파일이 씀 (1): ui:hooks/paging/ usePageSizeState.ts
