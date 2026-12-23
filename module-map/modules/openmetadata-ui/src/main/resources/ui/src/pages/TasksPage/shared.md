# openmetadata-ui/src/main/resources/ui/src/pages/TasksPage/shared

작업(Task) 페이지 공용 컴포넌트. 담당자(Assignees), 설명과 태그 제안 탭, 변경 비교(DiffViewNew, TagsDiffView), 승인 피드백, 폼 레이아웃과 페이로드 스키마 필드를 담는다.

## Assignees.tsx
- 이 파일을 씀 (6): ui:components/DataQuality/TestCaseStatusModal/ TestCaseStatusModal.component.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:pages/TasksPage/RequestDescriptionPage/ RequestDescriptionPage.tsx; ui:pages/TasksPage/RequestTagPage/ RequestTagPage.tsx; ui:pages/TasksPage/UpdateDescriptionPage/ UpdateDescriptionPage.tsx; ui:pages/TasksPage/UpdateTagPage/ UpdateTagPage.tsx
- 이 파일이 씀 (5): ui-core:/ index.ts; ui-core:components/base/autocomplete/ autocomplete.tsx; ui-core:components/base/avatar/ avatar.tsx; ui-core:icons/ Users01.tsx; ui:pages/TasksPage/ TasksPage.interface.ts

## DescriptionTabs.tsx
- 이 파일을 씀 (2): ui:pages/TasksPage/shared/ DescriptionTaskFromTask.tsx, TaskPayloadSchemaFields.tsx
- 이 파일이 씀 (10): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:pages/TasksPage/shared/DiffView/ DiffView.tsx; ui:utils/ BlockEditorPureUtils.ts, TaskPayloadUtils.ts

## DescriptionTaskFromTask.tsx
- 이 파일을 씀 (1): ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx
- 이 파일이 씀 (6): ui-core:components/foundations/ typography.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:pages/TasksPage/shared/ DescriptionTabs.tsx, DiffViewNew.tsx; ui:rest/ tasksAPI.ts; ui:utils/ TaskPayloadUtils.ts

## DiffViewNew.tsx
- 이 파일을 씀 (1): ui:pages/TasksPage/shared/ DescriptionTaskFromTask.tsx
- 이 파일이 씀 (3): ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/RichTextEditor/ TaskDescriptionPreviewer.tsx

## FeedbackApprovalTask.tsx
- 이 파일을 씀 (1): ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx
- 이 파일이 씀 (16): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Clock.tsx, CpuChip02.tsx, Database01.tsx, Flag04.tsx, MessageTextSquare01.tsx, UsersRight.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewNew.tsx; ui:enums/ entity.enum.ts; ui:rest/ tasksAPI.ts; ui:utils/ EntityLink.ts, RouterUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:type/ recognizerFeedback.json

## TagSuggestion.tsx
- 이 파일을 씀 (3): ui:pages/TasksPage/shared/ TagsTabs.tsx, TagsTaskFromTask.tsx, TaskPayloadSchemaFields.tsx
- 이 파일이 씀 (3): ui:components/common/AsyncSelectList/ AsyncSelectList.interface.ts, AsyncSelectList.tsx; ui:utils/ TagClassBase.ts
- 쓰는 스키마 (2): schema:entity/data/ container.json; schema:type/ tagLabel.json

## TagsDiffView.tsx
- 이 파일을 씀 (2): ui:pages/TasksPage/shared/ TagsTabs.tsx, TagsTaskFromTask.tsx
- 이 파일이 씀 (1): ui-core:components/base/badges/ badges.tsx
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## TagsTabs.tsx
- 이 파일을 씀 (2): ui:pages/TasksPage/shared/ TagsTaskFromTask.tsx, TaskPayloadSchemaFields.tsx
- 이 파일이 씀 (5): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badges.tsx; ui:pages/TasksPage/ TasksPage.interface.ts; ui:pages/TasksPage/shared/ TagSuggestion.tsx, TagsDiffView.tsx
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## TagsTaskFromTask.tsx
- 이 파일을 씀 (1): ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx
- 이 파일이 씀 (7): ui-core:components/foundations/ typography.tsx; ui:pages/TasksPage/shared/ TagSuggestion.tsx, TagsDiffView.tsx, TagsTabs.tsx; ui:rest/ tasksAPI.ts; ui:utils/ TaskActionUtils.ts, TaskPayloadUtils.ts
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## TaskFormLayout.tsx
- 이 파일을 씀 (4): ui:pages/TasksPage/RequestDescriptionPage/ RequestDescriptionPage.tsx; ui:pages/TasksPage/RequestTagPage/ RequestTagPage.tsx; ui:pages/TasksPage/UpdateDescriptionPage/ UpdateDescriptionPage.tsx; ui:pages/TasksPage/UpdateTagPage/ UpdateTagPage.tsx
- 이 파일이 씀 (11): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:enums/ entity.enum.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:utils/ TaskEntityFetchUtils.ts

## TaskPayloadSchemaFields.tsx
- 이 파일을 씀 (7): ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/discovery/personal-space/InboxPage/components/ TaskTransitionFormModal.tsx; ui:pages/TaskFormSettingsPage/components/ TaskFormBuilderSection.tsx; ui:pages/TasksPage/RequestDescriptionPage/ RequestDescriptionPage.tsx; ui:pages/TasksPage/RequestTagPage/ RequestTagPage.tsx; ui:pages/TasksPage/UpdateDescriptionPage/ UpdateDescriptionPage.tsx; ui:pages/TasksPage/UpdateTagPage/ UpdateTagPage.tsx
- 이 파일이 씀 (19): ui-core:/ index.ts; ui-core:components/application/form-field/ form-item-label.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons-static/ types.ts; ui:components/common/RichTextEditor/ RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:pages/TasksPage/shared/ DescriptionTabs.tsx, TagSuggestion.tsx, TagsTabs.tsx; ui:rest/ taskFormSchemasAPI.ts, tasksAPI.ts; ui:utils/ TaskPayloadUtils.ts
- 쓰는 스키마 (1): schema:type/ tagLabel.json
