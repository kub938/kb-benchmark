# openmetadata-ui/src/main/resources/ui/src/components/Entity/Task/TaskTab

태스크 상세 탭(TaskTabNew). 담당자와 소유 여부, 편집 권한, 워크플로 태스크 처리 권한을 계산하고 TaskActionSplitButton 으로 승인과 거절 동작을 낸다.

## TaskActionSplitButton.tsx
- 이 파일을 씀 (1): ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx
- 이 파일이 씀 (3): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ ChevronDown.tsx

## TaskTab.interface.ts
- 이 파일을 씀 (1): ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ tasksAPI.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ table.json

## TaskTab.utils.ts
- 이 파일을 씀 (2): ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/PendingChanges/ReviewPendingChanges/ ReviewPendingChangesModal.component.tsx
- 이 파일이 씀 (2): ui:utils/ RouterUtils.ts, SettingsModalLinkUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/tasks/ task.json

## TaskTabNew.component.tsx
- 이 파일을 씀 (4): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx; ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx
- 이 파일이 씀 (76): ui-core:components/application/form-field/ form-item-label.tsx; ui-core:components/application/modals/ modal.tsx; ui-core:components/application/owner/ owner.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/input/ hint-text.tsx, input.tsx; ui-core:components/base/skeleton/ skeleton-paragraph.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ AppRdfInferenceMaterialization.tsx, Assignees.tsx, Column.tsx, Database01.tsx, Edit01.tsx, Key01.tsx, Plus.tsx, SuccessfulTests.tsx, Ticket.tsx, TotalOccurrences.tsx, User01.tsx, Version.tsx; ui-core:icons-static/ types.ts; ui:components/ActivityFeed/ActivityFeedCardNew/ CommentCard.component.tsx; ui:components/ActivityFeed/ActivityFeedEditor/ ActivityFeedEditorNew.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Entity/Task/LifecycleApprovalCard/ LifecycleApprovalCard.tsx, LifecycleApprovalCard.utils.ts; ui:components/Entity/Task/MetadataCompletionTask/ MetadataCompletionTask.tsx, MetadataCompletionTask.utils.ts; ui:components/Entity/Task/TaskReviewVotes/ TaskReviewVotes.tsx; ui:components/Entity/Task/TaskTab/ TaskActionSplitButton.tsx, TaskTab.interface.ts, TaskTab.utils.ts; ui:components/Entity/Task/TaskTabIncidentManagerHeader/ TasktabIncidentManagerHeaderNewFromTask.tsx; ui:components/PendingChanges/ChangeRequestChanges/ ChangeRequestChangesById.component.tsx; ui:components/common/InlineEdit/ InlineEdit.component.tsx; ui:components/common/PopOverCard/ EntityPopOverCard.tsx, UserPopOverCard.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts; ui:components/discovery/personal-space/InboxPage/ taskList.utils.ts, taskResolve.utils.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:pages/TasksPage/shared/ Assignees.tsx, FeedbackApprovalTask.tsx, TaskPayloadSchemaFields.tsx; ui:rest/ incidentManagerAPI.ts, taskFormSchemasAPI.ts, tasksAPI.ts; ui:utils/ EntityDiffUtils.tsx, EntityNameUtils.ts, FqnUtils.ts, OntologyExplorerClassBase.ts, PermissionsUtils.ts, ProposedChangesUtils.ts, RouterUtils.ts, StringUtils.ts, TaskActionUtils.ts, TaskAssigneeUtils.ts, TaskCommentUtils.ts, TaskFieldPathUtils.ts, TaskFormSchemaUtils.ts, TaskNavigationUtils.ts, TaskPayloadUtils.ts, TaskUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (5): schema:entity/ type.json; schema:entity/policies/ policy.json; schema:entity/tasks/ task.json; schema:tests/ testCaseResolutionStatus.json; schema:type/ dataAccessRequestPayload.json
