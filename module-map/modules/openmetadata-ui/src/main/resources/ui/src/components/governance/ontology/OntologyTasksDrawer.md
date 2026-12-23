# openmetadata-ui/src/main/resources/ui/src/components/governance/ontology/OntologyTasksDrawer

온톨로지 작업(task) 서랍. OntologyTasksDrawer 가 목록을, OntologyTaskDetail 이 상세를, OntologyTaskThread 가 검토 결정과 댓글 스레드(buildThreadEntries)를 보여 준다.

## OntologyTaskDetail.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyTasksDrawer/ OntologyTasksDrawer.tsx
- 이 파일이 씀 (10): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/InboxPage/ taskResolve.utils.ts; ui:components/governance/ontology/OntologyReviewPanel/ OntologyReviewPanel.tsx; ui:components/governance/ontology/OntologyTasksDrawer/ OntologyTaskThread.utils.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (3): schema:api/data/ ontologyReleaseReview.json; schema:entity/data/ ontologyRelease.json; schema:entity/tasks/ task.json

## OntologyTaskThread.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyTasksDrawer/ OntologyTasksDrawer.tsx
- 이 파일이 씀 (4): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/governance/ontology/OntologyTasksDrawer/ OntologyTaskThread.utils.ts
- 쓰는 스키마 (3): schema:api/data/ ontologyReleaseReview.json; schema:entity/tasks/ task.json; schema:type/ ontologyReleaseEvent.json

## OntologyTaskThread.utils.ts
- 이 파일을 씀 (2): ui:components/governance/ontology/OntologyTasksDrawer/ OntologyTaskDetail.tsx, OntologyTaskThread.tsx
- 이 파일이 씀 (1): ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (3): schema:api/data/ ontologyReleaseReview.json; schema:entity/tasks/ task.json; schema:type/ ontologyReleaseEvent.json

## OntologyTasksDrawer.tsx
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (20): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/InboxPage/ taskResolve.utils.ts; ui:components/governance/ontology/OntologyReviewBanner/ OntologyReviewBanner.tsx; ui:components/governance/ontology/OntologyTasksDrawer/ OntologyTaskDetail.tsx, OntologyTaskThread.tsx; ui:enums/ permissions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ ontologyAPI.ts, permissionAPI.ts, tasksAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts
- 쓰는 스키마 (3): schema:api/data/ ontologyReleaseReview.json; schema:entity/data/ ontologyRelease.json; schema:entity/tasks/ task.json
