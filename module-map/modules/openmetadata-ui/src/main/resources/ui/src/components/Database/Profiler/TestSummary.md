# openmetadata-ui/src/main/resources/ui/src/components/Database/Profiler/TestSummary

테스트 케이스 결과 이력 차트 TestSummary. TestSummaryGraph가 결과 값과 경계를 그리고 getResultHistoryCaption이 차트 설명 문구를 만든다.

## TestSummary.constants.ts
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummary.utils.ts

## TestSummary.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx
- 이 파일이 씀 (15): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/Database/Profiler/TestSummary/ TestSummary.utils.ts, TestSummaryGraph.tsx; ui:components/Database/Profiler/TestSummary/RunSummaryTiles/ RunSummaryTiles.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/observability/DataQuality/Dashboard/ DqDateRangeFilter.tsx, calendarDate.utils.ts; ui:constants/ profiler.constant.ts; ui:rest/ testAPI.ts; ui:utils/ ToastUtils.ts, useRequiredParams.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestSummary.utils.ts
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummary.tsx
- 이 파일이 씀 (3): ui:components/Database/Profiler/TestSummary/ TestSummary.constants.ts; ui:utils/ EntityPureUtils.ts; ui:utils/DataQuality/ TestSummaryGraphUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestSummaryGraph.constants.ts
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx

## TestSummaryGraph.interface.ts
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestSummaryGraph.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummary.tsx
- 이 파일이 씀 (15): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.constants.ts, TestSummaryGraph.interface.ts, TestSummaryStatusKey.tsx; ui:components/Database/Profiler/TestSummaryCustomTooltip/ TestSummaryCustomTooltip.component.tsx; ui:constants/ Color.constants.ts, TestSuite.constant.ts, constants.ts; ui:hooks/ useChartColors.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCase.store.ts; ui:rest/ tasksAPI.ts; ui:utils/ ChartUtils.tsx; ui:utils/DataQuality/ TestSummaryGraphUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestSummaryStatusKey.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx
- 이 파일이 씀 (2): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.constants.ts; ui:utils/DataQuality/ TestSummaryGraphUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json
