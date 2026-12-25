# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/InboxPage/components

Inbox 의 UI 조각들. ActivityFeedItem, ActivityToolbar, TaskDetailPanel, TaskActionCommentModal, InboxTaskListItem 등 활동 카드와 태스크 상세 화면을 그린다.

## ActivityChangePanel.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/components/ ActivityFeedItem.tsx, TaskDetailSummary.tsx
- 이 파일이 씀 (7): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowRight.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityFeedItem.constants.ts

## ActivityFeedItem.constants.ts
- 이 파일을 씀 (3): ui:components/discovery/personal-space/InboxPage/components/ ActivityChangePanel.tsx, ActivityFeedItem.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx

## ActivityFeedItem.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx
- 이 파일이 씀 (32): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronDown.tsx, ChevronUp.tsx, MessageDotsCircle.tsx, ThumbsUp.tsx, ThumbsUpFilled.tsx; ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter/ FeedCardFooterNew.utils.ts; ui:components/ActivityFeed/Reactions/ Reactions.tsx; ui:components/ActivityFeed/Shared/FeedFieldPath/ FeedFieldPath.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/InboxPage/ activityKind.ts, inbox.utils.ts, useActivityReplies.ts, useInboxActivity.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityChangePanel.tsx, ActivityFeedItem.constants.ts, ActivityThread.tsx, AuthorPopover.tsx; ui:enums/ reactions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:utils/ EntityNameUtils.ts, EntityUtilClassBase.ts, FeedUtilsPure.ts, SearchClassBase.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (4): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:type/ entityReference.json, reaction.json

## ActivitySkeleton.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx

## ActivityThread.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ ActivityFeedItem.tsx
- 이 파일이 씀 (22): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Trash01.tsx; ui:components/ActivityFeed/Reactions/ Reactions.tsx; ui:components/common/CommentComposer/ CommentComposer.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, useConfirmDelete.ts, useFeedDeleteAccess.ts; ui:components/discovery/personal-space/InboxPage/components/ AuthorPopover.tsx; ui:enums/ reactions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:rest/ conversationsAPI.ts; ui:utils/ EntityNameUtils.ts, FeedUtilsPure.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/feed/ conversation.json; schema:entity/policies/accessControl/ resourcePermission.json; schema:type/ reaction.json

## ActivityToolbar.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:icons/ FilterLines.tsx, LayersTwo01.tsx, List.tsx, Mail01.tsx, Table.tsx, Users01.tsx; ui:components/activity-feed/ActivityFeed/ ActivityDateFilter.tsx; ui:components/discovery/personal-space/InboxPage/ activityKind.ts, inbox.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityToolbarMenu.tsx

## ActivityToolbarMenu.constants.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ ActivityToolbarMenu.tsx

## ActivityToolbarMenu.tsx
- 이 파일을 씀 (4): ui:components/activity-feed/ActivityFeed/ ActivityDateFilter.tsx, ActivityFeedTasks.tsx; ui:components/discovery/personal-space/InboxPage/components/ ActivityToolbar.tsx, InboxTaskListToolbar.tsx
- 이 파일이 씀 (6): ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ ChevronDown.tsx, ChevronUp.tsx; ui:components/discovery/personal-space/InboxPage/components/ ActivityToolbarMenu.constants.ts

## AuthorPopover.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/components/ ActivityFeedItem.tsx, ActivityThread.tsx
- 이 파일이 씀 (3): ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:utils/ RouterUtils.ts, SettingsModalLinkUtils.ts

## ClampedText.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskTitle.tsx
- 이 파일이 씀 (2): ui-core:components/base/tooltip/ tooltip.tsx; ui:hooks/ useIsTextClamped.ts

## InboxTaskListItem.tsx
- 이 파일을 씀 (3): ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx; ui:components/discovery/context-center/MemoryConflictReviews/ MemoryConflictReviews.tsx; ui:components/discovery/personal-space/InboxPage/components/ TaskQueueBody.tsx
- 이 파일이 씀 (11): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ MessageDotsCircle.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/discovery/personal-space/InboxPage/ taskDetail.utils.ts, taskResolution.utils.ts, taskTitle.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ TaskTitle.tsx, TaskTypeIcon.tsx; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## InboxTaskListSkeleton.tsx
- 이 파일을 씀 (2): ui:components/discovery/context-center/MemoryConflictReviews/ MemoryConflictReviews.tsx; ui:components/discovery/personal-space/InboxPage/components/ TaskQueueBody.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx

