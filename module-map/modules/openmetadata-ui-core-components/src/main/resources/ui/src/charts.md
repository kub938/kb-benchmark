# openmetadata-ui-core-components/src/main/resources/ui/src/charts

ECharts 기반 차트 컴포넌트. LineChart, AreaChart, BarChart, PieChart, ComposedChart, GeoMapChart와 테마, 팔레트, 툴팁, 포인트 탐색 훅을 제공한다.

## area-chart.tsx
- 이 파일을 씀 (5): ui-core:charts/ index.ts; ui:components/Database/Profiler/ProfilerDetailsCard/ ProfilerDetailsCard.tsx; ui:components/Database/Profiler/TableProfiler/CustomMetricGraphs/ CustomMetricGraphs.component.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ Sparkline.tsx; ui:components/Visualisations/Chart/ CustomAreaChart.component.tsx
- 이 파일이 씀 (3): ui-core:charts/ cartesian-chart-base.tsx, props.ts; ui-core:charts/options/ cartesian.ts

## bar-chart.tsx
- 이 파일을 씀 (6): ui-core:charts/ index.ts; ui:components/DataContract/ContractExecutionChart/ ContractExecutionChart.component.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ ShareBar.tsx; ui:components/Visualisations/Chart/ CardinalityDistributionChart.component.tsx, CustomBarChart.tsx, DataDistributionHistogram.component.tsx
- 이 파일이 씀 (3): ui-core:charts/ cartesian-chart-base.tsx, props.ts; ui-core:charts/options/ cartesian.ts

## cartesian-chart-base.tsx
- 이 파일을 씀 (4): ui-core:charts/ area-chart.tsx, bar-chart.tsx, composed-chart.tsx, line-chart.tsx
- 이 파일이 씀 (6): ui-core:charts/ echart.tsx, point-pixel.ts, props.ts, tooltip-render.tsx, types.ts, use-point-navigation.ts

## composed-chart.tsx
- 이 파일을 씀 (2): ui-core:charts/ index.ts; ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx
- 이 파일이 씀 (3): ui-core:charts/ cartesian-chart-base.tsx, props.ts; ui-core:charts/options/ cartesian.ts

## echart.tsx
- 이 파일을 씀 (4): ui-core:charts/ cartesian-chart-base.tsx, geo-map-chart.tsx, index.ts, pie-chart.tsx
- 이 파일이 씀 (10): ui-core:charts/ register.ts, theme.ts, tooltip-events.ts, types.ts, use-is-dark-mode.ts; ui-core:charts/options/ common.ts, merge.ts; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:utils/ cx.ts

## format.ts
- 이 파일을 씀 (2): ui-core:charts/ index.ts; ui-core:charts/options/ common.ts

## geo-map-chart.tsx
- 이 파일을 씀 (1): ui-core:charts/ index.ts
- 이 파일이 씀 (5): ui-core:charts/ echart.tsx, props.ts, register.ts, types.ts; ui-core:charts/options/ geo.ts

## index.ts
- 이 파일을 씀 (1): ui-core:stories/ Charts.stories.tsx
- 이 파일이 씀 (22): ui-core:charts/ area-chart.tsx, bar-chart.tsx, composed-chart.tsx, echart.tsx, format.ts, geo-map-chart.tsx, line-chart.tsx, palette.ts, pie-chart.tsx, props.ts, register.ts, theme.ts, tooltip-events.ts, tooltip-render.tsx, types.ts, use-chart-palette.ts, use-is-dark-mode.ts; ui-core:charts/options/ cartesian.ts, common.ts, geo.ts, merge.ts, pie.ts

## line-chart.tsx
- 이 파일을 씀 (6): ui-core:charts/ index.ts; ui:components/DataInsight/ DailyActiveUsersChart.tsx, DataInsightChartCard.tsx, KPIChart.tsx, PageViewsByEntitiesChart.tsx; ui:components/Database/Profiler/ProfilerDetailsCard/ ProfilerDetailsCard.tsx
- 이 파일이 씀 (3): ui-core:charts/ cartesian-chart-base.tsx, props.ts; ui-core:charts/options/ cartesian.ts

## palette.ts
- 이 파일을 씀 (16): ui-core:charts/ index.ts, theme.ts; ui-core:charts/options/ cartesian.ts, pie.ts; ui:components/DataContract/ContractExecutionChart/ ContractExecutionChart.component.tsx; ui:components/DataInsight/ KPIChart.tsx, KPILatestResultsV1.tsx; ui:components/DataQuality/SummaryPannel/SummaryPieChartCard/ SummaryPieChartCard.component.tsx; ui:components/Database/Profiler/ProfilerLatestValue/ ProfilerLatestValue.tsx; ui:components/Database/Profiler/TableProfiler/ SingleColumnProfile.tsx; ui:components/Database/Profiler/TestSummary/ TestSummaryStatusKey.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ ConnectorBreakdown.tsx; ui:components/MyData/Widgets/TotalDataAssetsWidget/ TotalDataAssetsWidget.tsx; ui:components/Visualisations/Chart/ CustomPieChart.component.tsx; ui:components/observability/DataQuality/ DqSummaryPanel.tsx; ui:utils/ DataInsightChartUtils.tsx
- 이 파일이 씀 (1): ui-core:charts/ types.ts

## pie-chart.tsx
- 이 파일을 씀 (4): ui-core:charts/ index.ts; ui:components/DataQuality/SummaryPannel/ SummaryDonut.component.tsx; ui:components/Database/Profiler/TableProfiler/ SingleColumnProfile.tsx; ui:components/Visualisations/Chart/ CustomPieChart.component.tsx
- 이 파일이 씀 (5): ui-core:charts/ echart.tsx, props.ts, tooltip-render.tsx, types.ts; ui-core:charts/options/ pie.ts

