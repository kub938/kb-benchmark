# 영역: ui-components-common

표, 검색, 입력, 배지 등 여러 화면이 함께 쓰는 공통 UI 컴포넌트 모음 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/common
자산의 티어(Tier)를 태그로 보여주는 TierTag 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TierTag.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui-core:components/base/tooltip, ui:components/LineageTable, ui:utils

## ui:components/common/AsyncSelect
API 로 선택지를 비동기로 불러오는 AsyncSelect 선택 컴포넌트. PagingResponse 로 페이지 단위 조회를 한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AsyncSelect.tsx, AsyncSelectList.interface.ts); 없어진 이름: PagingResponse
- 이어진 모듈: ui:components/Alerts/FQNListSelect, ui:components/Settings/Users/CreateUser, ui:interface/common, schema:type

## ui:components/common/AsyncSelectList
서버에서 옵션을 비동기로 불러와 고르는 AsyncSelectList 컴포넌트와 SelectOption 타입.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/classification, schema:entity/data

## ui:components/common/AvatarCarousel
아바타 이미지들을 순환하며 보여주는 AvatarCarousel 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Suggestions/SuggestionsProvider, ui:components/Suggestions/SuggestionsSlider, ui:components/common/AvatarCarouselItem

## ui:components/common/AvatarCarouselItem
AvatarCarousel 안에서 아바타 하나를 그리는 AvatarCarouselItem 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity, ui:components/Suggestions/SuggestionsProvider, ui:components/common/AvatarCarousel, ui:components/common/PopOverCard

## ui:components/common/AvatarComponent
사용자 이름이나 이미지를 원형 아바타로 그려주는 Avatar 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils

## ui:components/common/Badge
베타 기능을 표시하는 뱃지 BetaBadge 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Classifications/ClassificationDetails, ui:components/DataQuality/IncidentManager/Severity, ui:components/DataQuality/IncidentManager/TestCaseStatus, ui:components/Explore/EntitySummaryPanel/SummaryList/SummaryListItems

## ui:components/common/Banner
알림 메시지를 배너로 보여주는 Banner 컴포넌트. BannerProps 로 속성을 받는다.
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor, ui:components/BulkEditEntity, ui:components/DataAssets/AssetsSelectionModal, ui:components/Settings/CustomProperty/EditCustomPropertyModal

## ui:components/common/BrandImage
브랜드 로고 이미지를 보여주는 BrandImage 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/MyData/LeftSidebar, ui:components/Settings/Applications/AppInstallVerifyCard, ui:components/Sidebar, ui:hooks

## ui:components/common/CertificationTag
자산의 인증(Certification) 정보를 태그 형태로 보여주는 CertificationTag 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CertificationTag.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui-core:components/foundations/icon, ui:components/DataAssets/DataAssetsHeader

## ui:components/common/CertificationWidget
자산 상세에서 인증(Certification)을 보고 선택해 바꾸는 CertificationWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CertificationWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/classification, schema:entity/domains, schema:entity/policies

## ui:components/common/Chip
항목을 칩 형태로 나열하는 Chip 컴포넌트. ChipProps 로 속성을 받는다.
- 파일 2개
- 이어진 모듈: schema:entity, ui:utils, ui:components/Settings/Users/UserProfilePersona, ui:components/Settings/Users/UsersProfile/UserProfileInheritedRoles

## ui:components/common/ClassificationTagPicker
분류(Classification) 태그를 트리로 고르는 ClassificationTagPicker 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components/application/tree-select, schema:entity/data, schema:type, ui:components/Tag/TagsContainerV2

## ui:components/common/ClassificationTagPicker/hooks
분류 태그 트리 데이터를 불러와 만드는 useClassificationTreeData 훅.
- 파일 1개
- 이어진 모듈: ui:utils, schema:type, ui-core:components/application/tree-select, ui-core:icons

## ui:components/common/CollapseHeader
접이식 패널의 제목 영역을 그리는 CollapseHeader 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CollapseHeader.tsx); 이름은 그대로
- 이어진 모듈: ui:components/SearchSettings/EntitySeachSettings

## ui:components/common/ColorPicker
색상을 고르는 ColorPicker 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:components/Modals/StyleModal, ui:utils

## ui:components/common/CopyLinkButton
현재 항목의 링크를 클립보드에 복사하는 CopyLinkButton 버튼.
- 파일 1개
- 이어진 모듈: ui:components/APIEndpoint/APIEndpointSchema, ui:components/Container/ContainerDataModel, ui:components/Database/SchemaTable, ui:components/DriveService/Worksheet/WorksheetColumnsTable

## ui:components/common/CopyToClipboardButton
전달받은 텍스트를 클립보드에 복사하는 CopyToClipboardButton 버튼.
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/tooltip, ui:components/Settings/Bot/BotDetails, ui:components/Settings/Users/CreateUser

## ui:components/common/CoreCreate
코어 생성 화면에서 오류 상태를 보여주는 CoreCreateErrorPlaceHolder 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/foundations, ui:components/common/ErrorWithPlaceholder

## ui:components/common/CoverImage
자산이나 도메인의 커버 이미지를 보여주고 바꾸는 CoverImage 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CoverImage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/BlockEditor/Extensions/image, ui:components/DataProducts/DataProductsDetailsPage, ui:components/Domain/DomainDetails

