# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/IncidentManager/IncidentManagerPageHeader

테스트 케이스 상세 상단의 인시던트 헤더. 마지막 실행 배너(TestCaseLastRunBanner), 인시던트 정보와 useTestCaseIncidentHeader 훅이 있다.

## ExpandableBannerText.tsx
- 이 파일을 씀 (2): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentDetails.component.tsx, RunDescription.component.tsx
- 이 파일이 씀 (1): ui-core:components/base/buttons/ button.tsx

## IncidentDetails.component.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.component.tsx
- 이 파일이 씀 (4): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ ExpandableBannerText.tsx, TestCaseLastRunBanner.interface.ts

## IncidentManagerPageHeader.component.tsx
- 이 파일을 씀 (2): ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx
- 이 파일이 씀 (15): ui-core:components/application/owner/ owner.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentManagerPageHeader.interface.ts; ui:components/DataQuality/IncidentManager/Severity/ Severity.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseStatus/ TestCaseIncidentManagerStatus.component.tsx; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:enums/ entity.enum.ts; ui:utils/ DataAssetsHeader.utils.tsx, EntityNameUtils.ts, FqnUtils.ts, RouterUtils.ts

## IncidentManagerPageHeader.interface.ts
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentManagerPageHeader.component.tsx
- 이 파일이 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ useTestCaseIncidentHeader.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## LastRunBannerLayout.component.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.component.tsx
- 이 파일이 씀 (2): ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.interface.ts

## LastRunTime.component.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.component.tsx
- 이 파일이 씀 (3): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.interface.ts, TestCaseLastRunBanner.utils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## ResultExpected.component.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.component.tsx
- 이 파일이 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.interface.ts

## RunDescription.component.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.component.tsx
- 이 파일이 씀 (2): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ ExpandableBannerText.tsx, TestCaseLastRunBanner.interface.ts

## TestCaseLastRunBanner.component.tsx
- 이 파일을 씀 (2): ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx
- 이 파일이 씀 (9): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentDetails.component.tsx, LastRunBannerLayout.component.tsx, LastRunTime.component.tsx, ResultExpected.component.tsx, RunDescription.component.tsx, TestCaseLastRunBanner.constants.ts, TestCaseLastRunBanner.interface.ts, TestCaseLastRunBanner.utils.ts; ui:constants/ Task.constant.ts
- 쓰는 스키마 (1): schema:tests/ testCaseResolutionStatus.json

## TestCaseLastRunBanner.constants.ts
- 이 파일을 씀 (4): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.component.tsx, TestCaseLastRunBanner.interface.ts, TestCaseLastRunBanner.utils.ts; ui:components/Database/Profiler/TestSummary/ TestSummaryStatusKey.tsx
- 이 파일이 씀 (1): ui-core:components/base/buttons/ button.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestCaseLastRunBanner.interface.ts
- 이 파일을 씀 (7): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentDetails.component.tsx, LastRunBannerLayout.component.tsx, LastRunTime.component.tsx, ResultExpected.component.tsx, RunDescription.component.tsx, TestCaseLastRunBanner.component.tsx, TestCaseLastRunBanner.utils.ts
- 이 파일이 씀 (2): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.constants.ts, useTestCaseIncidentHeader.ts
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:tests/ testCase.json

## TestCaseLastRunBanner.utils.ts
- 이 파일을 씀 (2): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ LastRunTime.component.tsx, TestCaseLastRunBanner.component.tsx
- 이 파일이 씀 (5): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.constants.ts, TestCaseLastRunBanner.interface.ts, useTestCaseIncidentHeader.ts; ui:utils/ FqnUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## useTestCaseIncidentHeader.ts
- 이 파일을 씀 (5): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentManagerPageHeader.interface.ts, TestCaseLastRunBanner.interface.ts, TestCaseLastRunBanner.utils.ts; ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx
- 이 파일이 씀 (16): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useEntityRules.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCase.store.ts; ui:rest/ incidentManagerAPI.ts, tasksAPI.ts, testAPI.ts; ui:utils/ EntityPureUtils.ts, EntityVersionUtilsPure.ts, FeedUtilsPure.ts, ObservabilityRouterClassBase.ts, PermissionDerivation.ts, PermissionsUtils.ts, TaskNavigationUtils.ts, ToastUtils.ts, useRequiredParams.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json, testCaseResolutionStatus.json
