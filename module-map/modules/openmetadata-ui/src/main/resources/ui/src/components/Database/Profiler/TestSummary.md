# openmetadata-ui/src/main/resources/ui/src/components/Database/Profiler/TestSummary

테스트 케이스 요약 패널과 결과 추이 그래프. TestSummary 와 TestSummaryGraph 가 실행 결과 상태 점과 차트 여백 상수를 사용해 그린다.

## TestSummary.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx
- 이 파일이 씀 (10): ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx; ui:components/common/DatePickerMenu/ DatePickerMenu.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ profiler.constant.ts; ui:rest/ testAPI.ts; ui:utils/ ToastUtils.ts, useRequiredParams.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestSummaryGraph.constants.ts
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx

## TestSummaryGraph.interface.ts
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestSummaryGraph.tsx
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/TestCaseFeed/ TestCaseFeed.tsx; ui:components/Database/Profiler/TestSummary/ TestSummary.tsx
- 이 파일이 씀 (14): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.constants.ts, TestSummaryGraph.interface.ts; ui:components/Database/Profiler/TestSummaryCustomTooltip/ TestSummaryCustomTooltip.component.tsx; ui:constants/ Color.constants.ts, TestSuite.constant.ts, constants.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCase.store.ts; ui:rest/ tasksAPI.ts; ui:utils/ ChartUtils.tsx; ui:utils/DataQuality/ TestSummaryGraphUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
