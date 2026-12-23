# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/InboxPage

개인 공간의 받은 편지함(Inbox) 페이지. 활동과 태스크 탭, 활동 종류, 태스크 상세 descriptor, 목록 필터, 해결 액션, 타임라인, 무한 스크롤 목록 훅을 담당한다.

## InboxContent.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/ personalSpace.module.tsx
- 이 파일이 씀 (9): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui:components/discovery/personal-space/ personalSpace.constants.ts; ui:components/discovery/personal-space/InboxPage/ InboxPage.tsx, inbox.utils.ts, useInboxCounts.ts; ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx, TasksTab.tsx; ui:hooks/ usePersonalSpaceStore.ts

## InboxPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/ InboxContent.tsx
- 이 파일이 씀 (4): ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:hooks/ useAppMode.ts

## activityKind.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/components/ ActivityFeedItem.tsx, ActivityToolbar.tsx
- 이 파일이 씀 (22): ui-core:icons/ ActivityAssetCreated.tsx, ActivityAssetDeleted.tsx, ActivityAssetRestored.tsx, ActivityAssetSoftDeleted.tsx, ActivityAssetUpdated.tsx, ActivityColumnDescriptionUpdated.tsx, ActivityColumnTagsUpdated.tsx, ActivityConversation.tsx, ActivityCustomPropertyUpdated.tsx, ActivityDescriptionUpdated.tsx, ActivityDomainChanged.tsx, ActivityOwnerChanged.tsx, ActivityPipelineStatusChanged.tsx, ActivityTagsUpdated.tsx, ActivityTestCaseStatusChanged.tsx, ActivityTierChanged.tsx, Edit05.tsx, File02.tsx, Globe01.tsx, Tag01.tsx, UserCheck01.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts
- 쓰는 스키마 (1): schema:entity/activity/ activityEvent.json

## inbox.utils.ts
- 이 파일을 씀 (20): ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody/ FeedCardBodyNew.tsx; ui:components/discovery/personal-space/InboxPage/ InboxContent.tsx, activityKind.ts, taskDetail.types.ts, taskDetail.utils.ts, taskList.utils.ts, taskResolution.utils.ts, taskResolve.utils.ts, useInboxActivity.ts, useInboxCounts.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityChangePanel.tsx, ActivityFeedItem.tsx, ActivityThread.tsx, ActivityToolbar.tsx, TaskActivityTimeline.tsx, TaskCommentRow.tsx, TaskDetailPanel.tsx, TaskDetailSummary.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx, TasksTab.tsx
- 이 파일이 씀 (7): ui:constants/ profiler.constant.ts; ui:enums/ reactions.enum.ts; ui:interface/ inbox.interface.ts; ui:rest/ activityAPI.ts, conversationsAPI.ts; ui:utils/ EntityNameUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (6): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:entity/tasks/ task.json; schema:type/ entityReference.json, reaction.json, tagLabel.json

## taskDetail.types.ts
- 이 파일을 씀 (11): ui:components/discovery/personal-space/InboxPage/ taskDetail.utils.ts, taskResolve.utils.ts, taskStatTiles.utils.ts, useTaskAboutEntity.ts; ui:components/discovery/personal-space/InboxPage/components/ TaskAssetCard.tsx, TaskDetailHeader.tsx, TaskDetailListValue.tsx, TaskDetailSummary.tsx, TaskStatTiles.tsx, TaskTypeIcon.tsx; ui:utils/ ExtensionPointTypes.ts
- 이 파일이 씀 (3): ui-core:components/base/badges/ badge-types.ts; ui:components/Explore/ ExplorePage.interface.ts; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts
- 쓰는 스키마 (4): schema:entity/tasks/ task.json; schema:tests/ testCase.json, testCaseResolutionStatus.json; schema:type/ tagLabel.json

## taskDetail.utils.ts
- 이 파일을 씀 (7): ui:components/discovery/personal-space/InboxPage/ taskList.utils.ts, taskTitle.utils.ts, useTaskAboutEntity.ts; ui:components/discovery/personal-space/InboxPage/components/ InboxTaskListItem.tsx, InboxTaskListToolbar.tsx, TaskDetailPanel.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (12): ui:components/Entity/Task/MetadataCompletionTask/ MetadataCompletionTask.utils.ts; ui:components/Explore/ ExplorePage.interface.ts; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, taskDetail.types.ts, taskResolution.utils.ts; ui:constants/ Feeds.constants.ts, char.constants.ts, constants.ts; ui:utils/ EntityNameUtils.ts, EntityPureUtils.ts, FeedUtilsPure.ts, Fqn.ts
- 쓰는 스키마 (10): schema:entity/tasks/ task.json; schema:type/ descriptionUpdatePayload.json, domainUpdatePayload.json, glossaryApprovalPayload.json, ownershipUpdatePayload.json, suggestionPayload.json, tagLabel.json, tagUpdatePayload.json, testCaseResolutionPayload.json, tierUpdatePayload.json

