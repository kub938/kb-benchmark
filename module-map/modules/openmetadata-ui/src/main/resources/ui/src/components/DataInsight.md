# openmetadata-ui/src/main/resources/ui/src/components/DataInsight

데이터 인사이트의 차트와 요약 컴포넌트 모음. KPIChart, DailyActiveUsersChart, TopViewEntities, TopActiveUsers, PageViewsByEntitiesChart 등을 포함한다.

## CustomStatistic.tsx
- 이 파일을 씀 (3): ui:components/DataInsight/ DailyActiveUsersChart.tsx, DataInsightProgressBar.tsx, TotalEntityInsightSummary.component.tsx

## DailyActiveUsersChart.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/AppAnalyticsTab/ AppAnalyticsTab.component.tsx
- 이 파일이 씀 (10): ui:components/DataInsight/ CustomStatistic.tsx, EmptyGraphPlaceholder.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:constants/ DataInsight.constants.ts; ui:hooks/insights/ useDataInsightChartColors.ts; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.ts; ui:utils/ DataInsightChartUtils.tsx, DataInsightPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json; schema:dataInsight/type/ dailyActiveUsers.json

## DataInsightChartCard.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/DataAssetsTab/ DataAssetsTab.component.tsx
- 이 파일이 씀 (19): ui:components/DataInsight/ DataInsightProgressBar.tsx, EmptyGraphPlaceholder.tsx, EntitySummaryProgressBar.component.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:constants/ DataInsight.constants.ts, explore.constants.ts; ui:enums/ DataInsight.enum.ts, search.enum.ts; ui:hooks/insights/ useDataInsightChartColors.ts; ui:pages/DataInsightPage/ DataInsightProvider.tsx; ui:rest/ DataInsightAPI.ts; ui:utils/ ChartUtils.tsx, ColorUtils.ts, DataInsightChartUtils.tsx, DataInsightPureUtils.ts, RouterUtils.ts, SearchClassBase.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:api/dataInsight/kpi/ createKpiRequest.json

## DataInsightProgressBar.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/ DataInsightChartCard.tsx
- 이 파일이 씀 (2): ui:components/DataInsight/ CustomStatistic.tsx; ui:hooks/insights/ useDataInsightChartColors.ts

## DataInsightSummary.tsx
- 이 파일을 씀 (1): ui:pages/DataInsightPage/DataInsightHeader/ DataInsightHeader.component.tsx
- 이 파일이 씀 (13): ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/common/SummaryCard/ SummaryCard.component.tsx; ui:constants/ DataInsight.constants.ts; ui:enums/ DataInsight.enum.ts; ui:interface/ data-insight.interface.ts; ui:pages/DataInsightPage/ DataInsightProvider.tsx; ui:rest/ DataInsightAPI.ts, teamsAPI.ts; ui:utils/ DataInsightPureUtils.ts, DataInsightUtils.tsx, EntityNameUtils.ts, ToastUtils.ts, useRequiredParams.ts
- 쓰는 스키마 (4): schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json; schema:dataInsight/type/ mostActiveUsers.json; schema:entity/teams/ team.json

## EmptyGraphPlaceholder.tsx
- 이 파일을 씀 (7): ui:components/DataInsight/ DailyActiveUsersChart.tsx, DataInsightChartCard.tsx, KPIChart.tsx, PageViewsByEntitiesChart.tsx, TopActiveUsers.tsx, TopViewEntities.tsx; ui:pages/DataInsightPage/ KPIList.tsx
- 이 파일이 씀 (5): ui-core:components/base/tooltip/ tooltip.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:constants/ docs.constants.ts; ui:enums/ common.enum.ts; ui:utils/i18next/ LocalUtil.tsx

## EntitySummaryProgressBar.component.tsx
- 이 파일을 씀 (2): ui:components/DataInsight/ DataInsightChartCard.tsx, TotalEntityInsightSummary.component.tsx
- 이 파일이 씀 (1): ui:constants/ constants.ts

## KPIChart.tsx
- 이 파일을 씀 (1): ui:pages/DataInsightPage/DataInsightHeader/ DataInsightHeader.component.tsx
- 이 파일이 씀 (15): ui:components/DataInsight/ EmptyGraphPlaceholder.tsx, KPILatestResultsV1.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:constants/ DataInsight.constants.ts, constants.ts; ui:enums/ common.enum.ts; ui:hooks/insights/ useDataInsightChartColors.ts; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.ts, KpiAPI.ts; ui:utils/ ChartUtils.tsx, DataInsightChartUtils.tsx, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:dataInsight/kpi/ kpi.json

## KPILatestResultsV1.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/ KPIChart.tsx
- 이 파일이 씀 (4): ui:hooks/insights/ useDataInsightChartColors.ts; ui:interface/ data-insight.interface.ts; ui:utils/ DataInsightUtils.tsx; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:api/dataInsight/kpi/ createKpiRequest.json

## PageViewsByEntitiesChart.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/AppAnalyticsTab/ AppAnalyticsTab.component.tsx
- 이 파일이 씀 (12): ui:components/DataInsight/ EmptyGraphPlaceholder.tsx, TotalEntityInsightSummary.component.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:constants/ DataInsight.constants.ts, constants.ts; ui:hooks/insights/ useDataInsightChartColors.ts; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.ts; ui:utils/ ColorUtils.ts, DataInsightChartUtils.tsx, DataInsightPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json; schema:dataInsight/type/ pageViewsByEntities.json

## TopActiveUsers.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/AppAnalyticsTab/ AppAnalyticsTab.component.tsx
- 이 파일이 씀 (10): ui:components/DataInsight/ EmptyGraphPlaceholder.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.ts; ui:utils/ EntitySortUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json; schema:dataInsight/type/ mostActiveUsers.json

## TopViewEntities.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/AppAnalyticsTab/ AppAnalyticsTab.component.tsx
- 이 파일이 씀 (9): ui:components/DataInsight/ EmptyGraphPlaceholder.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.ts; ui:utils/ StringUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json; schema:dataInsight/type/ mostViewedEntities.json

## TotalEntityInsightSummary.component.tsx
- 이 파일을 씀 (1): ui:components/DataInsight/ PageViewsByEntitiesChart.tsx
- 이 파일이 씀 (6): ui:components/DataInsight/ CustomStatistic.tsx, EntitySummaryProgressBar.component.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:utils/ ChartUtils.tsx, ColorUtils.ts, DataInsightPureUtils.ts