## ui:components/common/CustomPropertyTable
엔티티의 커스텀 속성을 표로 보여주고 값을 편집하는 CustomPropertyTable. PropertyValue 와 PropertyInput 이 속성 타입별 표시와 입력을 맡는다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(CustomPropertyTable.tsx, PropertyInput.tsx, PropertyValue.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui:enums, ui:constants

## ui:components/common/CustomPropertyTable/TableTypeProperty
테이블 타입 커스텀 속성의 값을 보여주고 편집하는 컴포넌트. TableTypePropertyView, TableTypePropertyEditTable, EditTableTypePropertyModal 로 이뤄진다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(EditTableTypePropertyModal.tsx, TableTypePropertyView.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/CustomPropertyTable, ui:components/Domain/AddDomainForm, ui:components/common/DataGrid, schema:entity

## ui:components/common/CustomPropertyTypeBadge
커스텀 속성의 타입을 뱃지로 보여주는 CustomPropertyTypeBadge 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components/base/badges, ui:components/Domain/AddDomainForm, ui:utils

## ui:components/common/CustomUnitSelect
커스텀 속성에서 단위를 고르는 CustomUnitSelect 선택 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomUnitSelect.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:rest, ui:utils

## ui:components/common/DataGrid
데이터 그리드를 지연 로딩하는 LazyDataGrid 와 텍스트 편집기 lazyTextEditor.
- 파일 1개
- 이어진 모듈: ui:components/common/CustomPropertyTable/TableTypeProperty, ui:components/BulkEditEntity, ui:components/Domain/AddDomainForm, ui:components/Entity/EntityVersionTimeLine/BulkImportVersionSummary

## ui:components/common/DataProductsSection
자산 상세에서 연결된 데이터 제품 목록을 보여주는 DataProductsSection 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataProductsSection.tsx); 이름은 그대로
- 이어진 모듈: schema:entity, ui:hooks, ui:utils, schema:entity/domains

## ui:components/common/DataQualitySection
데이터 품질 요약 섹션 UI. DataQualitySection 이 DataQualityStatCard, DataQualityProgressSegment, DataQualityLegendItem 으로 테스트 상태별 통계와 진행 막대를 보여 준다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(DataQualityLegendItem.tsx, DataQualityProgressSegment.tsx, DataQualitySection.tsx, DataQualityStatCard.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/foundations, ui-core:components/base/badges, ui:components/Database/ColumnDetailPanel, ui-core:components/base/buttons

## ui:components/common/DatePicker
공통 날짜 선택 컴포넌트 DatePicker. 화면 전반의 날짜 입력에 쓰이는 달력 선택기를 감싼다.
- 파일 1개
- 이어진 모듈: ui:components/Modals/AnnouncementModal, ui:pages/KPIPage, ui:components/Database/TableQueries, ui:components/Entity/EntityLineage

## ui:components/common/DatePickerMenu
날짜 범위를 고르는 메뉴 컴포넌트 DatePickerMenu. 미리 정해진 기간이나 직접 지정한 기간을 선택하게 한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/AuditLog, ui:components/DataContract/ContractExecutionChart, ui:components/DataQuality/DataQualityDashboard

## ui:components/common/DateTimeDisplay
타임스탬프를 사람이 읽을 날짜와 시간 문자열로 표시하는 DateTimeDisplay 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/foundations, ui:components/DataQuality/IncidentManager/DimensionalityTab, ui:components/Database/Profiler/DataQualityTab

## ui:components/common/DeferredWidget
DeferredWidget 컴포넌트. 래퍼가 화면 뷰포트에 들어올 때까지 자식 렌더링을 미뤄 초기 로딩 비용을 줄인다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DeferredWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:pages/MyDataPage

## ui:components/common/DeleteModal
삭제 확인 모달 DeleteModal 과 DeleteModalProps. 삭제 대상 이름을 보여 주고 확인과 취소를 처리한다.
- 파일 2개
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/access-control, ui:components/discovery/personal-space/InboxPage/components, ui:components/discovery/personal-space/Profile/tabs/notification, ui:components/observability/Alerts

## ui:components/common/DeleteWidget
엔티티 삭제 모달 DeleteEntityModal 과 DeleteWidget 인터페이스. 소프트 삭제와 영구 삭제 옵션(DeleteType)과 확인 입력 폼을 다룬다.
- 파일 2개
- 이어진 모듈: ui:components/common/EntityPageInfos/ManageButton, ui:context/AsyncDeleteProvider, ui:enums, ui-core:components/application/modals

## ui:components/common/DescriptionSection
엔티티 설명을 요약해 보여 주는 DescriptionSection 컴포넌트. 패널이나 카드 안에서 설명 텍스트를 표시한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DescriptionSection.tsx); 이름은 그대로
- 이어진 모듈: ui:components/AppRouter, ui:components/DataAssetSummaryPanelV1, ui:components/Database/ColumnDetailPanel, ui:components/Entity/EntityInfoDrawer

## ui:components/common/DescriptionSourceBadge
설명의 출처(수동, 자동 생성 등)를 뱃지로 표시하는 DescriptionSourceBadge 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DescriptionSourceBadge.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui:components/Database/TableDescription, ui:components/common/DescriptionSection, ui:components/common/EntityDescription

## ui:components/common/DisplayName
엔티티의 표시 이름과 링크를 보여 주고 수정할 수 있게 하는 DisplayName 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:components/Modals/EntityNameModal, ui:utils, ui:components/Dashboard/DataModel/DataModels/ModelTab, ui:components/Database/DatabaseSchema/DatabaseSchemaTable

## ui:components/common/DocumentTitle
브라우저 문서 제목 관리. DocumentTitleStore 가 우선순위별 제목 요청을 모으고 DocumentTitleProvider 와 DocumentTitleOutlet 이 제목을 적용한다.
- 파일 3개
- 이어진 모듈: ui:components/common/ResizablePanels, ui:pages/ContextCenterPage/ContextCenterAIContextPage, ui:pages/SignUp, ui:

## ui:components/common/DomainLabel
엔티티의 도메인을 라벨로 보여주는 DomainLabel 컴포넌트와, 엔티티 컨텍스트에서 props 를 얻는 useGenericDomainLabel 훅.
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity, ui:components/Classifications/ClassificationDetails, ui:components/DataAssets/CommonWidgets/widgets

## ui:components/common/DomainScopeControl
AI 사이드바와 맞춤 화면에서 도메인 범위를 보여주고 바꾸는 DomainScopeControl. 카드, 아이콘, 알약 형태가 있다.
- 파일 1개
- 이어진 모듈: ui-core:icons, ui:components/platform/ai-shell/Sidebar, schema:entity, ui-core:components/base/buttons

## ui:components/common/DomainSelect
도메인 TreeSelect 선택기 DomainSelect. domainToTreeNode, fetchAllDomainChildren, buildDomainSearchQuery 로 도메인 트리를 만들고 DomainSelectTrigger 가 트리거를 담당한다.
- 파일 4개
- 이어진 모듈: ui:utils, ui-core:components/application/tree-select, schema:entity, schema:entity/domains

## ui:components/common/DomainSelectableList
기존 호출부와 호환되는 도메인 선택 팝오버 DomainSelectableList. 내부에서 DomainSelect 를 그린다.
- 파일 2개
- 이어진 모듈: ui:components/common/DomainSelect, ui:utils, schema:entity, schema:entity/domains

## ui:components/common/DomainSelectableTree
도메인 선택 트리 컴포넌트의 DomainSelectableTreeProps 와 TreeListItem 타입을 정의한다.
- 파일 1개
- 이어진 모듈: schema:entity, ui:utils

## ui:components/common/DomainTags
엔티티에 붙은 도메인을 태그로 표시하는 DomainTags 컴포넌트와 DomainTagsProps 타입.
- 파일 2개
- 이어진 모듈: ui-core:components/application/tag, ui:utils, schema:entity, ui-core:components/base/buttons

## ui:components/common/DomainsSection
엔티티 상세 패널에서 연결된 도메인 목록을 보여 주는 DomainsSection 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DomainsSection.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity, ui-core:components/foundations, ui:components/DataAssetSummaryPanelV1

## ui:components/common/Draggable
드래그로 순서를 바꾸는 테이블 행 DraggableBodyRow 와 드래그 속성 타입 DraggableBodyRowProps, DragCollectProps.
- 파일 2개
- 이어진 모듈: ui:constants, schema:entity/data, schema:entity/teams

## ui:components/common/DraggableTabs
드래그로 순서를 바꿀 수 있는 탭 컴포넌트 DraggableTabs. 탭 항목 타입 TabItem 을 사용한다.
- 파일 1개
- 이어진 모듈: schema:system/ui, ui:components/Customization/CustomizeTabWidget, ui:utils/CustomizePage

## ui:components/common/DrawerPopupContainerProvider
드로어 안에서 팝업이 붙을 컨테이너를 제공하는 DrawerPopupContainerProvider 컨텍스트 프로바이더.
- 파일 2개
- 이어진 모듈: ui:components/ContextCenter/PersonaAIContext/ContextRuleEditor

## ui:components/common/EmptyPlaceholder
데이터 없음, 검색 결과 없음, 권한 없음, 오류 상태의 빈 화면 컴포넌트 모음. resolveSingleAction 이 handler 로 단일 액션을 만든다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(NoFilteredResultsPlaceholder.tsx, NoSearchResultsPlaceholder.tsx, PermissionPlaceholder.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/empty-placeholder, ui-core:icons, ui:components/Glossary/GlossaryTermTab, ui:utils/i18next

## ui:components/common/EntityCardView
엔티티를 카드 형태로 나열하는 EntityCardView 컴포넌트. EntityCardViewProps 로 항목과 동작을 받는다.
- 파일 2개
- 이어진 모듈: ui-core:components/base/card, ui:components/DataProduct, ui:components/Domain/SubDomainsTable, ui:components/DomainListing

## ui:components/common/EntityDetailHeader
엔티티 상세 페이지 상단 헤더 EntityDetailHeader. 제목과 탭(EntityDetailTab) 및 관련 동작을 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(EntityDetailHeader.component.tsx, EntityDetailHeader.interface.ts); 이름은 그대로
- 이어진 모듈: ui:pages/TagPage, ui-core:components/application/page-header, ui-core:components/application/page-layout, ui-core:components/application/tabs

## ui:components/common/EntityDetailsSection
엔티티 상세 섹션 EntityDetailsSection. 하위 항목 목록과 검색 입력을 보여 주며 SEARCH_PLACEHOLDER_MAP 이 엔티티별 i18n 키를 정한다.
- 파일 3개
- 이어진 모듈: ui:enums, ui:components/Explore/EntitySummaryPanel, ui:components/SearchedData, ui:components/common/ErrorWithPlaceholder

## ui:components/common/EntityListingTable
엔티티 목록을 컬럼 정의(ColumnDef)에 따라 표로 보여 주는 EntityListingTable 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:components/DataProduct, ui-core:, ui:components/Domain/SubDomainsTable, ui:components/DomainListing

## ui:components/common/EntityPageInfos/AnnouncementCard
엔티티 페이지에 공지 사항을 카드로 보여 주는 AnnouncementCard 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/DataProducts/DataProductsDetailsPage, ui:components/Domain/DomainDetails, ui:components/common/RichTextEditor, ui:rest

## ui:components/common/EntityPageInfos/AnnouncementDrawer
엔티티의 공지 사항 목록을 여는 AnnouncementDrawer 드로어 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/Announcement, ui:components/DataAssets/DataAssetsHeader, ui:components/DataProducts/DataProductsDetailsPage

## ui:components/common/EntityPageInfos/ManageButton
엔티티 페이지의 관리(Manage) 버튼과 메뉴. ManageButton 이 ManageMenu 를 열고 toManageMenuItems 가 메뉴 항목을 만든다.
- 파일 3개
- 이어진 모듈: ui:components/Modals/EntityNameModal, ui:components/common/DeleteWidget, ui:utils, ui:components/DataAssets/DataAssetsHeader

## ui:components/common/EntitySelectableList
사용자나 팀 같은 엔티티를 검색해 고르는 EntitySelectableList 컴포넌트. EntitySelectableListConfig 로 동작을 설정한다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:components/DataProducts/DataProductsSelectList, ui:components/common/TagSelectableList, ui:components/common/FocusTrap

## ui:components/common/EntitySummaryDetails
엔티티 요약 정보(소유자, 티어 등)를 그리는 EntitySummaryDetails 컴포넌트와 GetInfoElementsProps 타입.
- 파일 2개
- 이어진 모듈: schema:entity/data, schema:type, ui:components/Database/TableDataCardBody, ui:components/MyData/MyDataWidget

## ui:components/common/EntityTitleSection
엔티티 제목과 아이콘을 보여 주는 EntityTitleSection 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityTitleSection.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Modals/EntityNameModal, ui:enums, ui-core:components/base/buttons

## ui:components/common/ErrorBoundary
렌더링 오류를 잡아 대체 화면을 보여 주는 ErrorBoundary 와 ErrorFallback 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:constants, ui:, ui:utils/i18next

## ui:components/common/ErrorWithPlaceholder
오류와 빈 상태 안내 모음. 데이터 없음, 권한 없음, 필터 결과 없음, 수집 오류 플레이스홀더와 새 UI 버전, placeholder.interface.ts 타입을 둔다.
- 파일 15개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ErrorPlaceHolderES.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/Visualisations/Chart, ui:constants

## ui:components/common/ExpandableCard
접고 펼 수 있는 카드 ExpandableCard 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ExpandableCard.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/card, ui:components/DataContract/ContractSecurityFormTab, ui:components/DataContract/ContractSemanticFormTab, ui:components/Database/TableQueries/TableQueryRightPanel

## ui:components/common/FeedsFilterPopover
피드 목록을 필터링하는 팝오버 FeedsFilterPopover 컴포넌트. FeedsFilterPopoverProps 를 받는다.
- 파일 2개
- 이어진 모듈: ui:enums, ui:components/ActivityFeed/ActivityFeedTab, ui:hooks, ui:utils/LandingPageWidget

## ui:components/common/FieldCard
스키마 필드를 카드로 보여 주는 FieldCard 와 중첩 필드용 NestedFieldCardProps 인터페이스.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FieldCard.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, ui-core:components/application/tag, schema:entity/data

## ui:components/common/FilePreviewer
파일 미리보기 FilePreviewer. resolveRenderer 가 형식에 따라 이미지, PDF, 마크다운, 텍스트 렌더러를 고르고 미지원 형식은 별도로 표시한다.
- 파일 9개
- 이어진 모듈: schema:entity/data, ui-core:components/foundations, ui:components/ContextCenter/DocumentsView, ui-core:components/base/buttons

## ui:components/common/FilterButton
옵션을 고르는 FilterButton 컴포넌트. FilterButtonOption 목록과 빈 상태 행을 처리한다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/dropdown, ui-core:components/base/input, ui-core:components/base/tooltip

## ui:components/common/FilterPattern
수집 설정의 포함과 제외 필터 패턴을 입력하는 FilterPattern 컴포넌트. FilterPatternProps 를 받는다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:enums

## ui:components/common/FilterSelectDropdown
기존 AntD SearchDropdown 을 대체하는 FilterSelectDropdown. 같은 props 로 FilterSelect 코어 컴포넌트를 그린다.
- 파일 1개
- 이어진 모듈: ui-core:, ui:components/AuditLog, ui:components/DataQuality/AddTestCaseList, ui:components/DataQuality/DataQualityDashboard

## ui:components/common/FocusTrap
여러 컨테이너 사이에서 포커스를 가두는 FocusTrapWithContainer 컴포넌트와 useMultiContainerFocusTrap 훅.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FocusTrapWithContainer.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Certification, ui:components/common/EntitySelectableList, ui:utils/CSV

## ui:components/common/Form
폼 항목 라벨을 그리는 FormItemLabel 컴포넌트와 FormItemLabelProps.
- 파일 2개
- 이어진 모듈: ui:interface, ui:components/Modals/StyleModal, ui:constants, ui:hooks

## ui:components/common/Form/JSONSchema/JSONSchemaFields/AuthSelectField
자격 증명 방식별 oneOf 분기를 고르게 하는 RJSF 필드 AuthSelectField.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AuthSelectField.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Settings/Services/ServiceConfig, ui-core:components/foundations, ui:utils/i18next

## ui:components/common/Form/JSONSchema/JSONSchemaTemplate
RJSF 폼의 배열, 불리언, 객체, 설명, 연결 객체 필드 템플릿 모음. ArrayFieldTemplate, ObjectFieldTemplate, ConnectionObjectFieldTemplate 등을 둔다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ArrayFieldTemplate.tsx, ConnectionObjectFieldTemplate.tsx, ObjectFieldTemplate.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Settings/Services/ServiceConfig, ui:utils, ui:components/common/FormBuilder, ui:components/Database/Profiler/ProfilerSettings

## ui:components/common/Form/JSONSchema/JSONSchemaTemplate/FieldErrorTemplate
RJSF 폼 필드의 검증 오류 메시지를 표시하는 FieldErrorTemplate 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Database/Profiler/ProfilerSettings, ui:components/SettingsSso/SSOConfigurationForm, ui:components/common/FormBuilder

## ui:components/common/Form/JSONSchema/JsonSchemaWidgets
JSON 스키마 폼의 위젯들. AsyncSelectWidget, PasswordWidget, SelectWidget, TreeSelectWidget 이 필드 입력을 그린다.
- 파일 4개
- 이어진 모듈: ui:components/common/FormBuilder, ui:utils, ui:components/DataAssets/DataAssetAsyncSelectList, ui:constants

## ui:components/common/Form/JSONSchema/JsonSchemaWidgets/CodeWidget
RJSF 폼에서 코드 편집기로 값을 입력하는 CodeWidget 위젯.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/Database/SchemaEditor, ui:components/Settings/Services/Ingestion/IngestionWorkflowForm, ui:components/common/FormBuilder

## ui:components/common/Form/JSONSchema/JsonSchemaWidgets/LdapRoleMappingWidget
LDAP 그룹과 역할 매핑을 입력하는 LdapRoleMappingWidget 위젯.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LdapRoleMappingWidget.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/teams, ui-core:components/base/grid, ui-core:components/foundations, ui:components/SettingsSso/SSOConfigurationForm

## ui:components/common/Form/JSONSchema/JsonSchemaWidgets/ManifestJsonWidget
매니페스트 JSON 입력 위젯. ManifestJsonWidget 과 parseManifestJson, validateEntry 등이 항목 필수값, 타입, 파티션 컬럼을 검증한다.
- 파일 3개
- 이어진 모듈: ui:components/AppRouter, ui:components/Database/SchemaEditor, ui:components/Settings/Services/Ingestion/IngestionWorkflowForm, ui:enums

## ui:components/common/Form/JSONSchema/JsonSchemaWidgets/QueryBuilderWidget
쿼리 빌더로 조건을 입력하는 RJSF 위젯 QueryBuilderWidget.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(QueryBuilderWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Explore/AdvanceSearchProvider, ui:enums, ui-core:components/base/skeleton, ui:components/AppRouter

## ui:components/common/FormBuilder
JSON 스키마로 서비스 연결 같은 폼을 그리는 FormBuilder 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FormBuilder.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/Form/JSONSchema/JSONSchemaTemplate, ui:components/common/Form/JSONSchema/JsonSchemaWidgets, ui:utils, ui:components/Settings/Applications/AppRunsHistory

## ui:components/common/FormCardSection
폼 항목을 카드 형태의 구역으로 묶어 보여 주는 FormCardSection 컴포넌트. FormCardSectionProps 로 구역 내용을 받는다.
- 파일 2개
- 이어진 모듈: ui:components/Alerts/AlertFormSourceItem, ui:components/Alerts/ObservabilityFormFiltersItem, ui:components/Alerts/ObservabilityFormTriggerItem

## ui:components/common/FormPanelBody
서비스·연결·인제스천 폼 페이지에서 첫 ResizablePanels 패널의 본문을 구성하는 컴포넌트. getFormFirstPanelProps 가 패널 속성을 만든다.
- 파일 2개
- 이어진 모듈: ui:components/common/ResizablePanels, ui:pages/AddIngestionPage, ui:pages/AddServicePage, ui:pages/EditConnectionFormPage

## ui:components/common/GlossaryTermsSection
엔티티에 연결된 용어집 용어(Glossary Terms)를 보여 주고 편집하는 요약 패널 섹션 GlossaryTermsSection.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryTermsSection.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, ui:hooks, ui-core:components/application/tag

## ui:components/common/HeaderBreadcrumb
화면 상단의 경로(브레드크럼)를 그리는 HeaderBreadcrumb 컴포넌트. getHomeCrumb, getGlossaryHomeCrumb 가 거버넌스 화면들의 홈 경로 항목을 만든다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(HeaderBreadcrumb.interface.ts); 이름은 그대로
- 이어진 모듈: ui-core:components/application/breadcrumbs, ui:components/DataAssets/DataAssetsHeader, ui:components/observability/Alerts, ui:constants

## ui:components/common/IconButtons
편집, 요청, 댓글, 삭제, 추가, 펼침/접힘 등 자주 쓰는 아이콘 버튼 모음. EditIconButton, DeleteIconButton, PlusIconButton 등을 내보낸다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EditIconButton.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui:components/APIEndpoint/APIEndpointDetails, ui:components/Chart/ChartDetails, ui:components/Dashboard/DashboardDetails

## ui:components/common/IconPicker
도메인·데이터 제품·태그에 쓰는 아이콘을 고르는 IconPicker 의 상수와 타입. DEFAULT_ICON_NAME 과 AVAILABLE_ICONS 가 기본 아이콘과 선택 가능한 아이콘 목록을 정한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IconPicker.constants.ts); 새 이름: DEFAULT_GLOSSARY_TERM_ICON
- 이어진 모듈: ui:components/Modals/IconColorModal, ui:components/Domain/AddDomainForm, ui:components/Glossary/AddGlossaryTermForm, ui:components/Glossary/GlossaryHeader

## ui:components/common/InheritedRolesCard
사용자나 팀이 상속받은 역할(Roles)을 카드로 보여 주는 InheritedRolesCard 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(InheritedRolesCard.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/teams, ui:components/Settings/Bot/BotDetails, ui:utils

## ui:components/common/InlineAlert
화면 안에 경고, 정보 같은 알림 문구를 인라인으로 띄우는 InlineAlert 컴포넌트. InlineAlertType 으로 알림 종류를 구분한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(InlineAlert.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Settings/Services/ServiceConfig, ui:components/observability/Alerts, ui:utils, ui:components/Settings/Users/CreateUser

## ui:components/common/InlineEdit
값을 그 자리에서 바로 편집하고 저장하거나 취소하게 하는 InlineEdit 컴포넌트. InlineEditProps 로 입력 값과 저장 동작을 받는다.
- 파일 2개
- 이어진 모듈: ui:components/common/CustomPropertyTable, ui:components/Entity/Task/TaskTab, ui:components/SearchSettings/GlobalSettingsItem, ui:utils/CSV

## ui:components/common/KeyDownStopPropagationWrapper
키 입력 이벤트가 상위 요소로 번지지 않게 막는 KeyDownStopPropagationWrapper 와 onKeyDownStopPropagation 함수.
- 파일 1개
- 이어진 모듈: ui:components/Modals/ModalWithCustomProperty, ui:components/Modals/ModalWithMarkdownEditor, ui:components/Modals/SchemaModal, ui:components/common/CustomPropertyTable/TableTypeProperty

## ui:components/common/LeftPanelCard
왼쪽 패널을 카드로 감싸는 LeftPanelCard 컴포넌트. 더 이상 쓰지 않도록 deprecated 표시가 되어 있다.
- 파일 2개
- 이어진 모듈: ui:pages/DataInsightPage/DataInsightLeftPanel

## ui:components/common/LimitBanner
사용 한도(limit)에 도달했을 때 알려 주는 배너 컴포넌트 LimitBanner.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LimitBanner.tsx); 이름은 그대로
- 이어진 모듈: ui:components/AppContainer, ui:context/LimitsProvider, ui:context/TourProvider

## ui:components/common/LineageSection
엔티티의 리니지(Lineage) 상·하위 항목을 요약해 보여 주는 LineageSection. LineageItemProps 로 각 항목을 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LineageSection.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/buttons, ui-core:components/base/divider, ui-core:components/foundations

## ui:components/common/ListPageHeader
목록 페이지 헤더. createListPageHeaderRenderer 가 ListPageHeaderConfig 설정으로 헤더 렌더 함수를 만든다.
- 파일 2개
- 이어진 모듈: ui-core:components/application/page-layout, ui-core:components/base/buttons, ui:components/common/HeaderBreadcrumb, ui:components/governance/marketplace/MarketplaceDataProductsPage

## ui:components/common/ListView
항목을 목록 또는 카드 형태로 전환해 보여 주는 ListView 컴포넌트. ListViewOptions 로 보기 방식을 정한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ListView.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/NextPrevious, ui:constants, ui-core:components/base/button-group, ui:components/Settings/Services

## ui:components/common/Loader
페이지 전체 로딩 표시를 그리는 PageLoader 컴포넌트가 든 Loader 모듈.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/Auth/AppAuthenticators, ui:components/discovery/personal-space/Profile/tabs/access-control, ui:components/discovery/personal-space/Profile/tabs/notification

## ui:components/common/ManageButtonContentItem
관리(Manage) 메뉴 항목의 아이콘과 제목, 설명 라벨을 그리는 ManageButtonItemLabel 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ManageButtonContentItem.component.tsx, ManageButtonItemLabel.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/foundations, ui:components/Classifications/ClassificationDetails, ui:components/DataProducts/DataProductsDetailsPage

## ui:components/common/ManageMenuButton
점 세 개 형태의 관리 메뉴 버튼 ManageMenuButton. ManageMenuItem 목록을 받아 드롭다운 메뉴로 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ManageMenuButton.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/dropdown, ui-core:components/foundations, ui-core:utils, ui:components/DataQuality/TestCases

## ui:components/common/MarkdownEditor
마크다운 렌더링에 쓰는 사용자 정의 컴포넌트 모듈. preprocessMarkdownText 가 백틱으로 감싼 엔티티 링크를 풀고 getCustomMarkdownComponents 가 렌더러를 만든다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(markdownComponents.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:components/AppRouter, ui:components/ContextCenter/CreateMemoryModal, ui:components/Database/SchemaEditor

## ui:components/common/MarkdownEditor/EntityMarkdownLink
마크다운 안의 엔티티 링크를 해석해 링크로 그리는 EntityMarkdownLink 컴포넌트. ParsedEntityLink, EntityLinkInfo 타입을 쓴다.
- 파일 2개
- 이어진 모듈: ui:enums, ui:components/common/MarkdownEditor, ui:components/common/PopOverCard, ui:utils

## ui:components/common/MarkdownEditor/EntityPill
마크다운 에디터 안에서 엔티티를 알약(pill) 모양으로 보여 주는 EntityPill 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityPill.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/badges, ui:components/common/MarkdownEditor, ui:components/common/PopOverCard, ui:enums

## ui:components/common/MarkdownEditor/MarkdownCaveat
마크다운 답변 아래에 주의 문구를 보여주는 MarkdownCaveat 컴포넌트. 질문과 다른 대상에 답한 경우의 종류를 구분한다.
- 파일 1개
- 이어진 모듈: ui:components/common/MarkdownEditor

## ui:components/common/NavigationBlocker
저장하지 않은 변경이 있을 때 페이지 이동을 막는 NavigationBlocker 컴포넌트. NavigationBlockerProps 로 차단 조건을 받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(NavigationBlocker.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Modals/UnsavedChangesModal, ui:components/MyData/CustomizableComponents/CustomiseGlossaryTermDetailPage, ui:components/MyData/CustomizableComponents/CustomizeMyData, ui:pages/AddServicePage

## ui:components/common/NavigationGuardModal
페이지를 떠나기 전 이동 여부를 확인하는 NavigationGuardModal 확인 모달.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(NavigationGuardModal.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/base/buttons, ui-core:components/foundations/featured-icon, ui:pages/AddServicePage

## ui:components/common/NextPrevious
페이지 번호 기반 목록의 이전/다음 페이지 이동을 그리는 NextPrevious 컴포넌트. PagingProps, PagingHandlerParams 를 쓴다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(NextPrevious.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataQuality/TestSuite/TestSuiteList, ui:components/IncidentManager, ui:components/TestLibrary/TestDefinitionList, ui:components/DataProducts/InputOutputPortsTab/PortsListView

## ui:components/common/NextPreviousWithOffset
오프셋 기반 페이징용 이전/다음 이동을 그리는 NextPreviousWithOffset 컴포넌트. NextPreviousWithOffsetProps 로 offset 과 limit 을 다룬다.
- 파일 2개
- 이어진 모듈: ui:components/Alerts/AlertDetails/AlertRecentEventsTab, schema:type, ui:constants, ui:utils

## ui:components/common/OverviewSection
엔티티 개요(Overview) 섹션과 요약 정보 항목을 그리는 모듈. OverviewSection 과 CommonEntitySummaryInfoV1 이 EntityInfoItemV1 목록을 보여 준다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CommonEntitySummaryInfoV1.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/foundations, ui:components/DataAssetSummaryPanelV1, ui:components/Entity/EntityInfoDrawer, ui:components/common/SectionWithEdit

## ui:components/common/OwnerLabel
소유자 아바타를 겹쳐 보여주는 OwnerAvatarStack 과, 넘치는 소유자를 표시하는 OwnerStackOverflow 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity, ui-core:components/base/avatar, ui-core:components/foundations

## ui:components/common/OwnerUserTeamList
소유자 사용자와 팀 목록의 아바타 크기, 글자 크기 상수(AVATAR_SIZE_CLASS_MAP 등)를 정의한다.
- 파일 1개
- 이어진 모듈: ui:components/common/OwnerLabel

## ui:components/common/PopOverCard
엔티티, 사용자, 팀 위에 마우스를 올리면 뜨는 팝오버 카드 모듈. UserPopOverCard, EntityPopOverCard 와 UserRoles, UserTeams, TeamPopoverContent 가 내용을 채운다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(EntityPopOverCard.tsx, PopoverContent.component.tsx, UserPopOverCard.interface.ts, UserRoles.component.tsx, UserTeams.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:hooks/popover, schema:entity/teams

## ui:components/common/ProfilePicture
사용자 프로필 사진 또는 이니셜 아바타를 그리는 ProfilePicture 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ProfilePicture.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/InboxPage/components, ui:utils, ui:components/ActivityFeed/ActivityFeedCardNew, ui:components/common/OwnerLabel

## ui:components/common/QueryBuilder
고급 검색용 쿼리 빌더 QueryBuilder 컴포넌트와 QueryBuilderProps 타입.
- 파일 2개
- 이어진 모듈: ui:utils/queryBuilder, ui:components/common/QueryBuilder/QueryBuilderCanvas, ui:components/Explore/AdvanceSearchProvider, ui:enums

## ui:components/common/QueryBuilder/QueryBuilderCanvas
쿼리 빌더 캔버스. 그룹 카드, 규칙 행(QueryBuilderRuleRow), 커넥터, 그룹 추가를 그리고 필드 노드와 규칙 인덱스를 만드는 유틸이 있다.
- 파일 10개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/buttons, ui-core:icons, ui:components/common/QueryBuilder

## ui:components/common/QueryBuilder/QueryBuilderCountBanner
쿼리 빌더 조건에 맞는 결과 개수를 보여주는 QueryBuilderCountBanner 컴포넌트.
- 파일 2개
- 이어진 모듈: ui-core:components/base/alert, ui-core:components/base/buttons, ui-core:components/base/skeleton, ui:components/common/QueryBuilder

## ui:components/common/QueryCount
테이블 등에 연결된 쿼리 개수를 보여 주는 QueryCount 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:constants, ui:enums, ui:hooks/useCustomLocation, ui:rest

## ui:components/common/QueryViewer
SQL 쿼리 내용을 읽기 전용으로 보여 주는 QueryViewer 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(QueryViewer.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/badges, ui-core:components/base/buttons, ui-core:components/base/card

## ui:components/common/ResizablePanels
크기를 끌어서 조절할 수 있는 좌우 패널 레이아웃 ResizablePanels 와 ResizableLeftPanels. ResizablePanelsProps 로 각 패널의 내용과 크기를 정한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ResizableLeftPanels.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/DocumentTitle, ui:pages/KPIPage, ui:utils, ui-core:components/base/box

## ui:components/common/RichTextEditor
마크다운 서식 입력 에디터 RichTextEditor 와 미리보기 컴포넌트 모음. RichTextEditorPreviewerV1 은 더보기 상태에 따라 내용을 줄여 보이고 TaskDescriptionPreviewer 는 태스크 설명을 보여 준다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(RichTextEditor.interface.ts, RichTextEditorPreviewNew.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/access-control, ui:utils, ui:components/BlockEditor, ui:pages/TasksPage/shared

## ui:components/common/RolesCard
사용자나 팀에 할당된 역할(Roles)을 카드로 보여 주는 RolesCard 컴포넌트.
- 파일 2개
- 이어진 모듈: schema:entity/teams, ui:components/Settings/Bot/BotDetails, ui:components/common/IconButtons, ui:components/common/RolesElement

## ui:components/common/RolesElement
역할(Role) 하나를 이름 라벨로 보여 주는 RolesElement 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RolesElement.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/teams, ui:components/common/RolesCard, ui:constants, ui:utils

## ui:components/common/SanitizedInput
입력값을 정제(sanitize)하며 받는 SanitizedInput 입력 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils

## ui:components/common/SearchBarComponent
목록 위에서 검색어를 입력하는 SearchBar 컴포넌트. SearchBarProps 로 검색어와 변경 동작을 받는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SearchBar.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataInsight, ui:components/common/Table, ui-core:components/base/input, ui:components/DataAssets/AssetsSelectionModal

## ui:components/common/SectionWithEdit
제목과 편집 버튼이 붙은 요약 패널 섹션 틀 SectionWithEdit. SectionWithEditProps 로 제목과 편집 동작을 받는다.
- 파일 2개
- 이어진 모듈: ui:components/Entity/EntityInfoDrawer, ui:components/common/DataQualitySection, ui:components/common/IconButtons, ui:components/common/OverviewSection

## ui:components/common/SelectableList
항목을 불러와 목록에서 고르는 SelectableList 컴포넌트. SelectableListProps 로 선택 값과 조회 동작을 받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SelectableList.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:utils, schema:type, ui-core:components/base/buttons

## ui:components/common/SelectionCardGroup
옵션을 카드 형태로 나열해 하나를 고르게 하는 SelectionCardGroup 과 SelectionCard. SelectionOption 으로 각 선택지를 정의한다.
- 파일 2개
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, ui:components/Settings/Services/AddIngestion/Steps, ui:components/common/Badge, ui:utils/DataQuality

## ui:components/common/Skeleton
여러 스켈레톤 로딩 컴포넌트가 공유하는 타입 정의 모음. SkeletonInterface, TitleBreadcrumbSkeletonProps, EntityListSkeletonProps 등이 있다.
- 파일 1개
- 이어진 모듈: ui:components/common/Skeleton/BreadCrumb, ui:components/common/Skeleton/CommonSkeletons/ControlElements, ui:components/common/Skeleton/CommonSkeletons/LabelCountSkeleton, ui:components/common/Skeleton/GlossaryV1

## ui:components/common/Skeleton/BreadCrumb
경로(브레드크럼) 영역의 로딩 상태를 보여 주는 TitleBreadcrumbSkeleton 스켈레톤 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/DataAssets/DataAssetsHeader, ui:components/common/Skeleton, ui:components/common/TitleBreadcrumb

## ui:components/common/Skeleton/CommonSkeletons/ControlElements
버튼 등 제어 요소 자리의 로딩 상태를 보여 주는 ControlElements 스켈레톤 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/DataQuality/TestSuite/TestSuitePipelineTab, ui:components/Settings/Services, ui:components/Settings/Services/Ingestion/IngestionListTable, ui:components/Settings/Services/Ingestion/MetadataAgentsWidget

## ui:components/common/Skeleton/CommonSkeletons/LabelCountSkeleton
라벨과 개수 표시 자리의 로딩 상태를 보여 주는 LabelCountSkeleton 스켈레톤 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/common/Skeleton, ui:components/common/Skeleton/MyData/EntityListSkeleton, ui:components/common/Skeleton/SummaryPanelSkeleton

## ui:components/common/Skeleton/EntityDetailWidgetSkeleton
엔티티 상세 페이지 위젯의 로딩 상태를 보여 주는 EntityDetailWidgetSkeleton 스켈레톤 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/DataAssets/CommonWidgets/widgets, ui:utils, ui-core:components/base/box, ui-core:components/base/skeleton

## ui:components/common/Skeleton/GlossaryV1
용어집(Glossary) 화면 왼쪽 패널의 로딩 상태를 보여 주는 GlossaryV1LeftPanelSkeleton 스켈레톤 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryV1LeftPanelSkeleton.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/skeleton, ui:components/common/Skeleton, ui:pages/Glossary/GlossaryLeftPanel, ui:utils

## ui:components/common/Skeleton/MyData/EntityListSkeleton
내 데이터 화면에서 엔티티 목록이 로딩되는 동안 보여주는 EntityListSkeleton 스켈레톤 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/MyData/Widgets/Common/WidgetWrapper, ui:components/common/Skeleton, ui:components/common/Skeleton/CommonSkeletons/LabelCountSkeleton, ui:utils

## ui:components/common/Skeleton/SummaryPanelSkeleton
엔티티 요약 패널이 로딩되는 동안 보여주는 SummaryPanelSkeleton 스켈레톤 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/DataAssetSummaryPanelV1, ui:components/Explore/EntitySummaryPanel/DataProductSummary, ui:components/Explore/EntitySummaryPanel/DomainSummary, ui:components/Explore/EntitySummaryPanel/GlossaryTermSummary

## ui:components/common/Skeleton/Tags
태그 화면의 왼쪽 패널(분류 목록)이 로딩되는 동안 보여주는 TagsLeftPanelSkeleton 스켈레톤 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TagsLeftPanelSkeleton.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/skeleton, ui:components/common/Skeleton, ui:pages/TagsPage, ui:utils

## ui:components/common/SliderWithInput
슬라이더와 숫자 입력창을 함께 보여주는 SliderWithInput 컴포넌트. 값 범위는 SliderWithInputProps 로 받는다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/Database/Profiler/TableProfiler/ProfilerSettingsModal

## ui:components/common/StatusAction
승인·거절 같은 상태 변경 동작을 버튼으로 보여주는 StatusAction 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Glossary/GlossaryTermTab

## ui:components/common/StatusBadge
상태 값을 색깔 배지로 보여주는 StatusBadge 와 StatusBadgeV2 컴포넌트. StatusType 과 StatusBadgeProps 를 정의한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(StatusBadge.component.tsx, StatusBadgeV2.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, ui-core:components/base/badges, ui:components/DataContract/ContractQualityFormTab

## ui:components/common/SuccessScreen
작업이 끝난 뒤 성공 메시지와 다음 동작 버튼을 보여주는 SuccessScreen 컴포넌트. SuccessScreenProps 로 문구를 받는다.
- 파일 1개
- 이어진 모듈: ui:constants, ui:components/DataQuality/AddDataQualityTest, ui:components/Settings/Services/AddIngestion, ui:components/common/AirflowMessageBanner

## ui:components/common/SummaryCard
숫자 요약을 카드로 보여주는 SummaryCard 와 SummaryCardV1 컴포넌트. 속성 타입은 SummaryCardProps 이다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SummaryCardV1.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/skeleton, ui:components/DataInsight, ui:components/Database/Profiler/TableProfiler/ColumnProfileTable, ui:components/Database/Profiler/TableProfiler/QualityTab

## ui:components/common/SummaryTagsDescription
엔티티 요약 패널 안에서 태그와 설명을 함께 보여주는 SummaryTagsDescription 컴포넌트. EntityWithDescription 타입을 쓴다.
- 파일 1개
- 이어진 모듈: ui:components/Tag/TagsViewer, ui:components/Explore/EntitySummaryPanel/DataProductSummary, ui:components/Explore/EntitySummaryPanel/DomainSummary, ui:components/Explore/EntitySummaryPanel/SummaryList

## ui:components/common/Table
공통 테이블 컴포넌트. TableV2 가 트리 행 펼침, 고정 열, 정렬, 선택, 클라이언트 페이지네이션을 처리하고 TableV2Utils 가 열 너비와 스타일을 계산한다.
- 파일 4개
- 이어진 모듈: ui:utils, ui:components/DataInsight, ui:components/Settings/Team/TeamDetails, ui:components/Settings/Services/Ingestion/IngestionListTable

## ui:components/common/Table/DraggableMenu
테이블 열 표시 메뉴에서 끌어 순서를 바꾸는 DraggableMenuItem 과 react-aria 용 DraggableMenuItemV2 컴포넌트.
- 파일 3개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/dropdown, ui-core:components/foundations, ui:components/common/Table

## ui:components/common/TableDataCardV2
검색 결과 등에서 테이블 엔티티를 카드로 보여주는 TableDataCardV2 컴포넌트. TableDataCardPropsV2 를 받는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TableDataCardV2.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity, ui-core:components/application/owner, ui:components/DataAssets/AssetsSelectionModal

## ui:components/common/TabsLabel
탭 제목과 개수를 함께 보여주는 TabsLabel 컴포넌트. TabProps 와 TabsLabelProps 를 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TabsLabel.component.tsx, TabsLabel.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:utils/Glossary, ui:utils/Database, ui:components/APIEndpoint/APIEndpointVersion

## ui:components/common/TagButton
태그를 버튼 모양으로 보여주고 클릭을 처리하는 TagButton 컴포넌트. TagButtonProps 를 받는다.
- 파일 1개
- 이어진 모듈: ui:utils

## ui:components/common/TagRenderer
태그 한 개를 종류에 맞춰 그리는 TagRenderer 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TagRenderer.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/tooltip, ui:components/MyData/Persona/PersonaSelectableList, ui:components/Settings/Team/TeamsSelectable, ui:components/Settings/Users/UsersProfile/UserProfileRoles

## ui:components/common/TagSelectableList
태그를 골라 지정하는 선택 목록 TagSelectableList 컴포넌트. TagSelectableListProps 로 선택 값과 저장 동작을 받는다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, ui:components/common/EntitySelectableList, schema:entity/data

## ui:components/common/TagSuggestion
태그를 검색해 고르는 자동완성 입력 TagSuggestion 컴포넌트. SelectOption 과 TagSuggestionProps 를 정의한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TagSuggestion.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, schema:entity/classification, schema:type

## ui:components/common/TagsSection
엔티티 요약 패널의 태그 영역을 보여주고 편집하는 TagsSection 컴포넌트. TagsSectionProps 를 받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TagsSection.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui:utils, ui-core:components/application/tag, ui-core:components/base/buttons

## ui:components/common/TeamTypeSelect
팀 유형(그룹, 부서 등)을 고르는 TeamTypeSelect 선택 컴포넌트. TeamTypeSelectProps 를 받는다.
- 파일 2개
- 이어진 모듈: schema:entity/teams, ui:components/Settings/Team/TeamDetails/TeamsHeaderSection, ui:utils

## ui:components/common/TestCaseStatusSummaryIndicator
테스트 케이스의 성공·실패·중단 개수를 한 줄 표시기로 보여주는 TestCaseStatusSummaryIndicator 컴포넌트.
- 파일 2개
- 이어진 모듈: schema:tests, ui:components/Database/Profiler/ProfilerDashboard, ui:components/Database/SchemaTable, ui:components/common/TestIndicator

## ui:components/common/TestIndicator
테스트 결과를 작은 표시기로 보여주는 TestIndicator 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Database/Profiler/TableProfiler, ui:components/common/TestCaseStatusSummaryIndicator

## ui:components/common/TierCard
티어(Tier) 등급을 카드 목록으로 보여주고 선택하는 TierCard 컴포넌트. CardWithListItems 와 TierCardProps 를 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TierCard.interface.ts, TierCard.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/classification, ui:utils, ui-core:components/application/accordion, ui-core:components/application/popover

## ui:components/common/TierSection
엔티티 요약 패널의 티어 영역을 보여주고 편집하는 TierSection 컴포넌트. TierSectionProps 를 받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TierSection.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui:utils, schema:entity/classification, ui-core:components/application/tag

## ui:components/common/TierWidget
엔티티에 티어를 지정하고 현재 티어를 보여주는 TierWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TierWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/classification, schema:entity/domains, schema:type

## ui:components/common/TitleBreadcrumb
경로를 따라 이동하는 빵부스러기 TitleBreadcrumb 컴포넌트. TitleLink 와 TitleBreadcrumbProps 를 정의한다.
- 파일 2개
- 이어진 모듈: ui:pages/PoliciesPage/PoliciesDetailPage, ui:utils, ui:components/DataAssets/DataAssetsVersionHeader, ui:components/Entity/EntityHeader

## ui:components/common/ToggleExpandButton
목록이나 트리를 모두 펼치거나 접는 ToggleExpandButton 컴포넌트. ToggleExpandButtonProps 를 받는다.
- 파일 2개
- 이어진 모듈: ui:components/APIEndpoint/APIEndpointSchema, ui:components/Topic/TopicSchema, ui:constants, ui:pages/SearchIndexDetailsPage/SearchIndexFieldsTable

## ui:components/common/UserSelectableList
사용자를 검색해 고르는 UserSelectableList 컴포넌트. UserSelectableListProps 로 선택 값과 저장 동작을 받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserSelectableList.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:rest

## ui:components/common/UserTag
사용자 이름과 프로필 사진을 작은 태그로 보여주는 UserTag 컴포넌트. UserTags 와 UserTagSize 타입을 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserTag.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/MyData/Persona/AddEditPersona, ui:components/common/UserTeamSelectableList, ui:components/common/UserTeamSelectableListSearchInput, ui:pages/TasksPage/shared

## ui:components/common/UserTeamSelectableList
사용자와 팀을 탭으로 나눠 고르는 UserTeamSelectableList 컴포넌트. 팀 항목은 TeamListItemRenderer 가 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(UserTeamSelectableList.component.tsx, UserTeamSelectableList.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/UserTag, ui:components/common/UserTeamSelectableListSearchInput, ui:enums

## ui:components/common/UserTeamSelectableListSearchInput
UserTeamSelectableList 안에서 사용자·팀을 검색하는 입력창 UserTeamSelectableListSearchInput 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserTeamSelectableListSearchInput.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/UserTag, ui:components/common/UserTeamSelectableList, ui:utils, schema:entity/teams

## ui:components/common/ValueRendererOnEditCell
테이블 셀 편집 모드에서 값 종류에 맞춰 입력 방식을 보여주는 ValueRendererOnEditCell 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils/CSV

## ui:components/common/ViewToggle
목록 보기와 카드 보기를 바꾸는 ViewToggle 컴포넌트. ViewMode 타입을 정의한다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/button-group, ui:components/DataProduct, ui:components/Domain/SubDomainsTable, ui:components/DomainListing

## ui:components/common/WidgetActionButton
위젯 머리글의 수정, 추가, 댓글, 요청 버튼인 WidgetEditButton, WidgetPlusButton, WidgetCommentButton, WidgetRequestButton 을 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WidgetActionButton.interface.ts); 이름은 그대로
- 이어진 모듈: ui:components/Glossary/GlossaryTerms/tabs, ui-core:components/base/buttons, ui-core:components/base/tooltip, ui:components/Classifications/ClassificationDetails

## ui:components/common/WidgetCard
제목과 동작 버튼, 본문을 담는 위젯 카드 WidgetCard 컴포넌트. WidgetCardProps 를 받는다.
- 파일 2개
- 이어진 모듈: ui:components/Glossary/GlossaryTerms/tabs, ui-core:components/base/buttons, ui-core:components/base/card, ui-core:components/base/tooltip

## ui:components/common/atoms/ProfilePicture
사용자 프로필 사진 또는 이름 첫 글자를 보여주는 ProfilePicture 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ProfilePicture.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/teams, ui-core:components/base/avatar, ui-core:components/foundations

## ui:components/common/atoms/actions
엔티티 삭제 확인과 삭제 호출을 core-components 로 처리하는 useDelete 훅.
- 파일 1개
- 이어진 모듈: ui:utils, ui-core:components/base/badges, ui-core:components/base/buttons, ui:components/DataProduct

## ui:components/common/atoms/compositions
목록 화면의 동작 처리 useActionHandlers 와 목록 데이터, 선택, 페이지, 검색을 묶는 useListingData 훅.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useListingData.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/atoms/data, ui:components/common/atoms/shared, ui:components/DataProduct/hooks, ui:components/Explore

## ui:components/common/atoms/data
목록 데이터를 가져오는 useDataFetching, 선택 상태 useSelectionState, URL 쿼리와 상태를 맞추는 useUrlState 훅.
- 파일 3개
- 이어진 모듈: ui:components/common/atoms/compositions, ui:components/common/atoms/shared, ui:utils, ui:components/Explore

## ui:components/common/atoms/domain/compositions
도메인 목록 화면의 데이터, 필터, 열, 동작을 묶어 제공하는 useDomainListing 훅.
- 파일 1개
- 이어진 모듈: ui:components/common/atoms/domain/ui, ui:constants, schema:entity/domains, ui:components/Domain/SubDomainsTable/hooks

## ui:components/common/atoms/domain/ui
도메인과 데이터 제품 목록의 UI 조각. useDomainColumns, useDomainTableColumns, useDomainFilters 훅과 이름, 유형, 소유자, 전문가, 태그 셀 렌더러(domainFieldRenderers)를 둔다.
- 파일 8개
- 이어진 모듈: ui:utils, schema:entity/domains, ui:constants, ui:enums

## ui:components/common/atoms/drawer
오른쪽 서랍(drawer) UI 훅 모음. useDrawer, useFormDrawer, useCompositeDrawer 와 머리글, 본문, 하단 버튼 훅, AiFormModal 이 있다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AiFormModal.tsx, useDrawerFooter.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/slideout-menus, ui-core:components/base/buttons, ui-core:components/foundations, ui:components/DataQuality/AddDataQualityTest/components

## ui:components/common/atoms/filters
목록 화면의 빠른 필터 선택을 다루는 useFilterSelection 과 useQuickFiltersWithComponent 훅.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useQuickFiltersWithComponent.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Explore, ui-core:components/base/buttons, ui:components/TestLibrary/TestDefinitionList, ui:components/common/atoms/domain/ui

## ui:components/common/atoms/navigation
목록 화면 머리글 usePageHeader, 제목과 개수 useTitleAndCount, 검색창 useListSearchInput 훅과 PageHeaderRenderer 타입.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(usePageHeader.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataProduct, ui:components/DomainListing, ui-core:components/base/badges, ui-core:components/base/buttons

## ui:components/common/atoms/pagination
목록 화면의 현재 페이지와 페이지 크기를 관리하는 usePaginationState 훅.
- 파일 1개
- 이어진 모듈: ui:components/common/atoms/compositions, ui:components/common/atoms/shared, ui:pages/ColumnBulkOperations/ColumnGrid/hooks

## ui:components/common/atoms/shared
목록 화면 아톰이 공유하는 타입 모음. URL 상태, 데이터 조회, 페이지네이션, 선택, 필터, 열 설정, ListingData 같은 인터페이스를 정의한다.
- 파일 1개
- 이어진 모듈: ui:components/common/atoms/compositions, ui:components/common/atoms/data, ui:components/common/atoms/domain/ui, ui:components/DataProduct/hooks

## ui:components/common/atoms/shared/utils
목록에 검색어나 필터가 걸려 있는지 판단하는 hasActiveSearchOrFilter 함수.
- 파일 1개
- 이어진 모듈: ui:components/DataProduct, ui:components/Domain/SubDomainsTable, ui:components/DomainListing, ui:components/common/atoms/shared
