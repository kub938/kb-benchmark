# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/InboxPage

인박스 페이지의 Activity/Tasks 본문. InboxContent, useInboxActivity, useInboxCounts, useInboxInfiniteList 가 활동과 작업을 조회하고 taskResolve.utils 가 작업 처리 액션을 만든다.

## InboxContent.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/ personalSpace.module.tsx
- 이 파일이 씀 (11): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui:components/discovery/personal-space/ personalSpace.constants.ts; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, useInboxCounts.ts; ui:components/discovery/personal-space/InboxPage/components/ InboxDateFilter.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx, TasksTab.tsx; ui:hooks/ authHooks.ts, usePersonalSpaceStore.ts; ui:utils/date-time/ DateTimeUtils.ts

## InboxPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/ personalSpace.module.tsx
- 이 파일이 씀 (7): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui:components/discovery/personal-space/ personalSpace.constants.ts; ui:hooks/ useAppMode.ts

## inbox.utils.ts
- 이 파일을 씀 (14): ui:components/discovery/personal-space/InboxIconButton/ InboxIconButton.tsx; ui:components/discovery/personal-space/InboxPage/ InboxContent.tsx, taskResolution.utils.ts, useInboxActivity.ts, useInboxCounts.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityDetailDrawer.tsx, ActivityDetailDrawer.utils.ts, ActivityFeedItem.tsx, InboxDateFilter.tsx, InboxFilterBar.tsx, InboxTaskListItem.tsx, TaskActivityTimeline.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx, TasksTab.tsx
- 이 파일이 씀 (6): ui:constants/ profiler.constant.ts; ui:enums/ reactions.enum.ts; ui:interface/ inbox.interface.ts; ui:rest/ activityAPI.ts, conversationsAPI.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (4): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:entity/tasks/ task.json; schema:type/ reaction.json

## taskList.utils.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/ taskResolve.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ InboxTaskListItem.tsx
- 이 파일이 씀 (1): ui:rest/ tasksAPI.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## taskResolution.utils.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx, TaskOverview.tsx
- 이 파일이 씀 (3): ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts; ui:constants/ constants.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## taskResolve.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx
- 이 파일이 씀 (4): ui:components/discovery/personal-space/InboxPage/ taskList.utils.ts; ui:rest/ taskFormSchemasAPI.ts, tasksAPI.ts; ui:utils/ TaskFormSchemaUtils.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## taskTitle.utils.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/components/ InboxTaskListItem.tsx, TaskDetailPanel.tsx
- 이 파일이 씀 (2): ui:constants/ Task.constant.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## useFeedDeleteAccess.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ ActivityDetailDrawer.tsx
- 이 파일이 씀 (4): ui:components/discovery/personal-space/ inbox.constants.ts; ui:enums/ permissions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ permissionAPI.ts
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourcePermission.json

## useInboxActivity.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/ useInboxCounts.ts; ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx
- 이 파일이 씀 (4): ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ activityAPI.ts, conversationsAPI.ts
- 쓰는 스키마 (3): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:type/ conversationFilterType.json

## useInboxCounts.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/ InboxContent.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (3): ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, useInboxActivity.ts; ui:rest/ tasksAPI.ts

## useInboxInfiniteList.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (1): ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:type/ paging.json
