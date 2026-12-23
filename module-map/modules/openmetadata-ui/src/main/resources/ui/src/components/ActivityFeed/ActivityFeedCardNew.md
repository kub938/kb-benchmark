# openmetadata-ui/src/main/resources/ui/src/components/ActivityFeed/ActivityFeedCardNew

활동 피드 카드(ActivityFeedCardNew). 피드 카드와 CommentCard 의 레이아웃·헤더·푸터 클래스, getFeedCardClassName, canManageConversation 같은 표시 규칙을 담는다.

## ActivityFeedcardNew.component.tsx
- 이 파일을 씀 (4): ui:components/ActivityFeed/ActivityFeedPanel/ ActivityPanelBody.tsx, FeedPanelBodyV1.tsx, FeedPanelBodyV1New.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx
- 이 파일이 씀 (31): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/skeleton/ skeleton-paragraph.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody/ FeedCardBodyNew.tsx; ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.constants.ts, ActivityFeedcardNew.utils.ts, CommentCard.component.tsx; ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter/ ActivityEventFooter.tsx, FeedCardFooterNew.tsx; ui:components/ActivityFeed/ActivityFeedEditor/ ActivityFeedEditorNew.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/ActivityFeed/Shared/ ActivityFeedActions.tsx; ui:components/ActivityFeed/Shared/FeedFieldPath/ FeedFieldPath.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/common/PopOverCard/ EntityPopOverCard.tsx, UserPopOverCard.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:utils/ EntityNameUtils.ts, EntityUtilClassBase.ts, FeedUtilsPure.ts, RouterUtils.ts, SearchClassBase.ts, SettingsModalLinkUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json

## ActivityFeedcardNew.constants.ts
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx, ActivityFeedcardNew.utils.ts

## ActivityFeedcardNew.utils.ts
- 이 파일을 씀 (4): ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx; ui:components/ActivityFeed/ActivityFeedPanel/ FeedPanelBodyV1.tsx, FeedPanelBodyV1New.tsx; ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx
- 이 파일이 씀 (2): ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.constants.ts; ui:utils/ FeedUtilsPure.ts
- 쓰는 스키마 (1): schema:entity/feed/ conversation.json

## CommentCard.component.tsx
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx
- 이 파일이 씀 (19): ui-core:components/base/box/ box.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/ActivityFeed/ActivityFeedCardNew/ CommentCard.utils.ts; ui:components/ActivityFeed/ActivityFeedEditor/ ActivityFeedEditorNew.tsx; ui:components/ActivityFeed/Reactions/ Reactions.tsx; ui:components/ActivityFeed/Shared/ ActivityFeedActions.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/common/CommentComposer/ CommentComposer.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:enums/ reactions.enum.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:utils/ EntityNameUtils.ts, FeedUtilsPure.ts, RouterUtils.ts, SettingsModalLinkUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ reaction.json

## CommentCard.utils.ts
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedCardNew/ CommentCard.component.tsx
