# openmetadata-ui/src/main/resources/ui/src/components/MyData/HomeLandingPage

홈 랜딩 페이지(HomeLandingPage). 헤더 색, 공지 레일과 긴급 공지 배너, 닫은 공지 기록 useDismissedAnnouncements, 주제 보기 모드, 스켈레톤을 둔다.

## AllAnnouncementsDialog.tsx
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ AnnouncementsRail.tsx
- 이 파일이 씀 (9): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Announcement02.tsx; ui:components/MyData/HomeLandingPage/ AnnouncementCard.tsx, announcementLifecycle.ts; ui:components/common/Loader/ Loader.tsx; ui:rest/ announcementsAPI.ts

## AnnouncementCard.tsx
- 이 파일을 씀 (2): ui:components/MyData/HomeLandingPage/ AllAnnouncementsDialog.tsx, AnnouncementsRail.tsx
- 이 파일이 씀 (14): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ dot-icon.tsx, typography.tsx; ui-core:icons/ XClose.tsx; ui:components/MyData/HomeLandingPage/ announcementLifecycle.ts; ui:components/common/UserChip/ UserChip.tsx; ui:rest/ announcementsAPI.ts; ui:utils/ AnnouncementsUtils.ts, FeedUtilsPure.ts, RichTextStringUtils.ts, SearchClassBase.ts; ui:utils/date-time/ DateTimeUtils.ts

## AnnouncementsRail.tsx
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx
- 이 파일이 씀 (10): ui-core:components/base/buttons/ button.tsx; ui:components/MyData/HomeLandingPage/ AllAnnouncementsDialog.tsx, AnnouncementCard.tsx, RailSectionHeader.tsx, useDismissedAnnouncements.ts; ui:components/platform/ai-shell/context/ useRouteActivation.ts; ui:hooks/ useApplicationStore.ts, useRailPager.ts; ui:rest/ announcementsAPI.ts; ui:utils/ queryCacheUtils.ts

## CriticalAnnouncementBanner.tsx
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ CriticalAnnouncements.tsx
- 이 파일이 씀 (9): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ XClose.tsx; ui:rest/ announcementsAPI.ts; ui:utils/ AnnouncementsUtils.ts, EntityNameUtils.ts, RichTextStringUtils.ts

## CriticalAnnouncements.constants.ts
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ CriticalAnnouncements.tsx

## CriticalAnnouncements.tsx
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx
- 이 파일이 씀 (9): ui:components/MyData/HomeLandingPage/ CriticalAnnouncementBanner.tsx, CriticalAnnouncements.constants.ts, RailPager.tsx, useDismissedAnnouncements.ts; ui:components/platform/ai-shell/context/ useRouteActivation.ts; ui:hooks/ useApplicationStore.ts, useRailPager.ts; ui:rest/ announcementsAPI.ts; ui:utils/ queryCacheUtils.ts
- 쓰는 스키마 (1): schema:entity/feed/ announcement.json

## HomeLandingPage.tsx
- 이 파일을 씀 (1): ui:pages/MyDataPage/ MyDataPage.component.tsx
- 이 파일이 씀 (20): ui-core:components/application/page-layout/ page-layout.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/MyData/HomeLandingPage/ AnnouncementsRail.tsx, CriticalAnnouncements.tsx, HomeLandingPageHeader.tsx, HomeLandingPageSkeleton.tsx, TopicsSectionHeader.tsx, landingPageHeaderColor.ts, useTopicsView.ts; ui:components/MyData/LandingPageWidgetRenderer/ LandingPageWidgetRenderer.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ TopicCollapseContext.tsx; ui:components/common/DeferredWidget/ DeferredWidget.component.tsx; ui:hooks/ useApplicationStore.ts, useGridLayoutDirection.ts; ui:interface/ customization.interface.ts; ui:rest/queries/ docStoreQuery.ts; ui:utils/ CustomizeMyDataPageClassBase.ts, CustomizeMyDataPageWidgetUtils.tsx, RouterUtils.ts; ui:utils/CustomizePage/ PersonaPage.utils.ts
- 쓰는 스키마 (2): schema:system/ui/ page.json; schema:type/ personaPreferences.json

## HomeLandingPageHeader.tsx
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx
- 이 파일이 씀 (5): ui-core:components/application/page-header/ page-header.tsx; ui:components/MyData/HomeLandingPage/ landingPageHeaderColor.ts; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:hooks/ useApplicationStore.ts; ui:utils/ EntityNameUtils.ts

## HomeLandingPageSkeleton.tsx
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx
- 이 파일이 씀 (4): ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui:utils/common/ layout.utils.ts

## RailPager.constants.ts
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ RailPager.tsx
- 이 파일이 씀 (1): ui:hooks/ useRailPager.ts

## RailPager.tsx
- 이 파일을 씀 (2): ui:components/MyData/HomeLandingPage/ CriticalAnnouncements.tsx, RailSectionHeader.tsx
- 이 파일이 씀 (5): ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ ChevronLeft.tsx, ChevronRight.tsx; ui:components/MyData/HomeLandingPage/ RailPager.constants.ts; ui:hooks/ useRailPager.ts

## RailSectionHeader.tsx
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ AnnouncementsRail.tsx
- 이 파일이 씀 (3): ui-core:components/base/badges/ badges.tsx; ui-core:components/foundations/ typography.tsx; ui:components/MyData/HomeLandingPage/ RailPager.tsx

## TopicsSectionHeader.tsx
- 이 파일을 씀 (2): ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx, useTopicsView.ts
- 이 파일이 씀 (7): ui-core:components/base/button-group/ button-group.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronSelectorVertical.tsx, Columns01.tsx, Rows03.tsx, Settings01.tsx

## announcementLifecycle.ts
- 이 파일을 씀 (2): ui:components/MyData/HomeLandingPage/ AllAnnouncementsDialog.tsx, AnnouncementCard.tsx
- 이 파일이 씀 (2): ui:rest/ announcementsAPI.ts; ui:utils/ AnnouncementsUtils.ts
- 쓰는 스키마 (1): schema:entity/feed/ announcement.json

## landingPageHeaderColor.ts
- 이 파일을 씀 (3): ui:components/MyData/HeaderTheme/ HeaderTheme.tsx; ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx, HomeLandingPageHeader.tsx
- 쓰는 스키마 (1): schema:type/ personaPreferences.json

## useDismissedAnnouncements.ts
- 이 파일을 씀 (2): ui:components/MyData/HomeLandingPage/ AnnouncementsRail.tsx, CriticalAnnouncements.tsx

## useTopicsView.ts
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx
- 이 파일이 씀 (4): ui:components/MyData/HomeLandingPage/ TopicsSectionHeader.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ TopicCollapseContext.tsx; ui:interface/ customization.interface.ts; ui:utils/ CustomizeMyDataPageClassBase.ts
