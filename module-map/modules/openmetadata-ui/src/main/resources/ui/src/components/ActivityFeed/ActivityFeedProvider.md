# openmetadata-ui/src/main/resources/ui/src/components/ActivityFeed/ActivityFeedProvider

활동 피드 상태와 API 호출을 담은 ActivityFeedProvider 컨텍스트. useActivityFeedProvider로 대화·내 작업 목록 필터와 답글 처리를 제공한다.

## ActivityFeedProvider.tsx
- 설명: 활동 피드 상태 컨텍스트. getTaskData 는 FeedFilter.MENTIONS 일 때 listTasks({mentionedUser, aboutEntity})를 부르고 결과를 tasks 에 넣는다. getFeedData 는 getAllFeeds 결과를 entityThread 에만 넣는다. ActivityFeedTab 이 호출하고 rest/tasksAPI 를 쓴다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (17): ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx; ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter/ ActivityEventFooter.tsx, FeedCardFooterNew.tsx; ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx; ui:components/ActivityFeed/Shared/ ActivityFeedActions.tsx; ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx; ui:components/AppRouter/ withActivityFeed.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ useTestCaseIncidentHeader.ts; ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/Entity/Task/TaskTabIncidentManagerHeader/ TasktabIncidentManagerHeaderNewFromTask.tsx; ui:components/MyData/FeedWidget/ FeedWidget.component.tsx; ui:components/MyData/Widgets/MyTaskWidget/ MyTaskWidget.tsx; ui:components/Settings/Users/ Users.component.tsx; ui:utils/ DataProductUtils.tsx
- 이 파일이 씀 (16): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.utils.ts, ActivityFeedProviderContext.interface.ts; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:constants/ Feeds.constants.ts, constants.ts; ui:enums/ entity.enum.ts, mydata.enum.ts, reactions.enum.ts; ui:hooks/ useApplicationStore.ts, useDomainStore.ts; ui:rest/ activityAPI.ts, conversationsAPI.ts, incidentManagerAPI.ts, tasksAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (5): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:tests/ testCaseResolutionStatus.json; schema:type/ paging.json, reaction.json

## ActivityFeedProvider.utils.ts
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx
- 이 파일이 씀 (3): ui:enums/ entity.enum.ts, mydata.enum.ts; ui:utils/ EntityPureUtils.ts
- 쓰는 스키마 (2): schema:entity/feed/ conversation.json; schema:type/ conversationFilterType.json

## ActivityFeedProviderContext.interface.ts
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx
- 이 파일이 씀 (5): ui:enums/ entity.enum.ts, mydata.enum.ts, reactions.enum.ts; ui:rest/ activityAPI.ts, tasksAPI.ts
- 쓰는 스키마 (5): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:tests/ testCaseResolutionStatus.json; schema:type/ paging.json, reaction.json
