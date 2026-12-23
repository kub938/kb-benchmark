# 영역: ai-context-mcp

컨텍스트 센터의 문서, 메모리, 페르소나 AI 컨텍스트와 지식 센터 페이지를 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/ContextCenter/ArchiveView
컨텍스트 센터의 보관(Archive) 항목 목록 화면 ArchiveView 컴포넌트. ArchiveItem 과 ArchiveItemType 으로 항목을 나타낸다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ArchiveView.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/foundations, ui:pages/ContextCenterPage/ContextCenterArchivePage, ui-core:

## ui:components/ContextCenter/ArticleDetailHeader
컨텍스트 센터 문서(Article) 상세 화면 상단 헤더 ArticleDetailHeader 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ArticleDetailHeader.component.tsx, ArticleDetailHeader.interface.ts); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:hooks, ui-core:components/base/buttons

## ui:components/ContextCenter/ArticleVersionHeader
컨텍스트 센터 문서(Article) 버전 화면 상단 헤더 ArticleVersionHeader 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ArticleVersionHeader.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/page-layout, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/ContextCenter/ArticlesListToolbar
컨텍스트 센터 문서(Articles) 목록 상단 툴바 ArticlesListToolbar.
- 파일 1개
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/dropdown

## ui:components/ContextCenter/ContextCenterHeader
컨텍스트 센터 화면 상단 헤더 ContextCenterHeader 컴포넌트와 ContextCenterHeaderProps 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextCenterHeader.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:pages/ContextCenterPage/ContextCenterAIContextPage, ui:utils, ui-core:components/application/breadcrumbs

## ui:components/ContextCenter/ContextCenterLayout
컨텍스트 센터 페이지 공통 레이아웃 ContextCenterLayout과 레이아웃 훅 useContextCenterPageLayout.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextCenterLayout.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:utils, ui:components/platform/ai-shell, ui:pages/ContextCenterPage/ContextCenterAIContextPage

## ui:components/ContextCenter/ContextKnowledgePillarCard
컨텍스트 센터 대시보드의 지식 축(Pillar) 카드 ContextKnowledgePillarCard. 최근 항목과 PillarTone 을 보여 주며 로딩용 Skeleton 도 있다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextKnowledgePillarCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/foundations, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/card

## ui:components/ContextCenter/ContextSimplePillarCard
컨텍스트 센터 대시보드의 단순 축(Pillar) 카드 ContextSimplePillarCard. 비었을 때 보이는 행동 버튼(EmptyAction)을 지원한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextSimplePillarCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/skeleton, ui-core:components/foundations

## ui:components/ContextCenter/CreateFolderModal
컨텍스트 센터에서 새 폴더 이름을 입력받는 CreateFolderModal 모달 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CreateFolderModal.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui-core:components/application/modals, ui-core:components/base/buttons, ui-core:components/base/input

## ui:components/ContextCenter/CreateMemoryModal
컨텍스트 센터의 메모리 생성·수정 모달 CreateMemoryModal. 연결 자산 선택과 submitMemoryCreate, submitMemoryUpdate 저장 로직이 있다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(CreateMemoryModal.component.tsx, CreateMemoryModal.interface.ts, CreateMemoryModal.utils.ts); 새 이름: getQueryTableFqn, getLinkedAssetPath, canDecideMemoryStatus, getSuccessorSearch, hasMemoryChangedSince
- 이어진 모듈: ui:utils, ui-core:icons, ui-core:components/application/form-field, ui:constants

## ui:components/ContextCenter/DashboardFoldersCard
컨텍스트 센터 대시보드에서 폴더 목록을 보여 주는 DashboardFoldersCard 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DashboardFoldersCard.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui-core:icons, ui:utils, ui-core:

## ui:components/ContextCenter/DocumentStatusBadge
컨텍스트 센터 문서 처리 상태를 배지로 나타내는 DocumentStatusBadge 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DocumentStatusBadge.component.tsx, DocumentStatusBadge.interface.ts); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:components/ContextCenter/DocumentsView, ui-core:components/base/badges, ui-core:components/base/tooltip

## ui:components/ContextCenter/DocumentsView
Context Center 의 문서 보기 화면. DocumentsView, DocumentFolderView 가 폴더별 파일 목록을 보여 주고 DocumentPreviewPanel 이 선택한 문서를 미리 본다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(DocumentFolderView.component.tsx, DocumentPreviewPanel.component.tsx, DocumentsView.component.tsx, DocumentsView.interface.ts); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, schema:entity/data, ui-core:components/base/buttons

