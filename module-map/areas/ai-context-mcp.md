# 영역: ai-context-mcp

컨텍스트 센터의 문서, 메모리, 페르소나 AI 컨텍스트와 지식 센터 페이지를 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/ContextCenter/ArchiveView
컨텍스트 센터의 보관(Archive) 항목 목록 화면 ArchiveView 컴포넌트. ArchiveItem 과 ArchiveItemType 으로 항목을 나타낸다.
- 파일 2개
- 이어진 모듈: ui-core:components/foundations, ui:pages/ContextCenterPage/ContextCenterArchivePage, ui-core:, ui-core:components/application/empty-placeholder

## ui:components/ContextCenter/ArticleDetailHeader
컨텍스트 센터 문서(Article) 상세 화면 상단 헤더 ArticleDetailHeader 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/ContextCenter/ArticleVersionHeader
컨텍스트 센터 문서(Article) 버전 화면 상단 헤더 ArticleVersionHeader 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui-core:components/base/card, ui-core:components/base/skeleton, ui:components/common/HeaderBreadcrumb

## ui:components/ContextCenter/ContextCenterHeader
컨텍스트 센터 화면 상단 헤더 ContextCenterHeader 컴포넌트와 ContextCenterHeaderProps 타입.
- 파일 2개
- 이어진 모듈: ui-core:components/application/breadcrumbs, ui-core:components/base/buttons, ui-core:components/base/input, ui:components/common/HeaderBreadcrumb

## ui:components/ContextCenter/ContextKnowledgePillarCard
컨텍스트 센터 대시보드의 지식 축(Pillar) 카드 ContextKnowledgePillarCard. 최근 항목과 PillarTone 을 보여 주며 로딩용 Skeleton 도 있다.
- 파일 2개
- 이어진 모듈: ui-core:components/foundations, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/card

## ui:components/ContextCenter/ContextSimplePillarCard
컨텍스트 센터 대시보드의 단순 축(Pillar) 카드 ContextSimplePillarCard. 비었을 때 보이는 행동 버튼(EmptyAction)을 지원한다.
- 파일 2개
- 이어진 모듈: ui-core:components/application/empty-placeholder, ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/ContextCenter/CreateFolderModal
컨텍스트 센터에서 새 폴더 이름을 입력받는 CreateFolderModal 모달 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui-core:components/application/modals, ui-core:components/base/buttons, ui-core:components/base/input

## ui:components/ContextCenter/CreateMemoryModal
컨텍스트 센터에서 새 메모리(Memory)를 만드는 CreateMemoryModal 모달. 폼 값은 MemoryFormValues 로 다룬다.
- 파일 2개
- 이어진 모듈: ui:utils, ui-core:components/application/form-field, schema:entity/context, ui-core:components/base/buttons

## ui:components/ContextCenter/DashboardFoldersCard
컨텍스트 센터 대시보드에서 폴더 목록을 보여 주는 DashboardFoldersCard 컴포넌트.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:utils, ui-core:, ui-core:components/base/badges

## ui:components/ContextCenter/DocumentsView
Context Center 의 문서 보기 화면. DocumentsView, DocumentFolderView 가 폴더별 파일 목록을 보여 주고 DocumentPreviewPanel 이 선택한 문서를 미리 본다.
- 파일 4개
- 이어진 모듈: ui:utils, ui-core:components/base/buttons, ui-core:components/foundations, ui:pages/ContextCenterPage/ContextCenterDocumentsPage

## ui:components/ContextCenter/MemoriesView
Context Center 의 메모리 목록 화면. MemoriesView 가 MemoryFilterTab 필터와 MemorySortBy 정렬로 메모리를 보여 주고 MemoryActions 를 제공한다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/context, ui-core:components/foundations, ui:pages/ContextCenterPage/ContextCenterMemoriesPage

## ui:components/ContextCenter/UploadDocumentModal
Context Center 에 문서를 올리는 UploadDocumentModal. QueuedFile 대기열과 UploadStatus 로 파일별 업로드 진행 상태를 관리한다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:utils, ui-core:components/application/file-upload, ui-core:components/application/modals

## ui:components/KnowledgeCenter/AttachmentWidget
지식 센터 페이지의 첨부 파일 목록을 보여주는 AttachmentWidget 컴포넌트와 AttachmentItem 타입.
- 파일 2개
- 이어진 모듈: ui:utils, schema:attachments, ui-core:, ui-core:components/application/file-upload

## ui:components/KnowledgeCenter/BookMarkWidget
지식 센터에서 북마크한 페이지를 보여주는 BookMarkWidget 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui-core:components/base/box, ui:components/KnowledgeCenter/KnowledgePageListRightPanel, ui:components/common/Loader

## ui:components/KnowledgeCenter/KnowledgeCard
지식 센터 페이지를 카드 형태로 보여주는 KnowledgeCard 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui-core:components/foundations, ui:context/PermissionProvider, ui-core:components/base/badges

## ui:components/KnowledgeCenter/KnowledgeCenterWidget
지식 센터를 홈 등에서 위젯으로 보여주는 KnowledgeCenterWidget 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:components/MyData/Widgets/Common/WidgetEmptyState, ui:components/MyData/Widgets/Common/WidgetFooter

