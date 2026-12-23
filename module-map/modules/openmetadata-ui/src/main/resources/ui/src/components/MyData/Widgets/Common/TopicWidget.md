# openmetadata-ui/src/main/resources/ui/src/components/MyData/Widgets/Common/TopicWidget

홈의 '따라잡을 토픽' 카드 위젯 공용 부품. TopicCard 와 헤더·푸터, 필터 칩, 소유자 표시, 플랫폼 상태 행, 스파크라인, KPI 진행 행, 활동 문장(ActivitySentence)을 제공한다.

## BucketServiceRow.constants.ts
- 이 파일을 씀 (1): ui:components/MyData/Widgets/Common/TopicWidget/ BucketServiceRow.tsx
- 이 파일이 씀 (1): ui:components/MyData/Widgets/PlatformHealthWidget/ useIngestionPipelineStats.ts

## BucketServiceRow.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/PlatformHealthWidget/ PlatformHealthWidget.tsx
- 이 파일이 씀 (9): ui-core:components/base/badges/ badges.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ BucketServiceRow.constants.ts, topicRowStyles.ts; ui:components/MyData/Widgets/PlatformHealthWidget/ useIngestionPipelineStats.ts; ui:utils/ DataAssetServiceUtils.tsx, ServiceIconUtils.ts, ServiceUtilClassBase.ts

## ConnectorBreakdown.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/DataEstateWidget/ DataEstateWidget.tsx
- 이 파일이 씀 (4): ui-core:charts/ palette.ts; ui-core:components/foundations/ typography.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ ShareBar.tsx; ui:hooks/ useDataEstate.ts

## CoverageStat.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/DataEstateWidget/ DataEstateWidget.tsx
- 이 파일이 씀 (2): ui-core:components/foundations/ typography.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ Sparkline.tsx

## FailingServiceRow.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/PlatformHealthWidget/ PlatformHealthWidget.tsx
- 이 파일이 씀 (9): ui-core:components/base/badges/ badges.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ topicRowStyles.ts; ui:components/MyData/Widgets/PlatformHealthWidget/ PlatformHealthWidget.utils.ts, useIngestionPipelineStats.ts; ui:utils/ ServiceIconUtils.ts, ServiceUtilClassBase.ts; ui:utils/date-time/ DateTimeUtils.ts

## FilterButton.tsx
- 이 파일을 씀 (5): ui:components/MyData/Widgets/DataEstateWidget/ DataEstateWidget.tsx; ui:components/MyData/Widgets/DataProductsOverviewWidget/ DataProductsOverviewWidget.tsx; ui:components/MyData/Widgets/DataQualityWidget/ DataQualityWidget.tsx; ui:components/MyData/Widgets/KpiProgressWidget/ KpiProgressWidget.tsx; ui:components/MyData/Widgets/TotalDataAssetsWidget/ TotalDataAssetsWidget.tsx
- 이 파일이 씀 (1): ui-core:/ index.ts

## KpiProgressRow.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/KpiProgressWidget/ KpiProgressWidget.tsx
- 이 파일이 씀 (5): ui-core:components/base/badges/ badges.tsx; ui-core:components/foundations/ typography.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ Sparkline.tsx; ui:hooks/ useKpiProgress.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:dataInsight/kpi/ kpi.json

## ShareBar.tsx
- 이 파일을 씀 (3): ui:components/MyData/Widgets/Common/TopicWidget/ ConnectorBreakdown.tsx, TestStatusBar.tsx; ui:components/MyData/Widgets/TotalDataAssetsWidget/ TotalDataAssetsWidget.tsx
- 이 파일이 씀 (2): ui-core:charts/ bar-chart.tsx, types.ts

## Sparkline.tsx
- 이 파일을 씀 (2): ui:components/MyData/Widgets/Common/TopicWidget/ CoverageStat.tsx, KpiProgressRow.tsx
- 이 파일이 씀 (3): ui-core:charts/ area-chart.tsx, types.ts; ui-core:colors/ defaultColors.ts

