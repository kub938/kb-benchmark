# openmetadata-ui/src/main/resources/ui/src/components/ActivityFeed/ActivityFeedPanel

활동 피드 패널. 본문 FeedPanelBodyV1, ActivityPanelBody 와 헤더 FeedPanelHeader, ActivityPanelHeader, TaskPanelHeader 를 담는다.

## ActivityFeedPanel.interface.ts
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedPanel/ FeedPanelHeader.tsx
- 이 파일이 씀 (1): ui:interface/ feed.interface.ts
- 쓰는 스키마 (1): schema:entity/feed/ conversation.json

## ActivityPanelBody.tsx
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx
- 이 파일이 씀 (2): ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx
- 쓰는 스키마 (1): schema:entity/activity/ activityEvent.json

## ActivityPanelHeader.tsx
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx
- 이 파일이 씀 (6): ui:components/Modals/ CloseIcon.component.tsx; ui:enums/ entity.enum.ts; ui:utils/ EntityNameUtils.ts, EntityUtilClassBase.ts, FeedUtils.tsx, FeedUtilsPure.ts
- 쓰는 스키마 (1): schema:entity/activity/ activityEvent.json

## FeedPanelBodyV1.interface.ts
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedPanel/ FeedPanelBodyV1.tsx, FeedPanelBodyV1New.tsx
- 쓰는 스키마 (2): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json

## FeedPanelBodyV1.tsx
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx
- 이 파일이 씀 (4): ui-core:components/base/card/ card.tsx; ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx, ActivityFeedcardNew.utils.ts; ui:components/ActivityFeed/ActivityFeedPanel/ FeedPanelBodyV1.interface.ts

## FeedPanelBodyV1New.tsx
- 이 파일을 씀 (3): ui:components/ActivityFeed/ActivityFeedList/ ActivityFeedListV1New.component.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx
- 이 파일이 씀 (4): ui-core:components/base/card/ card.tsx; ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx, ActivityFeedcardNew.utils.ts; ui:components/ActivityFeed/ActivityFeedPanel/ FeedPanelBodyV1.interface.ts

## FeedPanelHeader.tsx
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx
- 이 파일이 씀 (8): ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Plus.tsx; ui:components/ActivityFeed/ActivityFeedPanel/ ActivityFeedPanel.interface.ts; ui:components/Modals/ CloseIcon.component.tsx; ui:utils/ EntityNameUtils.ts, EntityUtilClassBase.ts, FeedUtils.tsx, FeedUtilsPure.ts

## TaskPanelHeader.tsx
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ XClose.tsx; ui:constants/ Task.constant.ts; ui:rest/ tasksAPI.ts; ui:utils/ EntityNameUtils.ts, TaskNavigationUtils.ts