## ui:components/ContextCenter/DocumentsView/FilePreviewModal
Context Center 문서 보기의 파일 미리보기 모달. FilePreviewModal과 FilePreviewModalProps 타입을 둔다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui-core:components/application/modals, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/ContextCenter/ExtractedMemoriesCard
컨텍스트 센터의 추출된 메모리 카드 ExtractedMemoriesCard. 문서에서 추출한 메모리의 승인 대기 건수와 표시 상태를 보여 주고 canApproveExtractedMemories 가 승인 가능 여부를 판단한다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:api/context, schema:entity/context, schema:entity/teams

## ui:components/ContextCenter/MemoriesView
Context Center 의 메모리 목록 화면. MemoriesView 가 MemoryFilterTab 필터와 MemorySortBy 정렬로 메모리를 보여 주고 MemoryActions 를 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MemoriesView.component.tsx, MemoriesView.interface.ts); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:hooks/discovery/context-center, schema:entity/context

## ui:components/ContextCenter/PersonaAIContext
페르소나별 AI 컨텍스트 설정 화면 PersonaAIContext. 컨텍스트 규칙 목록과 편집을 관리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PersonaAIContext.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, schema:entity/teams, schema:type

## ui:components/ContextCenter/PersonaAIContext/ContextPreviewModal
페르소나 AI 컨텍스트 규칙의 결과를 미리 보여 주는 ContextPreviewModal.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextPreviewModal.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:icons, ui-core:components/application/modals, ui-core:components/application/tabs

## ui:components/ContextCenter/PersonaAIContext/ContextPromptCard
페르소나 AI 컨텍스트의 프롬프트 카드. ContextPromptCard가 페르소나 사용자에게 AI 어시스턴트가 따를 지침 프롬프트를 보여 준다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/card, ui-core:components/base/textarea

## ui:components/ContextCenter/PersonaAIContext/ContextRuleCard
페르소나 AI 컨텍스트 규칙 하나를 카드로 표시하는 ContextRuleCard.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextRuleCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:type, ui-core:components/base/badges, ui-core:components/base/box

## ui:components/ContextCenter/PersonaAIContext/ContextRuleEditor
컨텍스트 규칙을 편집하는 ContextRuleEditor와 조건을 만드는 쿼리 빌더 필드 RuleQueryBuilderField.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ContextRuleEditor.component.tsx, RuleQueryBuilderField.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/input, ui-core:icons, ui:enums

## ui:components/ContextCenter/PersonaAIContext/VersionHistoryDrawer
페르소나 AI 컨텍스트의 변경 이력을 보여 주는 VersionHistoryDrawer.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(VersionHistoryDrawer.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui:utils, ui-core:components/application/modals, ui-core:components/application/slideout-menus

## ui:components/ContextCenter/UploadDocumentModal
Context Center 에 문서를 올리는 UploadDocumentModal. QueuedFile 대기열과 UploadStatus 로 파일별 업로드 진행 상태를 관리한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UploadDocumentModal.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:constants, ui:utils, ui-core:components/application/file-upload

## ui:components/KnowledgeCenter/ArticleStatusBadge
지식 센터 문서의 상태를 배지로 보여주는 컴포넌트. ArticleStatusBadge 가 ArticleStatusBadgeProps 로 상태를 받아 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ArticleStatusBadge.component.tsx, ArticleStatusBadge.interface.ts); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui-core:components/base/badges, ui-core:components/base/tooltip, ui:components/KnowledgeCenter/KnowledgePageDetailRightPanel

## ui:components/KnowledgeCenter/AttachmentWidget
지식 센터 페이지의 첨부 파일 목록을 보여주는 AttachmentWidget 컴포넌트와 AttachmentItem 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AttachmentWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:attachments, ui-core:, ui-core:components/application/file-upload

## ui:components/KnowledgeCenter/BookMarkWidget
지식 센터에서 북마크한 페이지를 보여주는 BookMarkWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BookMarkWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/box, ui-core:icons, ui:components/KnowledgeCenter/KnowledgePageListRightPanel

## ui:components/KnowledgeCenter/KnowledgeCard
지식 센터 페이지를 카드 형태로 보여주는 KnowledgeCard 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KnowledgeCard.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/tag, ui-core:components/foundations, ui-core:icons

