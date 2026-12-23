# openmetadata-ui/src/main/resources/ui/src/components/Announcement

공지(Announcement) UI. AnnouncementThreads, AnnouncementThreadBody, AnnouncementFeedCard 카드와 공지 삭제 확인 대화상자 AnnouncementDeleteDialog를 제공한다.

## Announcement.interface.ts
- 이 파일을 씀 (4): ui:components/Announcement/ AnnouncementFeedCard.component.tsx, AnnouncementFeedCardBody.component.tsx, AnnouncementThreadBody.component.tsx, AnnouncementThreads.tsx
- 이 파일이 씀 (1): ui:rest/ announcementsAPI.ts
- 쓰는 스키마 (1): schema:entity/feed/ announcement.json

## AnnouncementDeleteDialog.tsx
- 이 파일을 씀 (2): ui:components/Announcement/ AnnouncementThreadBody.component.tsx; ui:components/platform/settings/announcements/SystemAnnouncementsTable/ SystemAnnouncementsTable.tsx
- 이 파일이 씀 (3): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx

## AnnouncementFeedCard.component.tsx
- 이 파일을 씀 (1): ui:components/Announcement/ AnnouncementThreads.tsx
- 이 파일이 씀 (3): ui:components/Announcement/ Announcement.interface.ts, AnnouncementFeedCardBody.component.tsx; ui:utils/ AnnouncementsUtils.ts

## AnnouncementFeedCardBody.component.tsx
- 이 파일을 씀 (1): ui:components/Announcement/ AnnouncementFeedCard.component.tsx
- 이 파일이 씀 (13): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Calendar.tsx; ui:components/Announcement/ Announcement.interface.ts; ui:components/Modals/AnnouncementModal/ AnnouncementModal.interface.ts, EditAnnouncementModal.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:utils/ AnnouncementsUtils.ts; ui:utils/date-time/ DateTimeUtils.ts

## AnnouncementThreadBody.component.tsx
- 이 파일을 씀 (1): ui:components/common/EntityPageInfos/AnnouncementDrawer/ AnnouncementDrawer.tsx
- 이 파일이 씀 (9): ui-core:components/foundations/ typography.tsx; ui:components/Announcement/ Announcement.interface.ts, AnnouncementDeleteDialog.tsx, AnnouncementThreads.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:constants/ Feeds.constants.ts; ui:enums/ common.enum.ts; ui:rest/ announcementsAPI.ts; ui:utils/ ToastUtils.ts

## AnnouncementThreads.tsx
- 이 파일을 씀 (1): ui:components/Announcement/ AnnouncementThreadBody.component.tsx
- 이 파일이 씀 (3): ui-core:components/base/box/ box.tsx; ui:components/Announcement/ Announcement.interface.ts, AnnouncementFeedCard.component.tsx
