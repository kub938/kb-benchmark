# openmetadata-ui/src/main/resources/ui/src/components/NotificationBox

알림(Notification) 상자. NotificationBox 가 탭별 알림 목록을 보여 주고, NotificationFeedCard 와 TaskMentionCard 가 피드·태스크 멘션 알림을 그린다.

## NotificationBox.component.tsx
- 이 파일을 씀 (1): ui:components/NavBar/ NavBar.tsx
- 이 파일이 씀 (23): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ dot-icon.tsx, typography.tsx; ui-core:icons/ TextEditorMention.tsx, TotalOccurrences.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.interface.ts; ui:components/NotificationBox/ NotificationBox.interface.ts, NotificationBox.utils.tsx, NotificationFeedCard.component.tsx, TaskMentionCard.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ constants.ts; ui:enums/ entity.enum.ts, notification.enum.ts; ui:hooks/ useApplicationStore.ts, useDomainStore.ts; ui:rest/ conversationsAPI.ts, tasksAPI.ts; ui:utils/ FeedUtilsPure.ts, RouterUtils.ts, ToastUtils.ts; ui:utils/tasks/ TaskMentions.utils.ts
- 쓰는 스키마 (2): schema:entity/feed/ conversation.json; schema:type/ conversationFilterType.json

## NotificationBox.interface.ts
- 이 파일을 씀 (1): ui:components/NotificationBox/ NotificationBox.component.tsx

## NotificationBox.utils.tsx
- 이 파일을 씀 (1): ui:components/NotificationBox/ NotificationBox.component.tsx
- 이 파일이 씀 (5): ui-core:icons/ TextEditorMention.tsx, TotalOccurrences.tsx; ui:enums/ mydata.enum.ts, notification.enum.ts; ui:utils/i18next/ LocalUtil.tsx

## NotificationFeedCard.component.tsx
- 이 파일을 씀 (1): ui:components/NotificationBox/ NotificationBox.component.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.interface.ts; ui:components/NotificationBox/ NotificationFeedCard.interface.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:utils/ EntityNameUtils.ts, FeedUtilsPure.ts, TaskNavigationUtils.ts; ui:utils/date-time/ DateTimeUtils.ts

## NotificationFeedCard.interface.tsx
- 이 파일을 씀 (1): ui:components/NotificationBox/ NotificationFeedCard.component.tsx
- 이 파일이 씀 (1): ui:rest/ tasksAPI.ts
- 쓰는 스키마 (1): schema:entity/feed/ conversation.json

## TaskMentionCard.tsx
- 이 파일을 씀 (2): ui:components/NotificationBox/ NotificationBox.component.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:constants/ Task.constant.ts; ui:utils/ EntityNameUtils.ts, ObservabilityRouterClassBase.ts, TaskUtils.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/tasks/ TaskMentions.utils.ts