## InboxTaskListToolbar.tsx
- 이 파일을 씀 (4): ui:components/activity-feed/ActivityFeed/ ActivityFeedTasks.tsx; ui:components/discovery/personal-space/ inbox.constants.ts; ui:components/discovery/personal-space/InboxPage/ useTaskQueue.ts; ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (11): ui-core:/ index.ts; ui-core:components/application/filter-select/ filter-select.shared.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ ConstraintSort.tsx, FilterLines.tsx; ui:components/discovery/personal-space/ inbox.constants.ts; ui:components/discovery/personal-space/InboxPage/ taskDetail.utils.ts, taskList.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityToolbarMenu.tsx; ui:enums/ common.enum.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## TaskActionCommentModal.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui-core:components/application/modals/ modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ hint-text.tsx, label.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:components/discovery/personal-space/InboxPage/components/ TaskAssigneeSelect.tsx; ui:utils/ BlockEditorPureUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:tests/ testCaseResolutionStatus.json

## TaskActivityTimeline.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx
- 이 파일이 씀 (14): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Alert.tsx, Check.tsx, Plus.tsx, UserPlus01.tsx, XClose.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, taskDetail.utils.ts, taskTimeline.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ TaskCommentRow.tsx; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:tests/ testCaseResolutionStatus.json

## TaskAgentEvidence.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx
- 이 파일이 씀 (4): ui:components/discovery/personal-space/InboxPage/ taskDetail.utils.ts; ui:components/governance/glossary/GlossaryReview/ ProposalEvidence.tsx; ui:enums/ entity.enum.ts; ui:hooks/governance/glossary/ useGlossaryProposals.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## TaskAssetCard.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx
- 이 파일이 씀 (11): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/InboxPage/ taskDetail.types.ts, taskList.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ TaskStatTiles.tsx; ui:enums/ entity.enum.ts; ui:utils/ EntityIconUtils.tsx, EntityLinkUtils.ts, EntityNameUtils.ts, Fqn.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## TaskAssigneeSelect.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskActionCommentModal.tsx
- 이 파일이 씀 (10): ui-core:/ index.ts; ui-core:icons/ User01.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:enums/ entity.enum.ts, search.enum.ts; ui:hooks/ useSearchPicker.ts; ui:rest/ miscAPI.ts; ui:utils/ APIUtils.ts, EntityNameUtils.ts, EntityReferenceUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## TaskCommentRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskActivityTimeline.tsx
- 이 파일이 씀 (17): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Trash01.tsx; ui:components/common/CommentComposer/ CommentComposer.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, useConfirmDelete.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ tasksAPI.ts; ui:utils/ EntityNameUtils.ts, FeedUtilsPure.ts, TaskCommentUtils.ts, ToastUtils.ts

## TaskDetailHeader.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx
- 이 파일이 씀 (11): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ DotsVertical.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/discovery/personal-space/InboxPage/ taskDetail.types.ts, taskResolution.utils.ts, taskResolve.utils.ts
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:entity/teams/ user.json

## TaskDetailListValue.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailSummary.tsx
- 이 파일이 씀 (6): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/InboxPage/ taskDetail.types.ts

## TaskDetailPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersUserDetail.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui:components/discovery/personal-space/ inbox.constants.ts; ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx; ui:hooks/ useMyTasks.ts

