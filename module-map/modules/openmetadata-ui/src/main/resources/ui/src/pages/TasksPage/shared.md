# openmetadata-ui/src/main/resources/ui/src/pages/TasksPage/shared

태스크 페이지 공용 컴포넌트. 담당자 선택(Assignees), 설명·태그 요청 탭, DiffViewNew 와 TagsDiffView 차이 보기, 승인 태스크, TaskPayloadSchemaFields 를 둔다.

## Assignees.tsx
- 이 파일을 씀 (7): ui:components/DataQuality/TestCaseStatusModal/ TestCaseStatusModal.component.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/IncidentManager/ IncidentManager.component.tsx; ui:pages/TasksPage/RequestDescriptionPage/ RequestDescriptionPage.tsx; ui:pages/TasksPage/RequestTagPage/ RequestTagPage.tsx; ui:pages/TasksPage/UpdateDescriptionPage/ UpdateDescriptionPage.tsx; ui:pages/TasksPage/UpdateTagPage/ UpdateTagPage.tsx
- 이 파일이 씀 (4): ui:components/common/UserTag/ UserTag.component.tsx, UserTag.interface.ts; ui:enums/ user.enum.ts; ui:pages/TasksPage/ TasksPage.interface.ts

## DescriptionTabs.tsx
- 이 파일을 씀 (2): ui:pages/TasksPage/shared/ DescriptionTaskFromTask.tsx, TaskPayloadSchemaFields.tsx
- 이 파일이 씀 (8): ui-core:components/application/tabs/ tabs.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:pages/TasksPage/shared/DiffView/ DiffView.tsx; ui:utils/ BlockEditorPureUtils.ts, TaskPayloadUtils.ts

## DescriptionTaskFromTask.tsx
- 이 파일을 씀 (1): ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx
- 이 파일이 씀 (5): ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:pages/TasksPage/shared/ DescriptionTabs.tsx, DiffViewNew.tsx; ui:rest/ tasksAPI.ts; ui:utils/ TaskPayloadUtils.ts

## DiffViewNew.tsx
- 이 파일을 씀 (1): ui:pages/TasksPage/shared/ DescriptionTaskFromTask.tsx
- 이 파일이 씀 (1): ui:components/common/RichTextEditor/ TaskDescriptionPreviewer.tsx

## FeedbackApprovalTask.tsx
- 이 파일을 씀 (1): ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx
- 이 파일이 씀 (11): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewNew.tsx; ui:enums/ entity.enum.ts; ui:rest/ tasksAPI.ts; ui:utils/ EntityLink.ts, EntityNameUtils.ts, RouterUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:type/ recognizerFeedback.json

## TagSuggestion.tsx
- 이 파일을 씀 (5): ui:pages/TasksPage/shared/ TagsTabs.tsx, TagsTaskFromTask.tsx, TaskPayloadSchemaFields.tsx; ui:utils/ formUtils.tsx; ui:utils/CSV/ CSVUtilsClassBase.tsx
- 이 파일이 씀 (3): ui:components/common/AsyncSelectList/ AsyncSelectList.interface.ts, AsyncSelectList.tsx; ui:utils/ TagClassBase.ts
- 쓰는 스키마 (2): schema:entity/data/ container.json; schema:type/ tagLabel.json

## TagsDiffView.tsx
- 이 파일을 씀 (2): ui:pages/TasksPage/shared/ TagsTabs.tsx, TagsTaskFromTask.tsx
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## TagsTabs.tsx
- 이 파일을 씀 (2): ui:pages/TasksPage/shared/ TagsTaskFromTask.tsx, TaskPayloadSchemaFields.tsx
- 이 파일이 씀 (4): ui-core:components/application/tabs/ tabs.tsx; ui:pages/TasksPage/ TasksPage.interface.ts; ui:pages/TasksPage/shared/ TagSuggestion.tsx, TagsDiffView.tsx
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## TagsTaskFromTask.tsx
- 이 파일을 씀 (1): ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx
- 이 파일이 씀 (5): ui:pages/TasksPage/shared/ TagSuggestion.tsx, TagsDiffView.tsx, TagsTabs.tsx; ui:rest/ tasksAPI.ts; ui:utils/ TaskPayloadUtils.ts
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## TaskPayloadSchemaFields.tsx
- 이 파일을 씀 (6): ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:pages/TaskFormSettingsPage/components/ TaskFormBuilderSection.tsx; ui:pages/TasksPage/RequestDescriptionPage/ RequestDescriptionPage.tsx; ui:pages/TasksPage/RequestTagPage/ RequestTagPage.tsx; ui:pages/TasksPage/UpdateDescriptionPage/ UpdateDescriptionPage.tsx; ui:pages/TasksPage/UpdateTagPage/ UpdateTagPage.tsx
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:pages/TasksPage/shared/ DescriptionTabs.tsx, TagSuggestion.tsx, TagsTabs.tsx; ui:rest/ taskFormSchemasAPI.ts, tasksAPI.ts
- 쓰는 스키마 (1): schema:type/ tagLabel.json
