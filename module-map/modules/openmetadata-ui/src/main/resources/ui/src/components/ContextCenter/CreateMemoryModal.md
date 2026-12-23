# openmetadata-ui/src/main/resources/ui/src/components/ContextCenter/CreateMemoryModal

컨텍스트 센터의 메모리 생성·수정 모달 CreateMemoryModal. 연결 자산 선택과 submitMemoryCreate, submitMemoryUpdate 저장 로직이 있다.

## CreateMemoryModal.component.tsx
- 이 파일을 씀 (2): ui:components/ContextCenter/ExtractedMemoriesCard/ ExtractedMemoriesCard.component.tsx; ui:pages/ContextCenterPage/ContextCenterMemoriesPage/ ContextCenterMemoriesPage.tsx
- 이 파일이 씀 (52): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/application/modals/ modal.tsx; ui-core:components/application/tag/ classification-tag.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Database01.tsx, FileLock02.tsx, InfoCircle.tsx, Lightbulb03.tsx, Lock01.tsx, Plus.tsx, Share07.tsx, XClose.tsx; ui:/ queryClient.ts; ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.interface.ts, CreateMemoryModal.utils.ts; ui:components/DataAssets/DataAssetAsyncSelectList/ DataAssetAsyncSelectList.interface.ts; ui:components/DataAssets/DataAssetSelectList/ DataAssetSelectList.tsx; ui:components/Tag/TagSelector/ TagSelector.tsx; ui:components/common/MarkdownEditor/ markdownComponents.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/discovery/context-center/MemoryDerivedOntology/ MemoryDerivedOntology.tsx, MemoryDerivedOntology.utils.ts; ui:constants/ ContextCenter.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts, search.enum.ts; ui:hooks/discovery/context-center/ useMemoryOntologyProposals.ts; ui:rest/ contextMemoryAPI.ts; ui:utils/ ContextCenterClassBase.ts, ContextCenterQueryKeys.ts, EntityIconUtils.tsx, EntityNameUtils.ts, PermissionsUtils.ts, SearchClassBase.ts, StringUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:entity/policies/ policy.json

## CreateMemoryModal.interface.ts
- 이 파일을 씀 (2): ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.component.tsx, CreateMemoryModal.utils.ts
- 이 파일이 씀 (2): ui-core:components/application/form-field/ form-field.types.ts; ui:components/DataAssets/DataAssetAsyncSelectList/ DataAssetAsyncSelectList.interface.ts
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## CreateMemoryModal.utils.ts
- 이 파일을 씀 (1): ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.component.tsx
- 이 파일이 씀 (8): ui:/ queryClient.ts; ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.interface.ts; ui:components/DataAssets/DataAssetAsyncSelectList/ DataAssetAsyncSelectList.interface.ts; ui:constants/ ContextCenter.constants.ts, constants.ts; ui:rest/ contextMemoryAPI.ts; ui:utils/ ContextCenterQueryKeys.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json
