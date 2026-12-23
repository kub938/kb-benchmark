# openmetadata-ui/src/main/resources/ui/src/components/Database/Profiler/TestSummary

테스트 케이스 요약 패널(TestSummary). 실행 이력 그래프 TestSummaryGraph, 실행 목록, 상태 범례, 기대값 대비 결과 문구를 보여 주고 선택한 실행을 URL 에 둔다.

## TestSummary.constants.ts
- 이 파일을 씀 (6): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.utils.ts; ui:components/DataQuality/IncidentManager/RunDetailsCard/ RunDetailsCard.tsx, RunDetailsCard.utils.ts; ui:components/Database/Profiler/TestSummary/ TestSummary.utils.ts; ui:components/Database/Profiler/TestSummary/RunSummaryTiles/ RunSummaryTiles.tsx; ui:utils/entity/hover-card/ qualityHoverCard.configs.ts

## TestSummary.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx
- 이 파일이 씀 (21): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ AlertCircle.tsx, LineChartUp01.tsx; ui:components/DataQuality/IncidentManager/RunDetailsCard/ RunDetailsCard.tsx; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/Database/Profiler/TestSummary/ TestSummary.utils.ts, TestSummaryGraph.tsx, useSelectedRunInUrl.ts; ui:components/Database/Profiler/TestSummary/RunSummaryTiles/ RunSummaryTiles.tsx; ui:components/common/DateRangeFilter/ DateRangeFilter.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ profiler.constant.ts; ui:rest/ testAPI.ts; ui:utils/ ToastUtils.ts, useRequiredParams.ts; ui:utils/date-time/ DateTimeUtils.ts, calendarDate.utils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestSummary.utils.ts
- 이 파일을 씀 (5): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.utils.ts; ui:components/DataQuality/IncidentManager/RunDetailsCard/ RunDetailsCard.tsx, RunDetailsCard.utils.ts; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.utils.ts; ui:components/Database/Profiler/TestSummary/ TestSummary.tsx
- 이 파일이 씀 (3): ui:components/Database/Profiler/TestSummary/ TestSummary.constants.ts; ui:utils/ EntityPureUtils.ts; ui:utils/DataQuality/ TestSummaryGraphUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestSummaryGraph.constants.ts
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx

## TestSummaryGraph.interface.ts
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestSummaryGraph.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummary.tsx
- 이 파일이 씀 (19): ui-core:charts/ composed-chart.tsx, types.ts, use-chart-palette.ts; ui-core:charts/options/ common.ts; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ NoFilterFunnel.tsx; ui:components/DataQuality/IncidentManager/ useTestCase.store.ts; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.constants.ts, TestSummaryGraph.interface.ts, TestSummaryRunList.tsx, TestSummaryStatusKey.tsx; ui:components/Database/Profiler/TestSummaryCustomTooltip/ TestSummaryCustomTooltip.component.tsx; ui:components/common/EmptyPlaceholder/ NoFilteredResultsPlaceholder.tsx; ui:constants/ TestSuite.constant.ts; ui:rest/ tasksAPI.ts; ui:utils/DataQuality/ TestSummaryGraphUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestSummaryRunList.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx
- 이 파일이 씀 (2): ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:utils/DataQuality/ TestSummaryGraphUtils.ts

## TestSummaryStatusKey.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx
- 이 파일이 씀 (4): ui-core:charts/ palette.ts, use-chart-palette.ts; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.constants.ts; ui:utils/DataQuality/ TestSummaryGraphUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## useSelectedRunInUrl.ts
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummary.tsx
- 이 파일이 씀 (2): ui:components/DataQuality/IncidentManager/ useTestCase.store.ts; ui:utils/DataQuality/ TestSummaryGraphUtils.ts
