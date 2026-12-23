# openmetadata-ui/src/main/resources/ui/src/pages/TasksPage/UpdateDescriptionPage

설명 변경 요청 작업을 처리하는 UpdateDescriptionPage. 현재 설명과 제안 설명을 비교하고 수정해 작업을 반영한다.

## UpdateDescriptionPage.tsx
- 설명: 설명 변경 요청 페이지. 쿼리의 field, value 에서 따옴표를 벗긴 value 를 `.` 으로 split 해 getColumnObjectByPath 로 현재 설명을 찾는다. 점이 든 컬럼 이름은 매치되지 않는다. 작업 경로는 buildTaskFieldPath 로 만든다.
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (28): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.interface.ts; ui:components/common/Loader/ Loader.tsx; ui:constants/ char.constants.ts, regex.constants.ts; ui:enums/ entity.enum.ts; ui:hoc/ withPageLayout.tsx; ui:hooks/ useFqn.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:pages/TasksPage/shared/ Assignees.tsx, TaskFormLayout.tsx, TaskPayloadSchemaFields.tsx; ui:rest/ taskFormSchemasAPI.ts, tasksAPI.ts; ui:utils/ EntityPureUtils.ts, EntityUtilClassBase.ts, TaskAssigneeUtils.ts, TaskEntityFetchUtils.ts, TaskFieldPathUtils.ts, TaskFieldUtils.ts, TaskFormSchemaUtils.ts, ToastUtils.ts, useRequiredParams.ts
- 쓰는 스키마 (1): schema:entity/data/ glossary.json