## TaskDetailPanel.tsx
- 이 파일을 씀 (5): ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx; ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPage.tsx, TaskQueueBody.tsx; ui:pages/entity/tasks/TaskDetailsPage/ TaskDetailsPage.tsx; ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx
- 이 파일이 씀 (49): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:/ queryClient.ts; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.utils.ts; ui:components/Entity/Task/TaskReviewVotes/ TaskReviewVotes.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/common/CommentComposer/ CommentComposer.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, taskDetail.types.ts, taskDetail.utils.ts, taskResolution.utils.ts, taskResolve.utils.ts, taskTitle.utils.ts, useCurrentUserIds.ts, useIsScrolled.ts, useTaskAboutEntity.ts; ui:components/discovery/personal-space/InboxPage/components/ TaskActionCommentModal.tsx, TaskActivityTimeline.tsx, TaskAgentEvidence.tsx, TaskAssetCard.tsx, TaskDetailHeader.tsx, TaskDetailSkeleton.tsx, TaskDetailSummary.tsx, TaskTitle.tsx, TaskTransitionFormModal.tsx; ui:constants/ Task.constant.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ Axios.enum.ts, permissions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/useEntityPermissions/ permissionQueryKeys.ts, useEntityPermissions.ts; ui:rest/ taskFormSchemasAPI.ts, tasksAPI.ts; ui:utils/ EntityNameUtils.ts, ExtensionPointTypes.ts, OntologyExplorerClassBase.ts, StringUtils.ts, TaskListPureUtils.ts, TaskNavigationUtils.ts, TaskUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourcePermission.json; schema:entity/tasks/ task.json; schema:entity/teams/ user.json

## TaskDetailSkeleton.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx, TaskQueueBody.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx

## TaskDetailSummary.constants.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailSummary.tsx
- 이 파일이 씀 (3): ui-core:icons/ AlertCircle.tsx, InfoCircle.tsx; ui:components/discovery/personal-space/InboxPage/ taskDetail.types.ts

## TaskDetailSummary.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx
- 이 파일이 씀 (25): ui-core:components/application/owner/ owner-utils.ts; ui-core:components/base/avatar/ avatar-group.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Calendar.tsx, Clock.tsx, Columns03.tsx, Key01.tsx, Stars01.tsx, Tag01.tsx, Type01.tsx, User01.tsx, Users01.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, taskDetail.types.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityChangePanel.tsx, TaskDetailListValue.tsx, TaskDetailSummary.constants.ts; ui:hooks/ useApplicationStore.ts; ui:utils/ BlockEditorPureUtils.ts, EntityNameUtils.ts, FeedUtilsPure.ts

## TaskQueueBody.tsx
- 이 파일을 씀 (2): ui:components/activity-feed/ActivityFeed/ ActivityFeedTasks.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (24): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CheckCircle.tsx, FilterFunnel01.tsx, Inbox01.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoFilteredResultsPlaceholder.tsx, PermissionPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/InboxPage/ taskDetail.utils.ts, taskList.utils.ts, taskResolution.utils.ts, taskScope.utils.ts, useIsScrolled.ts; ui:components/discovery/personal-space/InboxPage/components/ InboxTaskListItem.tsx, InboxTaskListSkeleton.tsx, TaskDetailPanel.tsx, TaskDetailSkeleton.tsx, TaskTypeIcon.tsx; ui:enums/ Axios.enum.ts; ui:rest/ tasksAPI.ts

## TaskStatTiles.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskAssetCard.tsx
- 이 파일이 씀 (7): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/InboxPage/ taskDetail.types.ts, taskStatTiles.utils.ts

## TaskTitle.constants.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskTitle.tsx

## TaskTitle.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/components/ InboxTaskListItem.tsx, TaskDetailPanel.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui:components/discovery/personal-space/InboxPage/components/ ClampedText.tsx, TaskTitle.constants.ts, TaskTitleEntityBadge.tsx; ui:hooks/ useFirstLineEnd.ts

## TaskTitleEntityBadge.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskTitle.tsx
- 이 파일이 씀 (2): ui-core:components/base/badges/ badges.tsx; ui:components/discovery/personal-space/InboxPage/ taskList.utils.ts

## TaskTransitionFormModal.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx
- 이 파일이 씀 (8): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Loader/ Loader.tsx; ui:pages/TasksPage/shared/ TaskPayloadSchemaFields.tsx; ui:rest/ taskFormSchemasAPI.ts, tasksAPI.ts; ui:utils/ TaskFormSchemaUtils.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## TaskTypeIcon.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/components/ InboxTaskListItem.tsx, TaskQueueBody.tsx
- 이 파일이 씀 (9): ui-core:icons/ Alert.tsx, Archive.tsx, CheckCircle.tsx, File02.tsx, Key01.tsx, Star01.tsx, Tag01.tsx, Users01.tsx; ui:components/discovery/personal-space/InboxPage/ taskDetail.types.ts
