# openmetadata-ui/src/main/resources/ui/src/components/DataInsight

데이터 인사이트의 차트와 요약 컴포넌트 모음. KPIChart, DailyActiveUsersChart, TopViewEntities, TopActiveUsers, PageViewsByEntitiesChart 등을 포함하고, isChartRefused 와 RefusedGraphPlaceholder 로 조회가 거부된 차트를 안내한다.

## CustomStatistic.tsx
- 이 파일을 씀 (3): ui:components/DataInsight/ DailyActiveUsersChart.tsx, DataInsightProgressBar.tsx, TotalEntityInsightSummary.component.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx

## DailyActiveUsersChart.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/AppAnalyticsTab/ AppAnalyticsTab.component.tsx
- 이 파일이 씀 (14): ui-core:charts/ line-chart.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/skeleton/ skeleton-paragraph.tsx; ui:components/DataInsight/ CustomStatistic.tsx, EmptyGraphPlaceholder.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:constants/ DataInsight.constants.ts; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.ts; ui:utils/ DataInsightChartUtils.tsx, DataInsightPureUtils.ts, ToastUtils.ts; ui:utils/common/ layout.utils.ts
- 쓰는 스키마 (3): schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json; schema:dataInsight/type/ dailyActiveUsers.json

## DataInsightChartCard.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/DataAssetsTab/ DataAssetsTab.component.tsx
- 이 파일이 씀 (26): ui-core:charts/ line-chart.tsx, use-chart-palette.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/skeleton/ skeleton-paragraph.tsx; ui-core:icons/ ChevronRight.tsx; ui:components/DataInsight/ DataInsightProgressBar.tsx, EmptyGraphPlaceholder.tsx, EntitySummaryProgressBar.component.tsx; ui:components/DataInsight/DataInsightProvider/ DataInsightProvider.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:constants/ DataInsight.constants.ts, explore.constants.ts; ui:enums/ DataInsight.enum.ts, search.enum.ts; ui:rest/ DataInsightAPI.ts; ui:utils/ ChartUtils.tsx, DataInsightChartUtils.tsx, DataInsightPureUtils.ts, RouterUtils.ts, SearchClassBase.ts, ToastUtils.ts; ui:utils/common/ layout.utils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:api/dataInsight/kpi/ createKpiRequest.json

## DataInsightProgressBar.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/ DataInsightChartCard.tsx
- 이 파일이 씀 (4): ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:icons/ CheckCircle02.tsx; ui:components/DataInsight/ CustomStatistic.tsx; ui:hooks/insights/ useDataInsightChartColors.ts

## DataInsightSummary.tsx
- 이 파일을 씀 (1): ui:pages/DataInsightPage/DataInsightHeader/ DataInsightHeader.component.tsx
- 이 파일이 씀 (18): ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataInsight/ EmptyGraphPlaceholder.tsx; ui:components/DataInsight/DataInsightProvider/ DataInsightProvider.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/common/SummaryCard/ SummaryCard.component.tsx; ui:constants/ DataInsight.constants.ts, constants.ts; ui:enums/ DataInsight.enum.ts; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.ts, teamsAPI.ts; ui:utils/ DataInsightPureUtils.ts, DataInsightUtils.tsx, EntityNameUtils.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/common/ layout.utils.ts
- 쓰는 스키마 (4): schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json; schema:dataInsight/type/ mostActiveUsers.json; schema:entity/teams/ team.json

## EmptyGraphPlaceholder.tsx
- 이 파일을 씀 (8): ui:components/DataInsight/ DailyActiveUsersChart.tsx, DataInsightChartCard.tsx, DataInsightSummary.tsx, KPIChart.tsx, PageViewsByEntitiesChart.tsx, TopActiveUsers.tsx, TopViewEntities.tsx; ui:pages/DataInsightPage/ KPIList.tsx
- 이 파일이 씀 (8): ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Database.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx; ui:constants/ docs.constants.ts; ui:enums/ Axios.enum.ts; ui:utils/i18next/ LocalUtil.tsx