## ui:components/KnowledgeCenter/KnowledgeCenterWidget
지식 센터를 홈 등에서 위젯으로 보여주는 KnowledgeCenterWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KnowledgeCenterWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:enums, ui-core:components/base/box

## ui:components/KnowledgeCenter/KnowledgePageDetailComponent
지식 센터 페이지 상세 화면 KnowledgePageDetailComponent 와 로딩용 KnowledgePageDetailSkeleton 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(KnowledgePageDetailComponent.tsx, KnowledgePageDetailSkeleton.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui-core:components/base/skeleton, ui-core:icons

## ui:components/KnowledgeCenter/KnowledgePageDetailRightPanel
지식 센터 페이지 상세 화면의 오른쪽 패널 KnowledgePageDetailRightPanel 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KnowledgePageDetailRightPanel.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity, schema:entity/domains, schema:type

## ui:components/KnowledgeCenter/KnowledgePageListComponent
지식 센터 페이지 목록 화면 KnowledgePageListComponent 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KnowledgePageListComponent.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/common/EmptyPlaceholder, ui:utils, ui:constants

## ui:components/KnowledgeCenter/KnowledgePageListRightPanel
지식 센터 목록 화면의 오른쪽 패널 KnowledgePageListRightPanel 컴포넌트와 Props 타입.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KnowledgePageListRightPanel.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:constants, ui:rest, ui:utils

## ui:components/KnowledgeCenter/KnowledgePageSummary
지식 센터 페이지의 요약 정보를 보여주는 KnowledgePageSummary 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KnowledgePageSummary.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/owner, ui-core:components/base/box, ui-core:components/base/divider

## ui:components/KnowledgeCenter/KnowledgePageVersion
지식 센터 페이지의 버전 이력을 보여주는 KnowledgePageVersion 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KnowledgePageVersion.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, ui-core:components/application/owner, ui-core:components/base/box

## ui:components/KnowledgeCenter/KnowledgePages
Knowledge Center 의 문서 목록 화면 KnowledgePages. canLinkArticlesToEntity 가 엔티티에 문서를 연결할 권한(엔티티 수정과 문서 EditAll)을 판단한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui-core:icons, ui:context/PermissionProvider, ui:enums

## ui:components/KnowledgeCenter/KnowledgePagesHierarchy
지식 센터 페이지의 상하위 계층을 트리로 보여주는 KnowledgePagesHierarchy 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KnowledgePagesHierarchy.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:constants, ui-core:components/base/buttons

## ui:components/KnowledgeCenter/QuickLinkFormModal
지식 센터에서 빠른 링크를 추가하는 QuickLinkFormModal 모달 폼 컴포넌트와 QuickLinkFormModalFormData 타입.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(QuickLinkFormModal.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/form-field, ui:constants, ui:enums

## ui:components/KnowledgeCenter/RelatedDataAssets
지식 센터 페이지에 관련 데이터 자산을 연결하는 RelatedDataAssets 컴포넌트와 RelatedDataAssetsForm 폼.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(RelatedDataAssets.tsx, RelatedDataAssetsForm.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui-core:components/base/buttons, ui-core:components/base/box

## ui:components/KnowledgeCenter/TitleComponent
지식 센터(Knowledge Center) 화면에서 문서 제목을 보여 주고 편집하는 TitleComponent 하나로 이루어진 컴포넌트 폴더.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TitleComponent.tsx); 이름은 그대로
- 이어진 모듈: ui:components/KnowledgeCenter/KnowledgePageDetailComponent, ui:hooks, ui:utils/i18next

## ui:components/discovery/context-center
Context Center 앱 모듈 정의. contextCenterModule 이 AI 사이드바의 컨텍스트 센터 항목과 라우트를 등록한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(contextCenter.module.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:pages/ContextCenterPage/ContextCenterAIContextPage, ui:components/AppRouter, ui:components/ContextCenter/ContextCenterLayout

## ui:components/discovery/context-center/ApprovePendingMemoriesButton
컨텍스트 센터에서 승인 대기 중인 메모리를 한꺼번에 승인하는 ApprovePendingMemoriesButton.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/context, ui-core:components/base/buttons, ui-core:icons

## ui:components/discovery/context-center/MemoryConflictCompare
Context Center 에서 충돌한 두 메모리를 나란히 비교하는 MemoryConflictCompare. diffText, diffList 로 단어 단위 차이를 계산하고 읽을 수 없는 메모리 사유를 표시한다.
- 파일 4개
- 이어진 모듈: ui:components/discovery/context-center/MemoryConflictReviews, ui:utils, schema:entity/context, ui:constants

## ui:components/discovery/context-center/MemoryConflictReviews
Context Center 의 메모리 충돌 검토 목록 MemoryConflictReviews. 열린 충돌 태스크를 보여 주고 두 메모리를 비교해 하나를 유지하도록 결정을 기록한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MemoryConflictReviews.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/context-center/MemoryConflictCompare, schema:entity/tasks, ui-core:icons, ui:components/common/EmptyPlaceholder

## ui:components/discovery/context-center/MemoryDerivedTerm
컨텍스트 센터 메모리에서 파생된 용어를 보여 주는 MemoryDerivedTerm 과 getDerivedTerms.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MemoryDerivedTerm.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/context, ui-core:components/base/box, ui-core:components/foundations

## ui:components/discovery/context-center/MemoryExtractionButton
컨텍스트 센터 문서의 메모리 추출 상태 옆에서 추출 또는 재시도를 실행하는 MemoryExtractionButton.
- 파일 1개
- 이어진 모듈: ui-core:icons, ui-core:components/base/buttons, ui-core:components/base/tooltip, ui:components/ContextCenter/DocumentsView

## ui:components/discovery/context-center/MemoryExtractionMenuItem
컨텍스트 센터 문서 메뉴에서 메모리 추출·재시도를 실행하는 MemoryExtractionMenuItem.
- 파일 1개
- 이어진 모듈: ui-core:icons, ui-core:components/base/dropdown, ui:components/ContextCenter/DocumentsView, ui:constants

## ui:components/discovery/context-center/MemoryStatusActions
컨텍스트 센터 메모리의 상태 결정(승인·거절) 버튼 MemoryStatusActions.
- 파일 1개
- 이어진 모듈: schema:entity/context, ui-core:components/base/buttons, ui-core:icons, ui:components/ContextCenter/CreateMemoryModal

## ui:pages/ContextCenterPage/ContextCenterAIContextPage
컨텍스트 센터의 AI 컨텍스트 목록(ContextCenterAIContextPage)과 상세(ContextCenterAIContextDetailPage) 페이지.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ContextCenterAIContextDetailPage.tsx, ContextCenterAIContextPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui-core:icons, schema:entity/teams

## ui:pages/ContextCenterPage/ContextCenterArchivePage
컨텍스트 센터의 보관(Archive)된 항목을 보여주는 ContextCenterArchivePage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextCenterArchivePage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/ContextCenter/ArchiveView, ui:context/PermissionProvider, ui:hooks

## ui:pages/ContextCenterPage/ContextCenterArticlesPage
컨텍스트 센터의 아티클 목록을 보여주는 ContextCenterArticlesPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextCenterArticlesPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:hooks, ui:constants

## ui:pages/ContextCenterPage/ContextCenterDashboardPage
컨텍스트 센터의 대시보드 첫 화면 ContextCenterDashboardPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextCenterDashboardPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:rest, schema:entity/data

## ui:pages/ContextCenterPage/ContextCenterDocumentsPage
컨텍스트 센터의 문서 목록을 보여주는 ContextCenterDocumentsPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextCenterDocumentsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/ContextCenter/DocumentsView, ui-core:icons, schema:entity/data

## ui:pages/ContextCenterPage/ContextCenterMemoriesPage
컨텍스트 센터의 메모리 목록 ContextCenterMemoriesPage. 필터 옵션과 개수(MemoryCounts) 타입을 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextCenterMemoriesPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:components/ContextCenter/MemoriesView, ui:context/PermissionProvider

## ui:pages/KnowledgeCenterFilterPage
지식 센터 필터 페이지. KnowledgeCenterFilterPage.tsx 가 조건에 맞는 지식 문서 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KnowledgeCenterFilterPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/skeleton, ui:constants, ui:context/PermissionProvider

## ui:pages/KnowledgePageVersionPage
지식 페이지의 버전 이력 페이지. KnowledgePageVersionPage.tsx 가 지식 문서 버전별 변경 내용을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KnowledgePageVersionPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/skeleton, schema:type, ui-core:components/base/box
