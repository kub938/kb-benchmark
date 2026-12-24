# openmetadata-ui/src/main/resources/ui/src/components/MyData/HomeLandingPage

홈 랜딩 페이지 화면 모음. HomeLandingPage, 공지 배너·카드·레일(AnnouncementsRail), 닫은 공지 저장(useDismissedAnnouncements), 토픽 보기(useTopicsView), 헤더 색상을 다룬다.

## AllAnnouncementsDialog.tsx
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ AnnouncementsRail.tsx
- 이 파일이 씀 (11): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Announcement02.tsx; ui:components/MyData/HomeLandingPage/ AnnouncementCard.tsx, announcementLifecycle.ts; ui:components/common/Loader/ Loader.tsx; ui:rest/ announcementsAPI.ts; ui:rest/queries/ criticalAnnouncementsQuery.ts; ui:utils/ AnnouncementsUtils.ts

## AnnouncementCard.tsx
- 이 파일을 씀 (2): ui:components/MyData/HomeLandingPage/ AllAnnouncementsDialog.tsx, AnnouncementsRail.tsx
- 이 파일이 씀 (14): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ dot-icon.tsx, typography.tsx; ui-core:icons/ XClose.tsx; ui:components/MyData/HomeLandingPage/ announcementLifecycle.ts; ui:components/common/UserChip/ UserChip.tsx; ui:rest/ announcementsAPI.ts; ui:utils/ AnnouncementsUtils.ts, FeedUtilsPure.ts, RichTextStringUtils.ts, SearchClassBase.ts; ui:utils/date-time/ DateTimeUtils.ts

## AnnouncementsRail.tsx
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx
- 이 파일이 씀 (12): ui-core:components/base/buttons/ button.tsx; ui:components/MyData/HomeLandingPage/ AllAnnouncementsDialog.tsx, AnnouncementCard.tsx, RailSectionHeader.tsx, useDismissedAnnouncements.ts; ui:components/platform/ai-shell/context/ useRouteActivation.ts; ui:hooks/ useApplicationStore.ts, useRailPager.ts; ui:rest/ announcementsAPI.ts; ui:rest/queries/ criticalAnnouncementsQuery.ts; ui:utils/ AnnouncementsUtils.ts, queryCacheUtils.ts

## CriticalAnnouncementBanner.tsx
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ CriticalAnnouncements.tsx
- 이 파일이 씀 (9): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ XClose.tsx; ui:rest/ announcementsAPI.ts; ui:utils/ AnnouncementsUtils.ts, EntityNameUtils.ts, RichTextStringUtils.ts

## CriticalAnnouncements.tsx
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx
- 이 파일이 씀 (11): ui-core:components/application/pagination/ pagination-dot.tsx; ui-core:components/base/box/ box.tsx; ui:components/MyData/HomeLandingPage/ CriticalAnnouncementBanner.tsx, RailPager.tsx, useDismissedAnnouncements.ts; ui:components/platform/ai-shell/context/ useRouteActivation.ts; ui:hooks/ useApplicationStore.ts, useRailPager.ts; ui:rest/ announcementsAPI.ts; ui:rest/queries/ criticalAnnouncementsQuery.ts; ui:utils/ queryCacheUtils.ts

## HomeLandingPage.tsx
- 이 파일을 씀 (1): ui:pages/MyDataPage/ MyDataPage.component.tsx
- 이 파일이 씀 (20): ui-core:components/application/page-layout/ page-layout.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/MyData/HomeLandingPage/ AnnouncementsRail.tsx, CriticalAnnouncements.tsx, HomeLandingPageHeader.tsx, HomeLandingPageSkeleton.tsx, TopicsSectionHeader.tsx, useTopicsView.ts; ui:components/MyData/LandingPageWidgetRenderer/ LandingPageWidgetRenderer.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ TopicCollapseContext.tsx; ui:components/common/DeferredWidget/ DeferredWidget.component.tsx; ui:hooks/ useAppMode.ts, useApplicationStore.ts, useGridLayoutDirection.ts; ui:interface/ customization.interface.ts; ui:rest/queries/ docStoreQuery.ts; ui:utils/ CustomizeMyDataPageClassBase.ts, CustomizeMyDataPageWidgetUtils.tsx, RouterUtils.ts; ui:utils/CustomizePage/ PersonaPage.utils.ts
- 쓰는 스키마 (1): schema:system/ui/ page.json

## HomeLandingPageHeader.tsx
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx
- 이 파일이 씀 (4): ui-core:components/foundations/ typography.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:hooks/ useApplicationStore.ts; ui:utils/ EntityNameUtils.ts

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

## TopicsSectionHeader.constants.ts
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ TopicsSectionHeader.tsx

## TopicsSectionHeader.tsx
- 이 파일을 씀 (2): ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx, useTopicsView.ts
- 이 파일이 씀 (8): ui-core:components/base/button-group/ button-group.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronSelectorVertical02.tsx, LayoutColumns.tsx, LayoutRows.tsx, Settings01.tsx; ui:components/MyData/HomeLandingPage/ TopicsSectionHeader.constants.ts

## announcementLifecycle.ts
- 이 파일을 씀 (2): ui:components/MyData/HomeLandingPage/ AllAnnouncementsDialog.tsx, AnnouncementCard.tsx
- 이 파일이 씀 (2): ui:rest/ announcementsAPI.ts; ui:utils/ AnnouncementsUtils.ts
- 쓰는 스키마 (1): schema:entity/feed/ announcement.json

## landingPageHeaderColor.ts
- 이 파일을 씀 (1): ui:components/MyData/HeaderTheme/ HeaderTheme.tsx
- 쓰는 스키마 (1): schema:type/ personaPreferences.json

## useDismissedAnnouncements.ts
- 이 파일을 씀 (2): ui:components/MyData/HomeLandingPage/ AnnouncementsRail.tsx, CriticalAnnouncements.tsx

## useTopicsView.ts
- 이 파일을 씀 (1): ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx
- 이 파일이 씀 (4): ui:components/MyData/HomeLandingPage/ TopicsSectionHeader.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ TopicCollapseContext.tsx; ui:interface/ customization.interface.ts; ui:utils/ CustomizeMyDataPageClassBase.ts
