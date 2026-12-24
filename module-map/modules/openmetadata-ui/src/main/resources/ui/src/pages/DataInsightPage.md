# openmetadata-ui/src/main/resources/ui/src/pages/DataInsightPage

데이터 인사이트 페이지. DataInsightPage 와 DataInsightProvider 가 차트 필터와 데이터를 제공하고 KPIList 가 KPI 목록을 보여 주며 DataInsightClassBase 가 탭을 구성한다.

## DataInsightClassBase.ts
- 이 파일을 씀 (3): ui:pages/DataInsightPage/ DataInsightPage.component.tsx; ui:pages/DataInsightPage/DataInsightHeader/ DataInsightHeader.component.tsx; ui:pages/DataInsightPage/DataInsightLeftPanel/ DataInsightLeftPanel.tsx
- 이 파일이 씀 (12): ui-core:icons/ AppAnalytics.tsx, Assets.tsx, Kpi.tsx; ui:components/DataInsight/AppAnalyticsTab/ AppAnalyticsTab.component.tsx; ui:components/DataInsight/DataAssetsTab/ DataAssetsTab.component.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.interface.ts; ui:components/common/EntityPageInfos/ManageButton/ ManageMenu.tsx; ui:interface/ data-insight.interface.ts; ui:pages/DataInsightPage/ KPIList.tsx; ui:pages/DataInsightPage/DataInsightLeftPanel/ DataInsightLeftPanel.tsx; ui:utils/ DataInsightPureUtils.ts; ui:utils/i18next/ LocalUtil.tsx

## DataInsightPage.component.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (19): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui:components/DataInsight/DataInsightProvider/ DataInsightProvider.tsx; ui:components/common/EmptyPlaceholder/ PermissionPlaceholder.tsx; ui:components/common/ResizablePanels/ ResizableLeftPanels.tsx; ui:constants/ DataInsight.constants.ts, Learning.constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ DataInsight.enum.ts, permissions.enum.ts; ui:hoc/ withPageLayout.tsx; ui:interface/ data-insight.interface.ts; ui:pages/DataInsightPage/ DataInsightClassBase.ts; ui:pages/DataInsightPage/DataInsightHeader/ DataInsightHeader.component.tsx; ui:utils/ DataInsightPureUtils.ts, PermissionsUtils.ts, useRequiredParams.ts; ui:utils/common/ layout.utils.ts
- 쓰는 스키마 (2): schema:dataInsight/ dataInsightChartResult.json; schema:entity/policies/ policy.json

## DataInsightProvider.tsx
- 이 파일이 씀 (1): ui:components/DataInsight/DataInsightProvider/ DataInsightProvider.tsx

## KPIList.tsx
- 이 파일을 씀 (1): ui:pages/DataInsightPage/ DataInsightClassBase.ts
- 이 파일이 씀 (25): ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Trash01.tsx; ui:components/DataInsight/ EmptyGraphPlaceholder.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/EmptyPlaceholder/ PermissionPlaceholder.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/paging/ useSavedPageSize.ts; ui:hooks/useEntityPermissions/ useBulkEntityPermissions.ts; ui:rest/ KpiAPI.ts; ui:utils/ EntityNameUtils.ts, PaginationUtils.ts, PermissionsUtils.ts, RouterUtils.ts, TableColumn.util.tsx; ui:utils/DeleteWidget/ DeleteWidgetUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:dataInsight/kpi/ kpi.json; schema:entity/policies/ policy.json; schema:type/ paging.json