## ui:components/KnowledgeCenter/KnowledgePageDetailComponent
지식 센터 페이지 상세 화면 KnowledgePageDetailComponent 와 로딩용 KnowledgePageDetailSkeleton 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, ui:components/ActivityFeed/ActivityFeedTab, ui:components/BlockEditor

## ui:components/KnowledgeCenter/KnowledgePageDetailRightPanel
지식 센터 페이지 상세 화면의 오른쪽 패널 KnowledgePageDetailRightPanel 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity, schema:entity/domains, schema:type, ui-core:components/base/card

## ui:components/KnowledgeCenter/KnowledgePageListComponent
지식 센터 페이지 목록 화면 KnowledgePageListComponent 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:constants, ui:utils, ui:enums, ui:hooks

## ui:components/KnowledgeCenter/KnowledgePageListRightPanel
지식 센터 목록 화면의 오른쪽 패널 KnowledgePageListRightPanel 컴포넌트와 Props 타입.
- 파일 1개
- 이어진 모듈: ui:constants, ui:enums, ui:rest, ui:utils

## ui:components/KnowledgeCenter/KnowledgePageSummary
지식 센터 페이지의 요약 정보를 보여주는 KnowledgePageSummary 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/AppRouter, ui:components/Explore, ui:components/Explore/EntitySummaryPanel/CommonEntitySummaryInfo

## ui:components/KnowledgeCenter/KnowledgePageVersion
지식 센터 페이지의 버전 이력을 보여주는 KnowledgePageVersion 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:type, ui:components/BlockEditor, ui:components/Tag/TagsContainerV2

## ui:components/KnowledgeCenter/KnowledgePages
지식 센터 페이지 목록을 구성하는 KnowledgePages 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:type, ui:components/Customization/GenericProvider, ui:components/common/Loader

## ui:components/KnowledgeCenter/KnowledgePagesHierarchy
지식 센터 페이지의 상하위 계층을 트리로 보여주는 KnowledgePagesHierarchy 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui-core:components/base/buttons, ui:constants, ui-core:

## ui:components/KnowledgeCenter/QuickLinkFormModal
지식 센터에서 빠른 링크를 추가하는 QuickLinkFormModal 모달 폼 컴포넌트와 QuickLinkFormModalFormData 타입.
- 파일 1개
- 이어진 모듈: ui:utils, ui:rest, ui-core:components/application/form-field, ui:constants

## ui:components/KnowledgeCenter/RelatedDataAssets
지식 센터 페이지에 관련 데이터 자산을 연결하는 RelatedDataAssets 컴포넌트와 RelatedDataAssetsForm 폼.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/DataAssets/DataAssetAsyncSelectList, schema:entity, ui-core:components/base/box

## ui:components/KnowledgeCenter/TitleComponent
지식 센터(Knowledge Center) 화면에서 문서 제목을 보여 주고 편집하는 TitleComponent 하나로 이루어진 컴포넌트 폴더.
- 파일 1개
- 이어진 모듈: ui:components/KnowledgeCenter/KnowledgePageDetailComponent, ui:hooks, ui:utils/i18next

## ui:pages/ContextCenterPage/ContextCenterArchivePage
컨텍스트 센터의 보관(Archive)된 항목을 보여주는 ContextCenterArchivePage.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/ContextCenter/ArchiveView, ui:context/PermissionProvider, ui-core:components/application/tabs

## ui:pages/ContextCenterPage/ContextCenterArticlesPage
컨텍스트 센터의 아티클 목록을 보여주는 ContextCenterArticlesPage.
- 파일 1개
- 이어진 모듈: ui:utils, ui:context/PermissionProvider, ui:hooks, ui-core:components/application/empty-placeholder

## ui:pages/ContextCenterPage/ContextCenterDashboardPage
컨텍스트 센터의 대시보드 첫 화면 ContextCenterDashboardPage.
- 파일 1개
- 이어진 모듈: ui:utils, ui:rest, schema:entity/data, ui:context/PermissionProvider

## ui:pages/ContextCenterPage/ContextCenterDocumentsPage
컨텍스트 센터의 문서 목록을 보여주는 ContextCenterDocumentsPage.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/ContextCenter/DocumentsView, schema:entity/data, ui:context/PermissionProvider

## ui:pages/ContextCenterPage/ContextCenterMemoriesPage
컨텍스트 센터의 메모리 목록 ContextCenterMemoriesPage. 필터 옵션과 개수(MemoryCounts) 타입을 정의한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/ContextCenter/MemoriesView, ui:context/PermissionProvider, ui:rest

## ui:pages/KnowledgeCenterFilterPage
지식 센터 필터 페이지. KnowledgeCenterFilterPage.tsx 가 조건에 맞는 지식 문서 목록을 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:context/PermissionProvider, ui:enums

## ui:pages/KnowledgePageVersionPage
지식 페이지의 버전 이력 페이지. KnowledgePageVersionPage.tsx 가 지식 문서 버전별 변경 내용을 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:type, ui:components/Entity/EntityVersionTimeLine, ui:components/KnowledgeCenter/KnowledgePageVersion
