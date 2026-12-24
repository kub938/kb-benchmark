# openmetadata-ui/src/main/resources/ui/src/hooks/discovery/context-center

Context Center 훅. useFolderTreeFilter, useMemoryActionPermissions, useMemoryConflictReviews, useMemoryExtraction, useMemoryStatusReason.

## useFolderTreeFilter.ts
- 이 파일을 씀 (2): ui:components/ContextCenter/DocumentsView/ DocumentFolderView.component.tsx, DocumentsView.interface.ts
- 이 파일이 씀 (3): ui:constants/ ContextCenter.constants.ts; ui:rest/ assetAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ contextFile.json, folder.json

## useMemoryActionPermissions.ts
- 이 파일을 씀 (3): ui:components/ContextCenter/MemoriesView/ MemoriesView.component.tsx, MemoriesView.interface.ts; ui:pages/ContextCenterPage/ContextCenterMemoriesPage/ ContextCenterMemoriesPage.tsx
- 이 파일이 씀 (5): ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ permissions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/useEntityPermissions/ useBulkEntityPermissions.ts; ui:utils/ PermissionDerivation.ts
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## useMemoryConflictReviews.ts
- 이 파일을 씀 (1): ui:pages/ContextCenterPage/ContextCenterMemoriesPage/ ContextCenterMemoriesPage.tsx
- 이 파일이 씀 (2): ui:rest/ tasksAPI.ts; ui:utils/ ContextCenterQueryKeys.ts
- 쓰는 스키마 (2): schema:api/tasks/ createTask.json; schema:entity/tasks/ task.json

## useMemoryExtraction.ts
- 이 파일을 씀 (3): ui:components/ContextCenter/DocumentsView/ DocumentsView.component.tsx; ui:components/discovery/context-center/MemoryExtractionButton/ MemoryExtractionButton.tsx; ui:components/discovery/context-center/MemoryExtractionMenuItem/ MemoryExtractionMenuItem.tsx
- 이 파일이 씀 (7): ui:constants/ Auth.constants.ts, ContextCenter.constants.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ contextMemoryAPI.ts; ui:utils/ ContextCenterQueryKeys.ts, ToastUtils.ts; ui:utils/discovery/context-center/ memoryExtraction.utils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## useMemoryStatusReason.ts
- 이 파일을 씀 (2): ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.component.tsx; ui:components/ContextCenter/MemoriesView/ MemoriesView.component.tsx
- 이 파일이 씀 (4): ui:constants/ ContextCenter.constants.ts; ui:rest/ contextMemoryAPI.ts; ui:utils/ ContextCenterQueryKeys.ts, EntityNameUtils.ts
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ entityHistory.json
