# openmetadata-ui/src/main/resources/ui/src/hooks/discovery/context-center

Context Center 의 메모리 화면용 훅. useMemoryConflictReviews 는 관리자나 담당자별 열린 메모리 충돌 검토 목록을, useMemoryOntologyProposals 는 온톨로지 제안을 가져온다.

## useMemoryConflictReviews.ts
- 이 파일을 씀 (1): ui:pages/ContextCenterPage/ContextCenterMemoriesPage/ ContextCenterMemoriesPage.tsx
- 이 파일이 씀 (2): ui:rest/ tasksAPI.ts; ui:utils/ ContextCenterQueryKeys.ts
- 쓰는 스키마 (2): schema:api/tasks/ createTask.json; schema:entity/tasks/ task.json

## useMemoryOntologyProposals.ts
- 이 파일을 씀 (1): ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.component.tsx
- 이 파일이 씀 (3): ui:rest/ ontologyAPI.ts; ui:utils/ StringUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:api/data/ ontologyMemoryProposalStatus.json
