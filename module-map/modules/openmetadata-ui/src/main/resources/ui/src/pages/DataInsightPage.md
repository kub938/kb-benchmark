# openmetadata-ui/src/main/resources/ui/src/pages/DataInsightPage

데이터 인사이트 페이지. DataInsightProvider 와 useDataInsightProvider 가 팀·티어 필터 상태를 공유하고, KPIList 가 KPI 목록을 보여준다.

## DataInsight.interface.ts
- 이 파일을 씀 (1): ui:pages/DataInsightPage/ DataInsightProvider.tsx
- 이 파일이 씀 (4): ui:components/SearchDropdown/ SearchDropdown.interface.ts; ui:enums/ DataInsight.enum.ts; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.ts
- 쓰는 스키마 (2): schema:dataInsight/kpi/ kpi.json; schema:entity/classification/ tag.json

## DataInsightClassBase.ts
- 이 파일을 씀 (3): ui:pages/DataInsightPage/ DataInsightPage.component.tsx; ui:pages/DataInsightPage/DataInsightHeader/ DataInsightHeader.component.tsx; ui:pages/DataInsightPage/DataInsightLeftPanel/ DataInsightLeftPanel.tsx
- 이 파일이 씀 (8): ui:components/DataInsight/AppAnalyticsTab/ AppAnalyticsTab.component.tsx; ui:components/DataInsight/DataAssetsTab/ DataAssetsTab.component.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageMenu.tsx; ui:interface/ data-insight.interface.ts; ui:pages/DataInsightPage/ KPIList.tsx; ui:pages/DataInsightPage/DataInsightLeftPanel/ DataInsightLeftPanel.tsx; ui:utils/ DataInsightPureUtils.ts; ui:utils/i18next/ LocalUtil.tsx

## DataInsightPage.component.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (20): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/ResizablePanels/ ResizableLeftPanels.tsx; ui:constants/ DataInsight.constants.ts, Learning.constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ DataInsight.enum.ts, common.enum.ts, permissions.enum.ts; ui:hoc/ withPageLayout.tsx; ui:interface/ data-insight.interface.ts; ui:pages/DataInsightPage/ DataInsightClassBase.ts, DataInsightProvider.tsx; ui:pages/DataInsightPage/DataInsightHeader/ DataInsightHeader.component.tsx; ui:utils/ DataInsightPureUtils.ts, PermissionsUtils.ts, useRequiredParams.ts; ui:utils/common/ layout.utils.ts
- 쓰는 스키마 (2): schema:dataInsight/ dataInsightChartResult.json; schema:entity/policies/ policy.json

## DataInsightProvider.tsx
- 이 파일을 씀 (6): ui:components/DataInsight/ DataInsightChartCard.tsx, DataInsightSummary.tsx; ui:components/DataInsight/AppAnalyticsTab/ AppAnalyticsTab.component.tsx; ui:components/DataInsight/DataAssetsTab/ DataAssetsTab.component.tsx; ui:pages/DataInsightPage/ DataInsightPage.component.tsx; ui:pages/DataInsightPage/DataInsightHeader/ DataInsightHeader.component.tsx
- 이 파일이 씀 (18): ui:components/SearchDropdown/ SearchDropdown.interface.ts; ui:components/common/Loader/ Loader.tsx; ui:constants/ DataInsight.constants.ts, char.constants.ts, constants.ts, profiler.constant.ts; ui:enums/ AdvancedSearch.enum.ts, DataInsight.enum.ts, entity.enum.ts, search.enum.ts; ui:interface/ data-insight.interface.ts; ui:pages/DataInsightPage/ DataInsight.interface.ts; ui:rest/ DataInsightAPI.ts, KpiAPI.ts, searchAPI.ts, tagAPI.ts; ui:utils/ AdvancedSearchClassBase.ts, EntityNameUtils.ts
- 쓰는 스키마 (2): schema:dataInsight/kpi/ kpi.json; schema:entity/classification/ tag.json

## KPIList.tsx
- 이 파일을 씀 (1): ui:pages/DataInsightPage/ DataInsightClassBase.ts
- 이 파일이 씀 (22): ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataInsight/ EmptyGraphPlaceholder.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ common.enum.ts, entity.enum.ts, permissions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ KpiAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionsUtils.ts, RouterUtils.ts, TableColumn.util.tsx; ui:utils/DeleteWidget/ DeleteWidgetUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:dataInsight/kpi/ kpi.json; schema:entity/policies/ policy.json; schema:type/ paging.json
