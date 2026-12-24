# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/IncidentManager/RunDetailsCard

테스트 케이스 인시던트 화면의 실행 상세 카드(RunDetailsCard). getRunDetails 와 formatExpectation 으로 기대값과 실제값, 비교 막대, 실행 시간, 상태별 스타일을 보여 준다.

## RunDetailsCard.constants.ts
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/RunDetailsCard/ RunDetailsCard.tsx
- 이 파일이 씀 (3): ui-core:icons/ Alert.tsx, CheckCircle.tsx, Clock.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## RunDetailsCard.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TestSummary/ TestSummary.tsx
- 이 파일이 씀 (20): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Clock.tsx; ui:components/DataQuality/IncidentManager/ useTestCase.store.ts; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.constants.ts; ui:components/DataQuality/IncidentManager/RunDetailsCard/ RunDetailsCard.constants.ts, RunDetailsCard.utils.ts; ui:components/DataQuality/IncidentManager/RunExecutionError/ RunExecutionError.tsx; ui:components/Database/Profiler/TestSummary/ TestSummary.constants.ts, TestSummary.utils.ts; ui:components/observability/profiler/ExecutionSource/ ExecutionSource.tsx; ui:rest/queries/ tableQuery.ts; ui:utils/ FeedUtilsPure.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/observability/data-quality/ testCaseThreshold.utils.ts, testCaseThresholdSentence.utils.ts
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:tests/ testCase.json

## RunDetailsCard.utils.ts
- 이 파일을 씀 (3): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.utils.ts; ui:components/DataQuality/IncidentManager/RunDetailsCard/ RunDetailsCard.tsx; ui:utils/entity/hover-card/ qualityHoverCard.configs.ts
- 이 파일이 씀 (3): ui:components/Database/Profiler/TestSummary/ TestSummary.constants.ts, TestSummary.utils.ts; ui:utils/DataQuality/ TestSummaryGraphUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json