## TestStatusBar.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/DataQualityWidget/ DataQualityWidget.tsx
- 이 파일이 씀 (3): ui-core:colors/ defaultColors.ts; ui-core:components/foundations/ typography.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ ShareBar.tsx

## TopicCard.tsx
- 이 파일을 씀 (15): ui:components/MyData/Widgets/Common/TopicWidget/ TopicCardFooter.tsx, TopicCardHeader.tsx; ui:components/MyData/Widgets/ContextCenterWidget/ ContextCenterWidget.tsx; ui:components/MyData/Widgets/CuratedAssetsSummaryWidget/ CuratedAssetsSummaryWidget.tsx; ui:components/MyData/Widgets/DataEstateWidget/ DataEstateWidget.tsx; ui:components/MyData/Widgets/DataProductsOverviewWidget/ DataProductsOverviewWidget.tsx; ui:components/MyData/Widgets/DataQualityWidget/ DataQualityWidget.tsx; ui:components/MyData/Widgets/DomainsOverviewWidget/ DomainsOverviewWidget.tsx; ui:components/MyData/Widgets/KpiProgressWidget/ KpiProgressWidget.tsx; ui:components/MyData/Widgets/MyTasksWidget/ MyTasksWidget.tsx; ui:components/MyData/Widgets/PipelineStatusWidget/ PipelineStatusWidget.tsx; ui:components/MyData/Widgets/PlatformHealthWidget/ PlatformHealthWidget.tsx; ui:components/MyData/Widgets/TeamActivityWidget/ TeamActivityWidget.tsx; ui:components/MyData/Widgets/TotalDataAssetsWidget/ TotalDataAssetsWidget.tsx; ui:components/MyData/Widgets/YoursAndFollowedWidget/ YoursAndFollowedWidget.tsx
- 이 파일이 씀 (13): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ AlertCircle.tsx, Plus.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ TopicCardControls.tsx, TopicCardFooter.tsx, TopicCardHeader.tsx, TopicCollapseContext.tsx, topics.types.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx

## TopicCardControls.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/Common/TopicWidget/ TopicCard.tsx
- 이 파일이 씀 (5): ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ DotsGrid.tsx, Trash01.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ topics.types.ts

## TopicCardFooter.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/Common/TopicWidget/ TopicCard.tsx
- 이 파일이 씀 (4): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ TopicCard.tsx

## TopicCardHeader.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/Common/TopicWidget/ TopicCard.tsx
- 이 파일이 씀 (6): ui-core:components/base/badges/ badges.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ ChevronDown.tsx, ChevronUp.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ TopicCard.tsx

## TopicCollapseContext.tsx
- 이 파일을 씀 (3): ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx, useTopicsView.ts; ui:components/MyData/Widgets/Common/TopicWidget/ TopicCard.tsx

## TopicFilterChips.tsx
- 이 파일을 씀 (6): ui:components/MyData/Widgets/DataProductsOverviewWidget/ DataProductsOverviewWidget.tsx; ui:components/MyData/Widgets/DomainsOverviewWidget/ DomainsOverviewWidget.tsx; ui:components/MyData/Widgets/MyTasksWidget/ MyTasksWidget.tsx; ui:components/MyData/Widgets/PipelineStatusWidget/ PipelineStatusWidget.constants.ts, PipelineStatusWidget.tsx; ui:components/MyData/Widgets/YoursAndFollowedWidget/ YoursAndFollowedWidget.tsx
- 이 파일이 씀 (1): ui-core:components/base/button-group/ button-group.tsx

