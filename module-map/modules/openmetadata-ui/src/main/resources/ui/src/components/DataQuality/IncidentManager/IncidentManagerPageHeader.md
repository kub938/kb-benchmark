# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/IncidentManager/IncidentManagerPageHeader

테스트 케이스 상세 상단의 인시던트 헤더. 마지막 실행 배너(TestCaseLastRunBanner), 인시던트 정보와 useTestCaseIncidentHeader 훅이 있다.

## ExpandableBannerText.tsx
- 이 파일을 씀 (2): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentDetails.component.tsx, RunDescription.component.tsx
- 이 파일이 씀 (2): ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx

## IncidentDetails.component.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.component.tsx
- 이 파일이 씀 (6): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Alert.tsx, ArrowUpRight.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ ExpandableBannerText.tsx, TestCaseLastRunBanner.interface.ts

## IncidentManagerPageHeader.component.tsx
- 이 파일을 씀 (2): ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx
- 이 파일이 씀 (16): ui-core:components/application/owner/ owner.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Link03.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentManagerPageHeader.interface.ts; ui:components/DataQuality/IncidentManager/Severity/ Severity.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseStatus/ TestCaseIncidentManagerStatus.component.tsx; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:enums/ entity.enum.ts; ui:utils/ DataAssetsHeader.utils.tsx, EntityNameUtils.ts, FqnUtils.ts, RouterUtils.ts

## IncidentManagerPageHeader.interface.ts
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentManagerPageHeader.component.tsx
- 이 파일이 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ useTestCaseIncidentHeader.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## LastRunBannerLayout.component.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.component.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.interface.ts

## LastRunTime.component.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.component.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.interface.ts, TestCaseLastRunBanner.utils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## ResultExpected.component.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.component.tsx
- 이 파일이 씀 (3): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.interface.ts

## RunDescription.component.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.component.tsx
- 이 파일이 씀 (2): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ ExpandableBannerText.tsx, TestCaseLastRunBanner.interface.ts

## TestCaseLastRunBanner.component.tsx
- 이 파일을 씀 (2): ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx
- 이 파일이 씀 (9): ui-core:components/foundations/ typography.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentDetails.component.tsx, LastRunBannerLayout.component.tsx, LastRunTime.component.tsx, ResultExpected.component.tsx, RunDescription.component.tsx, TestCaseLastRunBanner.constants.ts, TestCaseLastRunBanner.interface.ts, TestCaseLastRunBanner.utils.ts
- 쓰는 스키마 (1): schema:tests/ testCaseResolutionStatus.json

## TestCaseLastRunBanner.constants.ts
- 이 파일을 씀 (6): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.component.tsx, TestCaseLastRunBanner.interface.ts, TestCaseLastRunBanner.utils.ts; ui:components/DataQuality/IncidentManager/RunDetailsCard/ RunDetailsCard.tsx; ui:components/Database/Profiler/TestSummary/ TestSummaryStatusKey.tsx; ui:utils/entity/hover-card/ qualityHoverCard.configs.ts
- 이 파일이 씀 (6): ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Check.tsx, Clock.tsx, Minus.tsx, SlashCircle01.tsx, XClose.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestCaseLastRunBanner.interface.ts
- 이 파일을 씀 (7): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentDetails.component.tsx, LastRunBannerLayout.component.tsx, LastRunTime.component.tsx, ResultExpected.component.tsx, RunDescription.component.tsx, TestCaseLastRunBanner.component.tsx, TestCaseLastRunBanner.utils.ts
- 이 파일이 씀 (2): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.constants.ts, useTestCaseIncidentHeader.ts
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:tests/ testCase.json

## TestCaseLastRunBanner.utils.ts
- 이 파일을 씀 (2): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ LastRunTime.component.tsx, TestCaseLastRunBanner.component.tsx
- 이 파일이 씀 (10): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.constants.ts, TestCaseLastRunBanner.interface.ts, useTestCaseIncidentHeader.ts; ui:components/DataQuality/IncidentManager/RunDetailsCard/ RunDetailsCard.utils.ts; ui:components/Database/Profiler/TestSummary/ TestSummary.constants.ts, TestSummary.utils.ts; ui:utils/ FeedUtilsPure.ts, FqnUtils.ts; ui:utils/DataQuality/ TestSummaryGraphUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## useTestCaseIncidentHeader.ts
- 이 파일을 씀 (5): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentManagerPageHeader.interface.ts, TestCaseLastRunBanner.interface.ts, TestCaseLastRunBanner.utils.ts; ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx
- 이 파일이 씀 (21): ui:components/ActivityFeed/ActivityFeedProvider/ useFeedActions.ts; ui:components/discovery/personal-space/InboxPage/ useTaskAboutEntity.ts; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ useEntityRules.ts, useIncidentHistory.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCase.store.ts; ui:rest/ incidentManagerAPI.ts, tasksAPI.ts, testAPI.ts; ui:utils/ EntityPureUtils.ts, EntityVersionUtilsPure.ts, FeedUtilsPure.ts, ObservabilityRouterClassBase.ts, PermissionDerivation.ts, PermissionsUtils.ts, TaskListPureUtils.ts, TaskNavigationUtils.ts, ToastUtils.ts, useRequiredParams.ts
- 쓰는 스키마 (3): schema:entity/policies/ policy.json; schema:tests/ testCase.json, testCaseResolutionStatus.json
