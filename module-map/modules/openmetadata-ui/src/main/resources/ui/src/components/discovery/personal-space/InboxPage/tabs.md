# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/InboxPage/tabs

인박스의 두 탭. ActivityTab 이 사용자 활동 목록을, TasksTab 이 작업 목록과 상태별 개수(TASK_STATUS_COUNTS_QUERY_KEY)를 보여준다.

## ActivityTab.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/ InboxContent.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ UserDetailTabContent.tsx
- 이 파일이 씀 (22): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ FilterFunnel01.tsx, Hourglass01.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoFilteredResultsPlaceholder.tsx, PermissionPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, useInboxActivity.ts, useIncrementalRender.ts, useIsScrolled.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityFeedItem.tsx, ActivitySkeleton.tsx, ActivityToolbar.tsx; ui:enums/ Axios.enum.ts; ui:hooks/ usePersonalSpaceStore.ts; ui:hooks/discovery/personal-space/ useViewedUserFirstName.ts; ui:utils/ EntityNameUtils.ts, SearchClassBase.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## TasksTab.tsx
- 이 파일을 씀 (3): ui:components/discovery/personal-space/InboxPage/ InboxContent.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ UserDetailTabContent.tsx; ui:utils/ GlossaryUtils.tsx
- 이 파일이 씀 (33): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CheckCircle.tsx, FilterFunnel01.tsx, Inbox01.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoFilteredResultsPlaceholder.tsx, PermissionPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/ inbox.constants.ts; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, taskDetail.utils.ts, taskList.utils.ts, taskResolution.utils.ts, taskTitle.utils.ts, useCurrentUserIds.ts, useInboxInfiniteList.ts, useIsScrolled.ts, useLinkedTaskId.ts, useUserTasks.ts; ui:components/discovery/personal-space/InboxPage/components/ InboxTaskListItem.tsx, InboxTaskListSkeleton.tsx, InboxTaskListToolbar.tsx, TaskDetailPanel.tsx, TaskDetailSkeleton.tsx, TaskTypeIcon.tsx; ui:enums/ Axios.enum.ts, common.enum.ts; ui:hooks/ useMyTasks.ts; ui:hooks/discovery/personal-space/ useViewedUserFirstName.ts; ui:rest/ tasksAPI.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json
