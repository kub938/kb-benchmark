# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/InboxPage/components

인박스의 활동 카드와 작업 상세 컴포넌트 모음. ActivityDetailDrawer, ActivityFeedItem, TaskDetailPanel, TaskOverview, TaskActionCommentModal, TaskActivityTimeline, 날짜 필터 등이 있다.

## ActivityDetailDrawer.interface.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ ActivityDetailDrawer.utils.ts

## ActivityDetailDrawer.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx
- 이 파일이 씀 (21): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui:components/ActivityFeed/ActivityFeedEditor/ ActivityFeedEditorNew.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, useFeedDeleteAccess.ts; ui:components/discovery/personal-space/InboxPage/components/ InboxCommentComposer.tsx; ui:hooks/ useApplicationStore.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:rest/ conversationsAPI.ts; ui:utils/ EntityNameUtils.ts, FeedUtilsPure.ts, SearchClassBase.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:entity/policies/accessControl/ resourcePermission.json

## ActivityDetailDrawer.utils.ts
- 이 파일이 씀 (4): ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityDetailDrawer.interface.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (3): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:entity/policies/accessControl/ resourcePermission.json

## ActivityFeedItem.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx
- 이 파일이 씀 (15): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/ActivityFeed/Reactions/ Reactions.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts; ui:enums/ reactions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:utils/ EntityNameUtils.ts, FeedUtilsPure.ts, SearchClassBase.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:type/ reaction.json

## ActivitySkeleton.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx

## InboxCommentComposer.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/components/ ActivityDetailDrawer.tsx, TaskDetailPanel.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui:components/ActivityFeed/ActivityFeedEditor/ ActivityFeedEditorNew.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:hooks/ useApplicationStore.ts

## InboxDateFilter.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/ InboxContent.tsx; ui:components/discovery/personal-space/InboxPage/components/ InboxFilterBar.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/DatePickerMenu/ DatePickerMenu.component.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts; ui:utils/date-time/ DateTimeUtils.ts

## InboxFilterBar.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (3): ui-core:components/base/box/ box.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ InboxDateFilter.tsx

## InboxTaskListItem.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (7): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, taskList.utils.ts, taskTitle.utils.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## InboxTaskListSkeleton.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx

## TaskActionCommentModal.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx
- 이 파일이 씀 (6): ui-core:/ index.ts; ui-core:components/application/modals/ modal.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/InboxPage/components/ TaskAssigneeSelect.tsx
- 쓰는 스키마 (2): schema:entity/ type.json; schema:tests/ testCaseResolutionStatus.json

## TaskActivityTimeline.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/tasks/ task.json

## TaskAssigneeSelect.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskActionCommentModal.tsx
- 이 파일이 씀 (8): ui-core:/ index.ts; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:enums/ entity.enum.ts, search.enum.ts; ui:rest/ miscAPI.ts; ui:utils/ APIUtils.ts, EntityNameUtils.ts, EntityReferenceUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## TaskDetailPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (38): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Delete.tsx, Edit.tsx; ui:components/ActivityFeed/ActivityFeedEditor/ ActivityFeedEditorNew.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/discovery/personal-space/InboxPage/ taskResolution.utils.ts, taskResolve.utils.ts, taskTitle.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ InboxCommentComposer.tsx, TaskActionCommentModal.tsx, TaskActivityTimeline.tsx, TaskDetailSkeleton.tsx, TaskOverview.tsx; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:pages/IncidentManager/ IncidentManager.interface.ts; ui:rest/ taskFormSchemasAPI.ts, tasksAPI.ts; ui:utils/ EntityNameUtils.ts, FeedUtilsPure.ts, RouterUtils.ts, StringUtils.ts, TaskCommentUtils.ts, TaskFormSchemaUtils.ts, TaskNavigationUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourcePermission.json; schema:entity/tasks/ task.json; schema:entity/teams/ user.json

## TaskDetailSkeleton.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx

## TaskOverview.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/InboxPage/ taskResolution.utils.ts; ui:utils/ EntityNameUtils.ts, ExtensionPointTypes.ts, FeedUtilsPure.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json
