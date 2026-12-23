# openmetadata-ui/src/main/resources/ui/src/pages/TasksPage/UpdateDescriptionPage

설명 변경 요청 작업을 처리하는 UpdateDescriptionPage. 현재 설명과 제안 설명을 비교하고 수정해 작업을 반영한다.

## UpdateDescriptionPage.tsx
- 설명: 컬럼 설명 변경 요청 화면. value 쿼리에서 바깥 따옴표를 벗기고 '.' 로 단순 split 해 getColumnObjectByPath 에 넘겨 현재 설명을 구한다. 점이 든 컬럼은 찾지 못해 엔티티 설명으로 대체된다. about 은 getEntityFeedLink 로 만든 테이블 단위 링크이고 컬럼은 payload.fieldPath 에 담긴다.
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (28): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.interface.ts; ui:components/common/Loader/ Loader.tsx; ui:constants/ char.constants.ts, regex.constants.ts; ui:enums/ entity.enum.ts; ui:hoc/ withPageLayout.tsx; ui:hooks/ useFqn.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:pages/TasksPage/shared/ Assignees.tsx, TaskFormLayout.tsx, TaskPayloadSchemaFields.tsx; ui:rest/ taskFormSchemasAPI.ts, tasksAPI.ts; ui:utils/ EntityPureUtils.ts, EntityUtilClassBase.ts, TaskAssigneeUtils.ts, TaskEntityFetchUtils.ts, TaskFieldPathUtils.ts, TaskFieldUtils.ts, TaskFormSchemaUtils.ts, ToastUtils.ts, useRequiredParams.ts
- 쓰는 스키마 (1): schema:entity/data/ glossary.json
