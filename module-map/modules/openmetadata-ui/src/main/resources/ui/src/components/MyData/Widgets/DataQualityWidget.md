# openmetadata-ui/src/main/resources/ui/src/components/MyData/Widgets/DataQualityWidget

데이터 품질 위젯(DataQualityWidget). 테스트를 테이블별로 묶고(groupTestsByTable) 실패한 테스트와 인시던트 상태를 행으로 보여 준다.

## DataQualityTestRows.constants.ts
- 이 파일을 씀 (1): ui:components/MyData/Widgets/DataQualityWidget/ DataQualityTestRows.tsx
- 이 파일이 씀 (3): ui-core:icons/ Check.tsx, SlashCircle01.tsx, XClose.tsx
- 쓰는 스키마 (2): schema:tests/ testCase.json, testCaseResolutionStatus.json

## DataQualityTestRows.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/DataQualityWidget/ DataQualityWidget.tsx
- 이 파일이 씀 (13): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Database01.tsx; ui:components/MyData/Widgets/DataQualityWidget/ DataQualityTestRows.constants.ts, DataQualityTestRows.utils.ts; ui:enums/ TestSuite.enum.ts, entity.enum.ts; ui:utils/ FeedUtilsPure.ts, ObservabilityRouterClassBase.ts, RouterUtils.ts, dataQualityFilters.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## DataQualityTestRows.utils.ts
- 이 파일을 씀 (2): ui:components/MyData/Widgets/DataQualityWidget/ DataQualityTestRows.tsx, DataQualityWidget.tsx
- 이 파일이 씀 (1): ui:utils/ FeedUtilsPure.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## DataQualityWidget.tsx
- 이 파일을 씀 (1): ui:utils/ CustomizeMyDataPageWidgetUtils.tsx
- 이 파일이 씀 (15): ui-core:components/foundations/ typography.tsx; ui-core:icons/ Calendar.tsx, DataQuality.tsx, ShieldTick.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ FilterButton.tsx, TestStatusBar.tsx, TopicCard.tsx, topics.types.ts; ui:components/MyData/Widgets/DataQualityWidget/ DataQualityTestRows.tsx, DataQualityTestRows.utils.ts; ui:hooks/ useApplicationStore.ts, useDataQualitySummary.ts; ui:interface/ customization.interface.ts; ui:utils/ ObservabilityRouterClassBase.ts, dataQualityFilters.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json