## point-pixel.ts
- 이 파일을 씀 (2): ui-core:charts/ cartesian-chart-base.tsx, use-point-navigation.ts
- 이 파일이 씀 (1): ui-core:charts/ types.ts

## props.ts
- 이 파일을 씀 (8): ui-core:charts/ area-chart.tsx, bar-chart.tsx, cartesian-chart-base.tsx, composed-chart.tsx, geo-map-chart.tsx, index.ts, line-chart.tsx, pie-chart.tsx
- 이 파일이 씀 (2): ui-core:charts/ tooltip-render.tsx, types.ts

## register.ts
- 이 파일을 씀 (3): ui-core:charts/ echart.tsx, geo-map-chart.tsx, index.ts
- 이 파일이 씀 (1): ui-core:charts/ types.ts

## theme.ts
- 이 파일을 씀 (3): ui-core:charts/ echart.tsx, index.ts, use-chart-palette.ts
- 이 파일이 씀 (2): ui-core:charts/ palette.ts, types.ts

## tooltip-events.ts
- 이 파일을 씀 (4): ui-core:/ index.ts; ui-core:charts/ echart.tsx, index.ts; ui:components/platform/ai-shell/KeepAliveRoutes/ KeepAliveRoutes.tsx

## tooltip-render.tsx
- 이 파일을 씀 (12): ui-core:charts/ cartesian-chart-base.tsx, index.ts, pie-chart.tsx, props.ts; ui:components/DataContract/ContractExecutionChart/ ContractExecutionChart.component.tsx; ui:components/Database/Profiler/ProfilerDetailsCard/ ProfilerDetailsCard.tsx; ui:components/Database/Profiler/TableProfiler/CustomMetricGraphs/ CustomMetricGraphs.component.tsx; ui:components/Visualisations/Chart/ CardinalityDistributionChart.component.tsx, CustomAreaChart.component.tsx, CustomBarChart.tsx, DataDistributionHistogram.component.tsx; ui:utils/ DataInsightChartUtils.tsx
- 이 파일이 씀 (3): ui-core:charts/ types.ts; ui-core:charts/options/ cartesian.ts, pie.ts

## types.ts
- 이 파일을 씀 (40): ui-core:charts/ cartesian-chart-base.tsx, echart.tsx, geo-map-chart.tsx, index.ts, palette.ts, pie-chart.tsx, point-pixel.ts, props.ts, register.ts, theme.ts, tooltip-render.tsx, use-chart-palette.ts, use-point-navigation.ts; ui-core:charts/options/ cartesian.ts, common.ts, geo.ts, pie.ts; ui:components/DataContract/ContractExecutionChart/ ContractExecutionChart.component.tsx; ui:components/DataInsight/ KPIChart.tsx; ui:components/DataQuality/ChartWidgets/ ChartWidgets.constants.ts; ui:components/DataQuality/SummaryPannel/ PieChartSummaryPanel.component.tsx, SummaryPanel.interface.ts; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/Database/Profiler/ProfilerDetailsCard/ ProfilerDetailsCard.tsx; ui:components/Database/Profiler/TableProfiler/ SingleColumnProfile.tsx; ui:components/Database/Profiler/TableProfiler/CustomMetricGraphs/ CustomMetricGraphs.component.tsx; ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ ShareBar.tsx, Sparkline.tsx; ui:components/Visualisations/Chart/ CardinalityDistributionChart.component.tsx, Chart.interface.ts, CustomAreaChart.component.tsx, CustomBarChart.tsx, CustomPieChart.component.tsx, DataDistributionHistogram.component.tsx; ui:components/observability/DataQuality/ DqSummaryPanel.constants.ts; ui:constants/ DataContract.constants.ts; ui:utils/ DataInsightChartUtils.tsx; ui:utils/DataQuality/ CustomDQTooltip.component.tsx, TestSummaryGraphUtils.ts

## use-chart-palette.ts
- 이 파일을 씀 (15): ui-core:charts/ index.ts; ui:components/DataContract/ContractExecutionChart/ ContractExecutionChart.component.tsx; ui:components/DataInsight/ DataInsightChartCard.tsx, KPIChart.tsx, KPILatestResultsV1.tsx, PageViewsByEntitiesChart.tsx, TotalEntityInsightSummary.component.tsx; ui:components/DataQuality/SummaryPannel/SummaryPieChartCard/ SummaryPieChartCard.component.tsx; ui:components/Database/Profiler/ProfilerLatestValue/ ProfilerLatestValue.tsx; ui:components/Database/Profiler/TableProfiler/ SingleColumnProfile.tsx; ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx, TestSummaryStatusKey.tsx; ui:components/Visualisations/Chart/ CardinalityDistributionChart.component.tsx, CustomPieChart.component.tsx; ui:components/observability/DataQuality/ DqSummaryPanel.tsx
- 이 파일이 씀 (3): ui-core:charts/ theme.ts, types.ts, use-is-dark-mode.ts

## use-is-dark-mode.ts
- 이 파일을 씀 (3): ui-core:charts/ echart.tsx, index.ts, use-chart-palette.ts

## use-point-navigation.ts
- 이 파일을 씀 (1): ui-core:charts/ cartesian-chart-base.tsx
- 이 파일이 씀 (2): ui-core:charts/ point-pixel.ts, types.ts
