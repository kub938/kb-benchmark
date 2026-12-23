# openmetadata-ui/src/main/resources/ui/src/components/ActivityFeed/ActivityFeedProvider

UI 활동 피드 상태 제공자. ActivityFeedProvider 가 선택과 드로어 동작을 제공하고, useFeedLists 와 useFeedReplies 가 React Query 로 태스크, 대화, 활동, 답글을 읽는다.

## ActivityFeedProvider.tsx
- 설명: 활동 피드 상태 컨텍스트. getTaskData 는 FeedFilter.MENTIONS 일 때 listTasks({mentionedUser, aboutEntity})를 부르고 결과를 tasks 에 넣는다. getFeedData 는 getAllFeeds 결과를 entityThread 에만 넣는다. ActivityFeedTab 이 호출하고 rest/tasksAPI 를 쓴다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (14): ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter/ ActivityEventFooter.tsx, FeedCardFooterNew.tsx; ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ useFeedActions.ts, useFeedReplies.ts; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx; ui:components/ActivityFeed/Shared/ ActivityFeedActions.tsx; ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx; ui:components/AppRouter/ withActivityFeed.tsx; ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/Settings/Users/ Users.component.tsx; ui:utils/ DataProductUtils.tsx
- 이 파일이 씀 (5): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProviderContext.interface.ts; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:hooks/ useApplicationStore.ts; ui:rest/ tasksAPI.ts
- 쓰는 스키마 (2): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json

## ActivityFeedProvider.utils.ts
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedProvider/ useFeedActions.ts, useFeedLists.ts
- 이 파일이 씀 (3): ui:enums/ entity.enum.ts, mydata.enum.ts; ui:utils/ EntityPureUtils.ts
- 쓰는 스키마 (2): schema:entity/feed/ conversation.json; schema:type/ conversationFilterType.json

## ActivityFeedProviderContext.interface.ts
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx, useFeedActions.ts
- 이 파일이 씀 (2): ui:enums/ reactions.enum.ts; ui:rest/ tasksAPI.ts
- 쓰는 스키마 (3): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:type/ reaction.json

## useFeedActions.ts
- 이 파일을 씀 (6): ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx; ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter/ ActivityEventFooter.tsx, FeedCardFooterNew.tsx; ui:components/ActivityFeed/Shared/ ActivityFeedActions.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ useTestCaseIncidentHeader.ts; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx
- 이 파일이 씀 (12): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx, ActivityFeedProvider.utils.ts, ActivityFeedProviderContext.interface.ts, useFeedLists.ts, useFeedReplies.ts; ui:constants/ Feeds.constants.ts; ui:enums/ reactions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ activityAPI.ts, conversationsAPI.ts, tasksAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:type/ reaction.json

## useFeedLists.ts
- 이 파일을 씀 (5): ui:components/ActivityFeed/ActivityFeedProvider/ useFeedActions.ts; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx, useActivityFeedTabLists.ts; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx; ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx
- 이 파일이 씀 (10): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.utils.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts, mydata.enum.ts; ui:hooks/ useApplicationStore.ts, useDomainStore.ts; ui:rest/ activityAPI.ts, conversationsAPI.ts, tasksAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json

## useFeedReplies.ts
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ useFeedActions.ts
- 이 파일이 씀 (3): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/discovery/personal-space/InboxPage/ useActivityReplies.ts; ui:constants/ Feeds.constants.ts
- 쓰는 스키마 (2): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json
