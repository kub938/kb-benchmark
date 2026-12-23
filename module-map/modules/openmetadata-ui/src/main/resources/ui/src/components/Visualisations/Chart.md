# openmetadata-ui/src/main/resources/ui/src/components/Visualisations/Chart

데이터 프로파일러와 데이터 인사이트에서 쓰는 차트 컴포넌트. CustomAreaChart, CustomBarChart, CustomPieChart, DataDistributionHistogram, CardinalityDistributionChart 를 담는다.

## CardinalityDistributionChart.component.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TableProfiler/ SingleColumnProfile.tsx
- 이 파일이 씀 (9): ui-core:charts/ bar-chart.tsx, tooltip-render.tsx, types.ts, use-chart-palette.ts; ui-core:components/base/badges/ badges.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/observability/profiler/ExecutionSource/ ExecutionSource.tsx; ui:utils/ ChartUtils.tsx; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## Chart.interface.ts
- 이 파일을 씀 (10): ui:components/DataQuality/ DataQuality.interface.ts; ui:components/DataQuality/ChartWidgets/ ChartWidgets.constants.ts; ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget/ DataAssetsCoveragePieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget/ EntityHealthStatusPieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/IncidentTimeChartWidget/ IncidentTimeChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget/ TestCaseStatusPieChartWidget.component.tsx; ui:components/Visualisations/Chart/ CustomAreaChart.component.tsx, CustomBarChart.tsx, CustomPieChart.component.tsx, DataDistributionHistogram.component.tsx
- 이 파일이 씀 (2): ui-core:charts/ types.ts; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## CustomAreaChart.component.tsx
- 이 파일을 씀 (3): ui:components/DataQuality/ChartWidgets/IncidentTimeChartWidget/ IncidentTimeChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/IncidentTypeAreaChartWidget/ IncidentTypeAreaChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusAreaChartWidget/ TestCaseStatusAreaChartWidget.component.tsx
- 이 파일이 씀 (6): ui-core:charts/ area-chart.tsx, tooltip-render.tsx, types.ts; ui-core:components/foundations/ typography.tsx; ui:components/Visualisations/Chart/ Chart.interface.ts; ui:utils/date-time/ DateTimeUtils.ts

## CustomBarChart.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TableProfiler/TableProfilerChart/ TableProfilerChart.tsx
- 이 파일이 씀 (10): ui-core:charts/ bar-chart.tsx, tooltip-render.tsx, types.ts; ui-core:components/base/box/ box.tsx; ui:components/Visualisations/Chart/ Chart.interface.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:constants/ profiler.constant.ts; ui:utils/ ChartUtils.tsx; ui:utils/DataQuality/ CustomDQTooltip.component.tsx; ui:utils/date-time/ DateTimeUtils.ts

## CustomPieChart.component.tsx
- 이 파일을 씀 (3): ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget/ DataAssetsCoveragePieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget/ EntityHealthStatusPieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget/ TestCaseStatusPieChartWidget.component.tsx
- 이 파일이 씀 (8): ui-core:charts/ palette.ts, pie-chart.tsx, types.ts, use-chart-palette.ts; ui-core:components/foundations/ typography.tsx; ui:components/Visualisations/Chart/ Chart.interface.ts; ui:constants/ Chart.constants.ts; ui:utils/ NumberUtils.ts

## DataDistributionHistogram.component.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TableProfiler/ SingleColumnProfile.tsx
- 이 파일이 씀 (11): ui-core:charts/ bar-chart.tsx, tooltip-render.tsx, types.ts; ui-core:components/base/badges/ badges.tsx; ui:components/Visualisations/Chart/ Chart.interface.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/observability/profiler/ExecutionSource/ ExecutionSource.tsx; ui:constants/ profiler.constant.ts; ui:utils/ ChartUtils.tsx; ui:utils/DataQuality/ CustomDQTooltip.component.tsx; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json
