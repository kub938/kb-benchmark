# openmetadata-ui/src/main/resources/ui/src/components/ActivityFeed/ActivityFeedCardNew

새 활동 피드 카드. 위젯용과 스레드용 카드(FeedWidgetCardProps, ThreadFeedCardProps), 댓글 카드 CommentCard, 카드 키보드 처리 유틸이 있다.

## ActivityFeedcardNew.component.tsx
- 이 파일을 씀 (4): ui:components/ActivityFeed/ActivityFeedPanel/ ActivityPanelBody.tsx, FeedPanelBodyV1.tsx, FeedPanelBodyV1New.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx
- 이 파일이 씀 (26): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/skeleton/ skeleton-paragraph.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody/ FeedCardBodyNew.tsx; ui:components/ActivityFeed/ActivityFeedCardNew/ CommentCard.component.tsx; ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter/ ActivityEventFooter.tsx, FeedCardFooterNew.tsx; ui:components/ActivityFeed/ActivityFeedEditor/ ActivityFeedEditorNew.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/ActivityFeed/Shared/ ActivityFeedActions.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/common/PopOverCard/ EntityPopOverCard.tsx, UserPopOverCard.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:utils/ EntityNameUtils.ts, EntityUtilClassBase.ts, FeedUtils.tsx, FeedUtilsPure.ts, RouterUtils.ts, SearchClassBase.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json

## ActivityFeedcardNew.interface.ts
- 이 파일이 씀 (1): ui:hooks/user-profile/ useUserProfile.ts
- 쓰는 스키마 (2): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json

## ActivityFeedcardNew.utils.ts
- 이 파일을 씀 (3): ui:components/ActivityFeed/ActivityFeedPanel/ FeedPanelBodyV1.tsx, FeedPanelBodyV1New.tsx; ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx

## CommentCard.component.tsx
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx
- 이 파일이 씀 (15): ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/ActivityFeed/ActivityFeedEditor/ ActivityFeedEditorNew.tsx; ui:components/ActivityFeed/Reactions/ Reactions.tsx; ui:components/ActivityFeed/Shared/ ActivityFeedActions.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:enums/ reactions.enum.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:utils/ EntityNameUtils.ts, FeedUtilsPure.ts, RouterUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ reaction.json
