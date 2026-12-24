# openmetadata-ui/src/main/resources/ui/src/components/Modals/AnnouncementModal

공지(announcement) 추가·수정 모달. AnnouncementForm 이 제목, 날짜, 유형, 색, 설명을 입력받고 announcementFormUtils 가 길이와 날짜를 검증·변환한다.

## AddAnnouncementModal.tsx
- 이 파일을 씀 (1): ui:components/common/EntityPageInfos/AnnouncementDrawer/ AnnouncementDrawer.tsx
- 이 파일이 씀 (6): ui:components/Modals/AnnouncementModal/ AnnouncementForm.component.tsx, AnnouncementModal.interface.ts, announcementFormUtils.ts; ui:rest/ announcementsAPI.ts; ui:utils/ EntityPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/feed/ announcement.json

## AnnouncementDateField.tsx
- 이 파일을 씀 (2): ui:components/Modals/AnnouncementModal/ AnnouncementForm.component.tsx; ui:components/platform/settings/announcements/SystemAnnouncementForm/ SystemAnnouncementForm.tsx
- 이 파일이 씀 (6): ui-core:/ index.ts; ui-core:components/application/date-picker/ date-picker.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ hint-text.tsx, label.tsx; ui:components/Modals/AnnouncementModal/ announcementFormUtils.ts

## AnnouncementForm.component.tsx
- 이 파일을 씀 (2): ui:components/Modals/AnnouncementModal/ AddAnnouncementModal.tsx, EditAnnouncementModal.tsx
- 이 파일이 씀 (16): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ input.tsx, label.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Announcement02.tsx; ui:components/Modals/AnnouncementModal/ AnnouncementDateField.tsx, AnnouncementModal.interface.ts, AnnouncementTypeField.component.tsx, announcementFormUtils.ts; ui:utils/ AnnouncementsUtils.ts, BlockEditorPureUtils.ts
- 쓰는 스키마 (1): schema:entity/feed/ announcement.json

## AnnouncementModal.interface.ts
- 이 파일을 씀 (8): ui:components/Announcement/ AnnouncementFeedCardBody.component.tsx; ui:components/Modals/AnnouncementModal/ AddAnnouncementModal.tsx, AnnouncementForm.component.tsx, EditAnnouncementModal.tsx, announcementFormUtils.ts; ui:components/platform/settings/announcements/AnnouncementBannerPreview/ AnnouncementBannerPreview.tsx; ui:components/platform/settings/announcements/SystemAnnouncementForm/ SystemAnnouncementForm.tsx, SystemAnnouncementForm.utils.ts
- 이 파일이 씀 (1): ui:rest/ announcementsAPI.ts
- 쓰는 스키마 (1): schema:entity/feed/ announcement.json

## AnnouncementTypeField.component.tsx
- 이 파일을 씀 (2): ui:components/Modals/AnnouncementModal/ AnnouncementForm.component.tsx; ui:components/platform/settings/announcements/SystemAnnouncementForm/ SystemAnnouncementForm.tsx
- 이 파일이 씀 (3): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui:utils/ AnnouncementsUtils.ts
- 쓰는 스키마 (1): schema:entity/feed/ announcement.json

## EditAnnouncementModal.tsx
- 이 파일을 씀 (1): ui:components/Announcement/ AnnouncementFeedCardBody.component.tsx
- 이 파일이 씀 (4): ui:components/Modals/AnnouncementModal/ AnnouncementForm.component.tsx, AnnouncementModal.interface.ts, announcementFormUtils.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/feed/ announcement.json

## announcementFormUtils.ts
- 이 파일을 씀 (7): ui:components/Modals/AnnouncementModal/ AddAnnouncementModal.tsx, AnnouncementDateField.tsx, AnnouncementForm.component.tsx, EditAnnouncementModal.tsx; ui:components/platform/settings/announcements/AnnouncementBannerPreview/ AnnouncementBannerPreview.tsx; ui:components/platform/settings/announcements/SystemAnnouncementForm/ SystemAnnouncementForm.tsx, SystemAnnouncementForm.utils.ts
- 이 파일이 씀 (2): ui:components/Modals/AnnouncementModal/ AnnouncementModal.interface.ts; ui:utils/ AnnouncementsUtils.ts
- 쓰는 스키마 (1): schema:entity/feed/ announcement.json