## TopicRowOwners.tsx
- 이 파일을 씀 (2): ui:components/MyData/Widgets/DataProductsOverviewWidget/ DataProductsOverviewWidget.tsx; ui:components/MyData/Widgets/DomainsOverviewWidget/ DomainsOverviewWidget.tsx
- 이 파일이 씀 (3): ui-core:components/application/owner/ owner.tsx; ui-core:components/foundations/ typography.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ topicRowStyles.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## TopicStatChips.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/PlatformHealthWidget/ PlatformHealthWidget.tsx
- 이 파일이 씀 (1): ui-core:components/base/buttons/ button.tsx

## TrackedAssetList.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/YoursAndFollowedWidget/ YoursAndFollowedWidget.tsx
- 이 파일이 씀 (5): ui-core:components/base/badges/ badges.tsx; ui-core:components/foundations/ typography.tsx; ui:hooks/ useOwnedAndFollowed.ts; ui:utils/ EntityUtilClassBase.ts, ServiceUtilClassBase.ts

## activityVerb.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/TeamActivityWidget/ TeamActivityWidget.tsx
- 이 파일이 씀 (1): ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/activity/ activityEvent.json

## topicRowStyles.ts
- 이 파일을 씀 (16): ui:components/MyData/Widgets/Common/TopicWidget/ BucketServiceRow.tsx, FailingServiceRow.tsx, TopicRowOwners.tsx; ui:components/MyData/Widgets/ContextCenterWidget/ ContextCenterWidget.tsx; ui:components/MyData/Widgets/DataEstateWidget/ DataEstateWidget.tsx; ui:components/MyData/Widgets/DataProductsOverviewWidget/ DataProductsOverviewWidget.tsx; ui:components/MyData/Widgets/DomainsOverviewWidget/ DomainsOverviewWidget.tsx; ui:components/MyData/Widgets/MyTasksWidget/ MyTaskRow.tsx, MyTasksWidget.constants.ts, MyTasksWidget.tsx; ui:components/MyData/Widgets/PipelineStatusWidget/ PipelineStatusRow.tsx, PipelineStatusWidget.constants.ts, PipelineStatusWidget.tsx; ui:components/MyData/Widgets/PlatformHealthWidget/ PlatformHealthWidget.tsx; ui:components/MyData/Widgets/TotalDataAssetsWidget/ TotalDataAssetsWidget.constants.ts; ui:components/MyData/Widgets/YoursAndFollowedWidget/ YoursAndFollowedWidget.tsx

## topics.types.ts
- 이 파일을 씀 (16): ui:components/MyData/Widgets/Common/TopicWidget/ TopicCard.tsx, TopicCardControls.tsx; ui:components/MyData/Widgets/ContextCenterWidget/ ContextCenterWidget.tsx; ui:components/MyData/Widgets/CuratedAssetsSummaryWidget/ CuratedAssetsSummaryWidget.tsx; ui:components/MyData/Widgets/DataEstateWidget/ DataEstateWidget.tsx; ui:components/MyData/Widgets/DataProductsOverviewWidget/ DataProductsOverviewWidget.tsx; ui:components/MyData/Widgets/DataQualityWidget/ DataQualityWidget.tsx; ui:components/MyData/Widgets/DomainsOverviewWidget/ DomainsOverviewWidget.tsx; ui:components/MyData/Widgets/KpiProgressWidget/ KpiProgressWidget.tsx; ui:components/MyData/Widgets/MyTasksWidget/ MyTasksWidget.tsx, useMyTasksHeadline.ts; ui:components/MyData/Widgets/PipelineStatusWidget/ PipelineStatusWidget.tsx; ui:components/MyData/Widgets/PlatformHealthWidget/ PlatformHealthWidget.tsx; ui:components/MyData/Widgets/TeamActivityWidget/ TeamActivityWidget.tsx; ui:components/MyData/Widgets/TotalDataAssetsWidget/ TotalDataAssetsWidget.tsx; ui:components/MyData/Widgets/YoursAndFollowedWidget/ YoursAndFollowedWidget.tsx
- 이 파일이 씀 (3): ui-core:components/base/badges/ badge-types.ts; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons-static/ types.ts
