# openmetadata-ui/src/main/resources/ui/src/components/Entity/Task/TaskTab

태스크 상세 탭 TaskTabNew 컴포넌트. 태스크 내용과 담당자 목록(처음 몇 명만 표시)을 그리고 TaskTabProps 를 받는다.

## TaskTab.interface.ts
- 이 파일을 씀 (1): ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ tasksAPI.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ table.json

## TaskTabNew.component.tsx
- 이 파일을 씀 (4): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx; ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx
- 이 파일이 씀 (39): ui-core:components/application/owner/ owner.tsx; ui:components/ActivityFeed/ActivityFeedCardNew/ CommentCard.component.tsx; ui:components/ActivityFeed/ActivityFeedEditor/ ActivityFeedEditorNew.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Entity/Task/TaskTab/ TaskTab.interface.ts; ui:components/Entity/Task/TaskTabIncidentManagerHeader/ TasktabIncidentManagerHeaderNewFromTask.tsx; ui:components/common/IconButtons/ EditIconButton.tsx; ui:components/common/InlineEdit/ InlineEdit.component.tsx; ui:components/common/PopOverCard/ EntityPopOverCard.tsx, UserPopOverCard.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts; ui:constants/ Task.constant.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:pages/TasksPage/shared/ Assignees.tsx, FeedbackApprovalTask.tsx, TaskPayloadSchemaFields.tsx; ui:rest/ incidentManagerAPI.ts, taskFormSchemasAPI.ts, tasksAPI.ts; ui:utils/ EntityLink.ts, EntityNameUtils.ts, FqnUtils.ts, PermissionsUtils.ts, RouterUtils.ts, StringUtils.ts, TaskActionUtils.ts, TaskAssigneeUtils.ts, TaskCommentUtils.ts, TaskFormSchemaUtils.ts, TaskNavigationUtils.ts, TaskPayloadUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (5): schema:entity/ type.json; schema:entity/policies/ policy.json; schema:entity/tasks/ task.json; schema:tests/ testCaseResolutionStatus.json; schema:type/ dataAccessRequestPayload.json
