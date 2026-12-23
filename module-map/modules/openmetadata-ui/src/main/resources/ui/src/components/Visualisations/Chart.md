# openmetadata-ui/src/main/resources/ui/src/components/Visualisations/Chart

데이터 프로파일링과 품질 화면에서 쓰는 차트 모음. CustomAreaChart, CustomBarChart, CustomPieChart, DataDistributionHistogram, CardinalityDistributionChart 등이 있다.

## CardinalityDistributionChart.component.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TableProfiler/ SingleColumnProfile.tsx
- 이 파일이 씀 (6): ui-core:components/base/badges/ badges.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:constants/ Color.constants.ts, constants.ts; ui:utils/ ChartUtils.tsx; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## Chart.interface.ts
- 이 파일을 씀 (13): ui:components/DataQuality/ DataQuality.interface.ts; ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget/ DataAssetsCoveragePieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget/ EntityHealthStatusPieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/IncidentTimeChartWidget/ IncidentTimeChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/IncidentTypeAreaChartWidget/ IncidentTypeAreaChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusAreaChartWidget/ TestCaseStatusAreaChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget/ TestCaseStatusPieChartWidget.component.tsx; ui:components/Visualisations/Chart/ CustomAreaChart.component.tsx, CustomBarChart.tsx, CustomPieChart.component.tsx, DataDistributionHistogram.component.tsx, OperationDateBarChart.tsx; ui:constants/ Chart.constants.ts
- 이 파일이 씀 (1): ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## CustomAreaChart.component.tsx
- 이 파일을 씀 (3): ui:components/DataQuality/ChartWidgets/IncidentTimeChartWidget/ IncidentTimeChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/IncidentTypeAreaChartWidget/ IncidentTypeAreaChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusAreaChartWidget/ TestCaseStatusAreaChartWidget.component.tsx
- 이 파일이 씀 (3): ui:components/Visualisations/Chart/ Chart.interface.ts; ui:constants/ Color.constants.ts; ui:utils/date-time/ DateTimeUtils.ts

## CustomBarChart.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TableProfiler/TableProfilerChart/ TableProfilerChart.tsx
- 이 파일이 씀 (8): ui:components/Visualisations/Chart/ Chart.interface.ts; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:constants/ Color.constants.ts, constants.ts, profiler.constant.ts; ui:utils/ ChartUtils.tsx; ui:utils/DataQuality/ CustomDQTooltip.component.tsx; ui:utils/date-time/ DateTimeUtils.ts

## CustomPieChart.component.tsx
- 이 파일을 씀 (3): ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget/ DataAssetsCoveragePieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget/ EntityHealthStatusPieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget/ TestCaseStatusPieChartWidget.component.tsx
- 이 파일이 씀 (5): ui:components/Visualisations/Chart/ Chart.interface.ts; ui:constants/ Chart.constants.ts, Color.constants.ts, constants.ts; ui:utils/ NumberUtils.ts

## DataDistributionHistogram.component.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TableProfiler/ SingleColumnProfile.tsx
- 이 파일이 씀 (9): ui-core:components/base/badges/ badges.tsx; ui:components/Visualisations/Chart/ Chart.interface.ts; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:constants/ Color.constants.ts, constants.ts, profiler.constant.ts; ui:utils/ ChartUtils.tsx; ui:utils/DataQuality/ CustomDQTooltip.component.tsx; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## OperationDateBarChart.tsx
- 이 파일이 씀 (7): ui:components/Visualisations/Chart/ Chart.interface.ts; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:constants/ constants.ts, profiler.constant.ts; ui:utils/ ChartUtils.tsx, DataInsightChartUtils.tsx; ui:utils/date-time/ DateTimeUtils.ts