## taskList.utils.ts
- 이 파일을 씀 (5): ui:components/discovery/personal-space/InboxPage/ taskResolve.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ InboxTaskListToolbar.tsx, TaskAssetCard.tsx, TaskTitleEntityBadge.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (3): ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, taskDetail.utils.ts; ui:rest/ tasksAPI.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## taskResolution.utils.ts
- 이 파일을 씀 (6): ui:components/discovery/personal-space/InboxPage/ taskDetail.utils.ts, taskStatTiles.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ InboxTaskListItem.tsx, TaskDetailHeader.tsx, TaskDetailPanel.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (3): ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts; ui:constants/ constants.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## taskResolve.utils.ts
- 이 파일을 씀 (5): ui:components/MyData/Widgets/MyTasksWidget/ useBulkResolveTasks.ts; ui:components/discovery/personal-space/InboxPage/components/ TaskDetailHeader.tsx, TaskDetailPanel.tsx; ui:components/governance/ontology/OntologyTasksDrawer/ OntologyTaskDetail.tsx, OntologyTasksDrawer.tsx
- 이 파일이 씀 (9): ui:components/Entity/Task/MetadataCompletionTask/ MetadataCompletionTask.utils.ts; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, taskDetail.types.ts, taskList.utils.ts; ui:rest/ taskFormSchemasAPI.ts, tasksAPI.ts; ui:utils/ EntityNameUtils.ts, TaskFormSchemaUtils.ts, TaskUtils.ts
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:type/ entityReference.json

## taskStatTiles.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskStatTiles.tsx
- 이 파일이 씀 (9): ui:components/DataQuality/IncidentManager/Severity/ Severity.utils.ts; ui:components/discovery/personal-space/InboxPage/ taskDetail.types.ts, taskResolution.utils.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityNameUtils.ts, Fqn.ts, RouterUtils.ts, TablePureUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (4): schema:entity/tasks/ task.json; schema:type/ tagLabel.json, tagUpdatePayload.json, testCaseResolutionPayload.json

## taskTimeline.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskActivityTimeline.tsx
- 이 파일이 씀 (1): ui:rest/ tasksAPI.ts
- 쓰는 스키마 (3): schema:entity/tasks/ task.json; schema:tests/ testCaseResolutionStatus.json; schema:type/ testCaseResolutionPayload.json

## taskTitle.utils.ts
- 이 파일을 씀 (4): ui:components/MyData/Widgets/MyTasksWidget/ MyTasksWidget.tsx; ui:components/discovery/personal-space/InboxPage/components/ InboxTaskListItem.tsx, TaskDetailPanel.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (6): ui:components/Entity/Task/MetadataCompletionTask/ MetadataCompletionTask.utils.ts; ui:components/discovery/personal-space/InboxPage/ taskDetail.utils.ts; ui:constants/ Task.constant.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityNameUtils.ts, Fqn.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## useActivityReplies.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ ActivityFeedItem.tsx
- 이 파일이 씀 (2): ui:rest/ activityAPI.ts, conversationsAPI.ts
- 쓰는 스키마 (1): schema:entity/feed/ conversation.json

## useCurrentUserIds.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (1): ui:hooks/ useApplicationStore.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## useFeedDeleteAccess.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ ActivityThread.tsx
- 이 파일이 씀 (4): ui:components/discovery/personal-space/ inbox.constants.ts; ui:enums/ permissions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ permissionAPI.ts
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourcePermission.json

## useInboxActivity.ts
- 이 파일을 씀 (4): ui:components/discovery/personal-space/InboxPage/ useInboxCounts.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityFeedItem.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ useMembersUserDetailHeader.tsx
- 이 파일이 씀 (4): ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ activityAPI.ts, conversationsAPI.ts
- 쓰는 스키마 (4): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:type/ conversationFilterType.json, reaction.json

## useInboxCounts.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/ InboxContent.tsx
- 이 파일이 씀 (4): ui:components/discovery/personal-space/ openTaskCount.ts; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, useInboxActivity.ts; ui:hooks/ useApplicationStore.ts

## useInboxInfiniteList.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/ useUserTasks.ts; ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (1): ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:type/ paging.json

## useIncrementalRender.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx

## useIsScrolled.ts
- 이 파일을 씀 (3): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx, TasksTab.tsx

## useLinkedTaskId.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (1): ui:components/discovery/personal-space/ personalSpace.constants.ts

## useTaskAboutEntity.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx
- 이 파일이 씀 (11): ui:components/Explore/ ExplorePage.interface.ts; ui:components/discovery/personal-space/InboxPage/ taskDetail.types.ts, taskDetail.utils.ts; ui:enums/ entity.enum.ts; ui:rest/ incidentManagerAPI.ts, lineageAPI.ts, tableAPI.ts, testAPI.ts; ui:utils/ EntityByFqnUtils.ts, EntityLink.ts, TaskUtils.ts
- 쓰는 스키마 (2): schema:api/lineage/ lineageDirection.json; schema:entity/tasks/ task.json

## useUserTasks.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ useMembersUserDetailHeader.tsx
- 이 파일이 씀 (4): ui:components/discovery/personal-space/ inbox.constants.ts; ui:components/discovery/personal-space/InboxPage/ useInboxInfiniteList.ts; ui:enums/ common.enum.ts; ui:rest/ tasksAPI.ts
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:entity/teams/ user.json
