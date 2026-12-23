# openmetadata-ui/src/main/resources/ui/src/components/ContextCenter/DocumentsView

Context Center 의 문서 보기 화면. DocumentsView, DocumentFolderView 가 폴더별 파일 목록을 보여 주고 DocumentPreviewPanel 이 선택한 문서를 미리 본다.

## DocumentFolderView.component.tsx
- 이 파일을 씀 (1): ui:pages/ContextCenterPage/ContextCenterDocumentsPage/ ContextCenterDocumentsPage.tsx
- 이 파일이 씀 (18): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ dot-icon.tsx, typography.tsx; ui-core:icons/ Plus.tsx; ui:/ queryClient.ts; ui:components/ContextCenter/CreateFolderModal/ CreateFolderModal.component.tsx; ui:components/ContextCenter/DocumentsView/ DocumentsView.interface.ts; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:constants/ ContextCenter.constants.ts; ui:rest/ assetAPI.ts; ui:utils/ ContextCenterQueryKeys.ts, EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ contextFile.json, folder.json

## DocumentPreviewPanel.component.tsx
- 이 파일을 씀 (1): ui:pages/ContextCenterPage/ContextCenterDocumentsPage/ ContextCenterDocumentsPage.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ XClose.tsx; ui:components/ContextCenter/DocumentStatusBadge/ DocumentStatusBadge.component.tsx; ui:components/ContextCenter/DocumentsView/ DocumentsView.interface.ts; ui:components/ContextCenter/ExtractedMemoriesCard/ ExtractedMemoriesCard.component.tsx; ui:components/CopyLinkButton/ CopyLinkButton.component.tsx; ui:utils/ ContextCenterPureUtils.ts, EntityNameUtils.ts; ui:utils/date-time/ DateTimeUtils.ts

## DocumentsView.component.tsx
- 이 파일을 씀 (1): ui:pages/ContextCenterPage/ContextCenterDocumentsPage/ ContextCenterDocumentsPage.tsx
- 이 파일이 씀 (27): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ dot-icon.tsx, typography.tsx; ui-core:icons/ Check.tsx, ChevronRight.tsx, Eye.tsx, Share07.tsx; ui:components/ContextCenter/DocumentStatusBadge/ DocumentStatusBadge.component.tsx; ui:components/ContextCenter/DocumentsView/ DocumentsView.interface.ts; ui:components/CopyLinkButton/ CopyLinkButton.component.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoSearchResultsPlaceholder.tsx; ui:components/common/FilePreviewer/ FilePreviewer.types.ts, FilePreviewer.utils.ts; ui:components/common/UserSelectableList/ UserSelectableList.component.tsx; ui:rest/ assetAPI.ts; ui:utils/ ContextCenterPureUtils.ts, EntityNameUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/context/ contextMemory.json

## DocumentsView.interface.ts
- 이 파일을 씀 (4): ui:components/ContextCenter/DocumentsView/ DocumentFolderView.component.tsx, DocumentPreviewPanel.component.tsx, DocumentsView.component.tsx; ui:pages/ContextCenterPage/ContextCenterDocumentsPage/ ContextCenterDocumentsPage.tsx
- 쓰는 스키마 (2): schema:entity/data/ contextFile.json, folder.json
