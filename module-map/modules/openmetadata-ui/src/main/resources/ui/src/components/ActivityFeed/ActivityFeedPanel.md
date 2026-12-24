# openmetadata-ui/src/main/resources/ui/src/components/ActivityFeed/ActivityFeedPanel

UI 활동 피드 상세 패널. FeedItemDetail 이 대화나 활동과 답글 및 입력창을 보여 주고, FeedPanelHeader 와 TaskPanelHeader 가 패널 머리글을 그린다.

## ActivityFeedPanel.interface.ts
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedPanel/ FeedPanelHeader.tsx
- 이 파일이 씀 (1): ui:interface/ feed.interface.ts
- 쓰는 스키마 (1): schema:entity/feed/ conversation.json

## FeedItemDetail.tsx
- 이 파일을 씀 (3): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx; ui:components/activity-feed/ConversationDrawer/ ConversationDrawer.tsx
- 이 파일이 씀 (2): ui-core:components/base/card/ card.tsx; ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx
- 쓰는 스키마 (2): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json

## FeedPanelBodyV1.interface.ts
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedPanel/ FeedPanelBodyV1New.tsx
- 쓰는 스키마 (2): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json

## FeedPanelBodyV1New.tsx
- 이 파일을 씀 (4): ui:components/ActivityFeed/ActivityFeedList/ ActivityFeedListV1New.component.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx; ui:components/activity-feed/ConversationDrawer/ ConversationDrawer.tsx
- 이 파일이 씀 (4): ui-core:components/base/card/ card.tsx; ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx, ActivityFeedcardNew.utils.ts; ui:components/ActivityFeed/ActivityFeedPanel/ FeedPanelBodyV1.interface.ts

## FeedPanelHeader.tsx
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx
- 이 파일이 씀 (5): ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:icons/ Plus.tsx, XClose.tsx; ui:components/ActivityFeed/ActivityFeedPanel/ ActivityFeedPanel.interface.ts

## TaskPanelHeader.tsx
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx
- 이 파일이 씀 (10): ui-core:components/base/badges/ badge-types.ts, badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ XClose.tsx; ui:components/Entity/Task/MetadataCompletionTask/ MetadataCompletionTask.utils.ts; ui:rest/ tasksAPI.ts; ui:utils/ EntityNameUtils.ts, TaskNavigationUtils.ts