## EntitySummaryProgressBar.component.tsx
- 이 파일을 씀 (2): ui:components/DataInsight/ DataInsightChartCard.tsx, TotalEntityInsightSummary.component.tsx
- 이 파일이 씀 (4): ui-core:components/base/grid/ grid.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/foundations/ typography.tsx; ui:constants/ constants.ts

## KPIChart.tsx
- 설명: KPI 차트와 최신 결과 영역. getLatestKpiResult 응답에 target, metricType, endDate, displayName, getKPIChartType 결과(chartType)를 붙여 UIKpiResult 를 만들고 KPILatestResultsV1 에 전달한다.
- 이 파일을 씀 (1): ui:pages/DataInsightPage/DataInsightHeader/ DataInsightHeader.component.tsx
- 이 파일이 씀 (24): ui-core:charts/ line-chart.tsx, palette.ts, types.ts, use-chart-palette.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/skeleton/ skeleton-paragraph.tsx; ui-core:icons/ Plus.tsx; ui:components/DataInsight/ EmptyGraphPlaceholder.tsx, KPILatestResultsV1.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx; ui:constants/ DataInsight.constants.ts, constants.ts; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.ts, KpiAPI.ts; ui:utils/ DataInsightChartUtils.tsx, ToastUtils.ts; ui:utils/KPI/ KPIUtils.ts; ui:utils/common/ layout.utils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:dataInsight/kpi/ kpi.json

## KPILatestResultsV1.tsx
- 설명: KPI별 남은 일수 카드, 진행 바, 정보 아이콘 툴팁을 그린다. getDaysRemaining 으로 daysLeft 를 구해 카드에는 0 이하를 0 으로 보여 주고, daysLeft<0 이거나 달성이면 getKpiResultFeedback 문구를 툴팁에 쓴다. KPIChart 가 UIKpiResult 를 넘긴다.
- 이 파일을 씀 (1): ui:components/DataInsight/ KPIChart.tsx
- 이 파일이 씀 (13): ui-core:charts/ palette.ts, use-chart-palette.ts; ui-core:charts/options/ common.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CheckCircle.tsx, InfoCircle.tsx; ui:interface/ data-insight.interface.ts; ui:utils/ DataInsightUtils.tsx; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:api/dataInsight/kpi/ createKpiRequest.json

## PageViewsByEntitiesChart.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/AppAnalyticsTab/ AppAnalyticsTab.component.tsx
- 이 파일이 씀 (15): ui-core:charts/ line-chart.tsx, use-chart-palette.ts; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/skeleton/ skeleton-paragraph.tsx; ui:components/DataInsight/ EmptyGraphPlaceholder.tsx, TotalEntityInsightSummary.component.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:constants/ DataInsight.constants.ts; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.ts; ui:utils/ DataInsightChartUtils.tsx, DataInsightPureUtils.ts, ToastUtils.ts; ui:utils/common/ layout.utils.ts
- 쓰는 스키마 (3): schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json; schema:dataInsight/type/ pageViewsByEntities.json

## TopActiveUsers.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/AppAnalyticsTab/ AppAnalyticsTab.component.tsx
- 이 파일이 씀 (13): ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton-paragraph.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataInsight/ EmptyGraphPlaceholder.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.ts; ui:utils/ EntitySortUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json; schema:dataInsight/type/ mostActiveUsers.json

## TopViewEntities.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/AppAnalyticsTab/ AppAnalyticsTab.component.tsx
- 이 파일이 씀 (12): ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton-paragraph.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataInsight/ EmptyGraphPlaceholder.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.ts; ui:utils/ StringUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json; schema:dataInsight/type/ mostViewedEntities.json

## TotalEntityInsightSummary.component.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/ PageViewsByEntitiesChart.tsx
- 이 파일이 씀 (10): ui-core:charts/ use-chart-palette.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/grid/ grid.tsx; ui:components/DataInsight/ CustomStatistic.tsx, EntitySummaryProgressBar.component.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:utils/ ChartUtils.tsx, DataInsightChartUtils.tsx, DataInsightPureUtils.ts; ui:utils/common/ layout.utils.ts
