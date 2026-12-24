# openmetadata-ui/src/main/resources/ui/src/components/ActivityFeed/TaskFeedCard

태스크 피드 카드. TaskFeedCard, TaskFeedCardNew, 태스크 데이터로 그리는 TaskFeedCardFromTask 컴포넌트가 있다.

## TaskFeedCard.component.tsx
- 이 파일이 씀 (12): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/ActivityFeed/Shared/ ActivityFeedActions.tsx; ui:components/common/OwnerLabel/ OwnerLabel.component.tsx; ui:components/common/PopOverCard/ EntityPopOverCard.tsx, UserPopOverCard.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:constants/ Task.constant.ts; ui:utils/ EntityLink.ts, FeedUtilsPure.ts, FqnUtils.ts, TaskNavigationUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/feed/ thread.json

## TaskFeedCardFromTask.component.tsx
- 이 파일을 씀 (3): ui:components/ActivityFeed/ActivityFeedList/ TaskListV1.component.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx; ui:components/MyData/Widgets/MyTaskWidget/ MyTaskWidget.tsx
- 이 파일이 씀 (21): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/common/OwnerLabel/ OwnerLabel.component.tsx; ui:components/common/PopOverCard/ EntityPopOverCard.tsx, UserPopOverCard.tsx; ui:constants/ Task.constant.ts; ui:enums/ entity.enum.ts; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:pages/TasksPage/shared/ DescriptionTaskFromTask.tsx, TagsTaskFromTask.tsx; ui:rest/ tasksAPI.ts; ui:utils/ EntityLink.ts, EntityNameUtils.ts, FqnUtils.ts, StringUtils.ts, TaskActionUtils.ts, TaskNavigationUtils.ts, TaskPayloadUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts

## TaskFeedCardNew.component.tsx
- 이 파일이 씀 (20): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/common/OwnerLabel/ OwnerLabel.component.tsx; ui:components/common/PopOverCard/ EntityPopOverCard.tsx, UserPopOverCard.tsx; ui:constants/ Task.constant.ts; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:pages/TasksPage/shared/ DescriptionTaskNew.tsx, TagsTask.tsx; ui:rest/ tasksAPI.ts; ui:utils/ EntityLink.ts, EntityNameUtils.ts, FeedUtilsPure.ts, FqnUtils.ts, StringUtils.ts, TaskActionUtils.ts, TaskNavigationUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:api/feed/ createThread.json, resolveTask.json; schema:entity/feed/ thread.json
