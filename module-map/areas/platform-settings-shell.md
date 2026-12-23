# 영역: platform-settings-shell

상단 앱 바와 검색 제안, 상세 페이지 커스터마이징, 설정 화면 같은 플랫폼 공통 UI 셸 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/AppBar
상단 앱 바의 검색창에 뜨는 검색어 제안 목록. Suggestions 와 SearchOptions 가 엔티티별 검색 결과 항목을 보여 준다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/GlobalSearchBar, ui:components/MyData/CustomizableComponents/CustomiseLandingPageHeader, ui:components/common/Loader

## ui:components/AppContainer
로그인 뒤 앱의 전체 틀을 그리는 AppContainer 컴포넌트. 사이드바, 상단 바, 라우터를 한데 묶는다.
- 파일 1개
- 이어진 모듈: ui:hooks, ui:rest, ui:utils, schema:configuration

## ui:components/AppModeSwitcher
클래식과 AI 인터페이스 모드를 전환하는 AppModeSwitcher, 내비바 프로필 메뉴의 InterfaceModeMenuItem.
- 파일 2개
- 이어진 모듈: ui:constants, ui:hooks, ui-core:components/application/popover, ui-core:components/base/box

## ui:components/AppSidebar
화면 왼쪽의 앱 사이드바 메뉴를 그리는 AppSidebar 컴포넌트. 메뉴 항목과 현재 경로 강조를 다룬다.
- 파일 1개
- 이어진 모듈: ui:components/AppContainer, ui:components/MyData/LeftSidebar, ui:components/Sidebar, ui:utils

## ui:components/AuditLog
감사 로그(Audit Log) 화면. AuditLogList 가 로그 항목 목록을, AuditLogFilters 가 사용자, 엔티티, 기간 등의 필터를 보여 준다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AuditLogFilters.component.tsx, AuditLogList.component.tsx, AuditLogList.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:types, ui:components/discovery/personal-space/Profile/tabs/access-control, ui:enums

## ui:components/Customization/CustomizeTabWidget
페이지 커스터마이징 화면에서 탭의 위젯을 끌어 놓아 배치하는 CustomizeTabWidget. tabLayouts 와 leftPanelWidget 이 바뀔 때만 위젯 배열을 다시 만든다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomizeTabWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:utils/CustomizePage, schema:system/ui, ui:pages/CustomizablePage

## ui:components/Customization/GenericProvider
상세 페이지의 데이터를 하위 위젯에 전달하는 GenericProvider 와 GenericContext. useGenericContext 훅으로 엔티티 데이터와 권한 등을 꺼내 쓴다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(GenericProvider.interface.ts, GenericProvider.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/DataAssets/CommonWidgets/widgets, ui:components/Database/ColumnDetailPanel, schema:entity

## ui:components/Customization/GenericTab
엔티티 상세 페이지의 공통 탭인 GenericTab. 위젯 배치를 렌더링하며 LeftPanelContainer 와 DynamicHeightWidget 으로 왼쪽 패널과 위젯 높이를 다룬다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DynamicHeightWidget.tsx, GenericTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:pages/CustomizablePage, schema:system/ui, ui:constants

## ui:components/Customization/GenericWidget
커스터마이징된 레이아웃 안에서 위젯 하나를 그리는 GenericWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GenericWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:pages/CustomizablePage, ui:utils/CustomizeGlossaryTerm, schema:system/ui

## ui:components/Learning
Learning 리소스의 카테고리(ResourceCategory), 유형, 난이도와 LEARNING_CATEGORIES, 배지 색상(CATEGORY_BADGE_COLORS)을 정의하는 인터페이스 모듈.
- 파일 1개
- 이어진 모듈: ui-core:components/base/badges, ui:components/Learning/LearningResourceCard, ui:components/Learning/ResourcePlayer, ui:pages/LearningResourcesPage

## ui:components/Learning/LearningDrawer
학습 리소스 목록을 보여 주는 LearningDrawer 패널 컴포넌트와 LearningDrawerProps 타입을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LearningDrawer.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Learning/LearningIcon, ui:components/Learning/LearningResourceCard, ui:components/Learning/ResourcePlayer, ui:rest

## ui:components/Learning/LearningIcon
학습 리소스를 여는 진입 아이콘 LearningIcon 컴포넌트와 LearningIconProps 타입을 둔다.
- 파일 2개
- 이어진 모듈: ui-core:components/application/popover, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/Learning/LearningResourceCard
학습 리소스 하나를 카드로 표시하는 LearningResourceCard 컴포넌트와 LearningResourceCardProps 타입을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LearningResourceCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/badges, ui-core:components/application/popover, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/Learning/ResourcePlayer
학습 리소스를 재생하는 ResourcePlayerModal 과 그 안에서 쓰는 VideoPlayer, StorylaneTour, ArticleViewer 뷰어 컴포넌트.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ResourcePlayerModal.component.tsx, VideoPlayer.component.tsx); 이름은 그대로
- 이어진 모듈: ui:rest, ui:utils, ui-core:components/application/modals, ui-core:components/base/badges

## ui:components/MyData/CustomizableComponents/AddDetailsPageWidgetModal
상세 페이지 사용자 지정 시 위젯을 추가하는 AddDetailsPageWidgetModal 모달 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddDetailsPageWidgetModal.tsx); 이름은 그대로
- 이어진 모듈: ui:components/MyData/CustomizableComponents/AddWidgetModal, ui:enums, schema:entity/docStore, ui-core:components/application/tabs

## ui:components/MyData/CustomizableComponents/AddWidgetModal
홈 화면 사용자 지정에서 위젯을 추가하는 AddWidgetModal 과 탭 내용 AddWidgetTabContent, WidgetSizeInfo 타입.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddWidgetModal.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/docStore, ui:components/MyData/CustomizableComponents/AddDetailsPageWidgetModal, ui:enums

## ui:components/MyData/CustomizableComponents/AllWidgetsContent
사용자 지정 화면에서 추가 가능한 모든 위젯 목록을 보여 주는 AllWidgetsContent 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity/docStore, ui:components/MyData/CustomizableComponents/CustomiseHomeModal, ui:components/MyData/CustomizableComponents/WidgetCard, ui:enums

## ui:components/MyData/CustomizableComponents/CustomiseGlossaryTermDetailPage
용어집 용어 상세 페이지의 레이아웃을 사용자 지정하는 CustomiseGlossaryTermDetailPage 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:pages/CustomizablePage, schema:system/ui, ui:components/AppRouter, ui:components/Customization/CustomizeTabWidget

## ui:components/MyData/CustomizableComponents/CustomiseHomeModal
홈 화면 사용자 지정 옵션을 고르는 CustomiseHomeModal 모달 컴포넌트와 CustomiseHomeModalProps 타입.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/docStore, ui:constants, ui:enums

## ui:components/MyData/CustomizableComponents/CustomiseLandingPageHeader
마이데이터 랜딩 페이지 커스터마이징 헤더. CustomiseLandingPageHeader, 검색창 CustomiseSearchBar, 최근 조회 캐러셀(RecentlyViewedCarousel)을 둔다.
- 파일 5개
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, ui:components/AppBar

## ui:components/MyData/CustomizableComponents/CustomizablePageHeader
사용자 지정 페이지 상단 헤더를 그리는 CustomizablePageHeader 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:system/ui, ui:components/Modals/UnsavedChangesModal, ui:components/MyData/CustomizableComponents/CustomiseGlossaryTermDetailPage

## ui:components/MyData/CustomizableComponents/CustomizeMyData
홈 화면 위젯을 드래그해 배치하는 CustomizeMyData 컴포넌트. 레이아웃 변경 핸들러가 불필요한 재렌더링을 막는다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:system/ui, ui:pages/CustomizablePage, schema:entity/docStore

## ui:components/MyData/CustomizableComponents/EmptyWidgetPlaceholder
위젯이 없는 자리에 보여 주는 EmptyWidgetPlaceholder 와 EmptyWidgetPlaceholderV1 컴포넌트.
- 파일 4개
- 이어진 모듈: ui:enums, ui:components/Customization/CustomizeTabWidget, ui:components/Customization/GenericTab, ui:components/MyData/Widgets/Common/WidgetWrapper

## ui:components/MyData/CustomizableComponents/WidgetCard
사용자 지정 화면에서 위젯 하나를 감싸는 WidgetCard 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity/docStore, schema:system/ui, ui:components/MyData/CustomizableComponents/AllWidgetsContent, ui:pages/CustomizablePage

## ui:components/MyData/FeedWidget
홈 화면의 피드 위젯 MyFeedWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FeedWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:constants, ui:utils, ui:components/ActivityFeed/ActivityFeedList

## ui:components/MyData/GithubStarCard
홈 화면에서 GitHub 스타를 안내하는 GithubStarCard 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GithubStarCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, ui:components/NavBar, ui:hooks

## ui:components/MyData/HeaderTheme
홈 화면 헤더의 테마(배경) 표시를 담당하는 HeaderTheme 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/MyData/CustomizableComponents/CustomiseHomeModal, ui:components/MyData/CustomizableComponents/CustomiseLandingPageHeader, ui:constants

## ui:components/MyData/LandingPageWidgetRenderer
위젯 키에 따라 홈 화면 위젯을 골라 렌더링하는 LandingPageWidgetRenderer 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:pages/CustomizablePage, ui:pages/MyDataPage, ui:utils

## ui:components/MyData/LeftSidebar
왼쪽 사이드바 메뉴. LeftSidebar 가 LeftSidebarItem 항목들을 그리며 LeftSidebarItem 타입을 정의한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LeftSidebar.interface.ts); 없어진 이름: LeftSidebarItem
- 이어진 모듈: ui:utils, ui:constants, ui:components/AppSidebar, ui:components/Auth/AuthProviders

## ui:components/MyData/MyDataWidget
홈 화면에서 내 데이터 목록을 보여 주는 MyDataWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MyDataWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:constants, schema:tests

## ui:components/MyData/Persona/AddEditPersona
페르소나를 추가하고 수정하는 폼 AddEditPersonaForm 과 AddPersonaFormProps 타입.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/teams, ui:components/common/UserTag, ui:constants

## ui:components/MyData/Persona/PersonaDetailsCard
페르소나 정보를 카드로 보여 주는 PersonaDetailsCard 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/teams, ui:components/AppRouter, ui:components/common/RichTextEditor

## ui:components/MyData/Persona/PersonaSelectableList
페르소나를 고르는 선택 목록 컴포넌트. PersonaSelectableList 와 항목 렌더러 PersonaListItemRenderer, props 타입 PersonaSelectableListProps 를 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PersonaSelectableList.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity, ui:components/Settings/Team/TeamDetails/TeamsHeaderSection, ui:components/Settings/Users/UserProfilePersona

## ui:components/MyData/RightSidebar
내 데이터 화면 오른쪽 사이드바의 AnnouncementsWidget(공지)과 FollowingWidget(팔로우 중인 자산) 위젯을 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FollowingWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:constants, ui:pages/CustomizablePage

## ui:components/MyData/WelcomeScreen
내 데이터 화면에서 처음 보이는 WelcomeScreen 환영 화면 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:constants, ui:hooks, ui:pages/MyDataPage, ui:utils

## ui:components/MyData/Widgets/AnnouncementsWidgetV1
내 데이터 화면의 공지 위젯 AnnouncementsWidgetV1. 공지 카드 목록을 보여주고 위젯 공통 틀을 사용한다.
- 파일 1개
- 이어진 모듈: ui:components/MyData/CustomizableComponents/CustomiseLandingPageHeader, ui:components/MyData/Widgets/AnnouncementsWidgetV1/AnnouncementCardV1, ui:components/MyData/Widgets/Common/WidgetWrapper, ui:constants

## ui:components/MyData/Widgets/AnnouncementsWidgetV1/AnnouncementCardV1
공지 위젯에 쓰는 카드 AnnouncementCardV1 과 그 내용부 AnnouncementCardV1Content 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AnnouncementCardV1Content.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/AppRouter, ui:components/DataMarketplace/AnnouncementsWidgetV2, ui:components/MyData/Widgets/AnnouncementsWidgetV1

## ui:components/MyData/Widgets/Common/WidgetEmptyState
내 데이터 위젯에서 보여줄 데이터가 없을 때 표시하는 빈 상태 컴포넌트 WidgetEmptyState.
- 파일 1개
- 이어진 모듈: ui:components/KnowledgeCenter/KnowledgeCenterWidget, ui:components/MyData/FeedWidget, ui:components/MyData/MyDataWidget, ui:components/MyData/RightSidebar

## ui:components/MyData/Widgets/Common/WidgetFooter
내 데이터 위젯 하단에 붙는 공통 푸터 WidgetFooter 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/KnowledgeCenter/KnowledgeCenterWidget, ui:components/MyData/FeedWidget, ui:components/MyData/MyDataWidget, ui:components/MyData/RightSidebar

## ui:components/MyData/Widgets/Common/WidgetHeader
내 데이터 위젯 상단의 공통 헤더 WidgetHeader 와 더보기 메뉴 항목 상수 WIDGET_MORE_MENU_ITEMS.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WidgetHeader.tsx); 이름은 그대로
- 이어진 모듈: ui:components/KnowledgeCenter/KnowledgeCenterWidget, ui:components/MyData/FeedWidget, ui:components/MyData/MyDataWidget, ui:components/MyData/RightSidebar

## ui:components/MyData/Widgets/Common/WidgetMoreOptions
위젯 헤더의 더보기(…) 메뉴 WidgetMoreOptions. MoreOption 목록을 받아 드롭다운으로 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/MyData/Widgets/Common/WidgetHeader, ui:utils/LandingPageWidget

## ui:components/MyData/Widgets/Common/WidgetSortFilter
위젯의 정렬 기준을 고르는 WidgetSortFilter 드롭다운. SortOption 목록을 받는다.
- 파일 1개
- 이어진 모듈: ui:components/MyData/Widgets/Common/WidgetHeader

## ui:components/MyData/Widgets/Common/WidgetWrapper
내 데이터 위젯을 감싸 레이아웃과 편집 동작을 맡는 WidgetWrapper 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/KnowledgeCenter/KnowledgeCenterWidget, ui:components/MyData/CustomizableComponents/EmptyWidgetPlaceholder, ui:components/MyData/FeedWidget, ui:components/MyData/MyDataWidget

## ui:components/MyData/Widgets/CuratedAssetsWidget
Curated Assets 위젯. 조건으로 고른 자산을 보여주며 정렬 키와 더보기 메뉴 상수(CURATED_ASSETS_SORT_BY_KEYS 등)를 둔다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, schema:type

## ui:components/MyData/Widgets/CuratedAssetsWidget/AdvancedAssetsFilterField
Curated Assets 설정 모달에서 자산 조회 조건을 고르는 고급 필터 필드 AdvancedAssetsFilterField.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AdvancedAssetsFilterField.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/MyData/Widgets/CuratedAssetsWidget/CuratedAssetsModal, ui:components/Explore/AdvanceSearchProvider, ui:components/common/QueryBuilder

## ui:components/MyData/Widgets/CuratedAssetsWidget/CuratedAssetsModal
Curated Assets 위젯 설정 모달 CuratedAssetsModal. 설정 타입 CuratedAssetsConfig 와 props 를 interface 파일에 둔다.
- 파일 2개
- 이어진 모듈: ui:components/MyData/Widgets/CuratedAssetsWidget/AdvancedAssetsFilterField, ui:components/MyData/Widgets/CuratedAssetsWidget/SelectAssetTypeField, ui:utils, ui:components/MyData/Widgets/CuratedAssetsWidget

## ui:components/MyData/Widgets/CuratedAssetsWidget/SelectAssetTypeField
Curated Assets 설정에서 자산 유형을 선택하는 필드 SelectAssetTypeField.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SelectAssetTypeField.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/MyData/Widgets/CuratedAssetsWidget/CuratedAssetsModal, ui:utils, ui:components/Explore/AdvanceSearchProvider, ui:constants

## ui:components/MyData/Widgets/DataAssetsWidget
내 데이터 화면의 DataAssetsWidget. 데이터 자산 목록을 보여주고 정렬 키 상수 DATA_ASSETS_SORT_BY_KEYS 와 옵션을 둔다.
- 파일 2개
- 이어진 모듈: ui:constants, ui:enums, ui:utils, ui:components/MyData/Widgets/Common/WidgetEmptyState

## ui:components/MyData/Widgets/DataAssetsWidget/DataAssetCard
DataAssetsWidget 안에서 자산 하나를 보여주는 카드 DataAssetCard 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/MyData/Widgets/DataAssetsWidget, ui:components/common/Badge

## ui:components/MyData/Widgets/DataProductsWidget
내 데이터 화면의 DataProductsWidget. 데이터 프로덕트 목록과 정렬 키 DATA_PRODUCTS_SORT_BY_KEYS, 옵션을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataProductsWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:rest

## ui:components/MyData/Widgets/DomainsWidget
내 데이터 화면의 DomainsWidget. 도메인 목록을 보여주고 정렬 키 DOMAIN_SORT_BY_KEYS 와 옵션을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DomainsWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:rest

## ui:components/MyData/Widgets/KPIWidget
내 데이터 화면의 KPIWidget. KPI 진행 상황을 차트로 보여주며 props 타입 KPIWidgetProps 를 interface 파일에 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KPIWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:rest, schema:dataInsight/kpi

## ui:components/MyData/Widgets/KPIWidget/KPILegend
KPIWidget 차트 아래에 KPI 항목별 색과 이름을 표시하는 KPILegend 범례 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KPILegend.tsx); 이름은 그대로
- 이어진 모듈: schema:api/dataInsight/kpi, ui:components/MyData/Widgets/KPIWidget, ui:hooks/insights, ui:interface

## ui:components/MyData/Widgets/MyTaskWidget
내 데이터 화면의 MyTaskWidget. 사용자에게 할당된 태스크 목록을 보여준다.
- 파일 1개
- 이어진 모듈: ui:constants, ui:enums, ui:utils, ui:components/ActivityFeed/ActivityFeedProvider

## ui:components/MyData/Widgets/TotalDataAssetsWidget
내 데이터 화면의 TotalDataAssetsWidget. 전체 데이터 자산 수를 보여주고 정렬 상수와 TotalDataAssetsWidgetProps 를 둔다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TotalDataAssetsWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:hooks

## ui:components/NavBar
상단 내비게이션 바 NavBar 컴포넌트와 팝업 알림 설정을 담는 PopupAlertClassBase.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(NavBar.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:utils/i18next, ui:components/Entity/EntityExportModalProvider, ui:components/NotificationBox

## ui:components/Settings/Alerts/AlertsDetails
알림(Alert) 상세 화면. AlertDetailsComponent 가 알림 설정과 정보를 보여 준다.
- 파일 1개
- 이어진 모듈: ui:components/PageHeader, ui:components/common/TitleBreadcrumb, ui:utils/Alerts, schema:events

## ui:components/Settings/Applications/AppDetails
애플리케이션 상세 화면. AppDetails 가 설정, 스케줄, 최근 실행, 라이브 인덱싱 탭을 그리고 ApplicationsClassBase 가 앱 로고와 스키마를 로드한다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/applications, ui:constants, schema:entity

## ui:components/Settings/Applications/AppInstallVerifyCard
애플리케이션 설치 확인 카드. AppInstallVerifyCard 컴포넌트가 설치 전 앱 정보를 확인하는 단계를 보여 준다.
- 파일 2개
- 이어진 모듈: schema:entity/applications/marketplace, ui:components/Settings/Applications/AppLogo, ui:components/common/BrandImage, ui:components/common/PopOverCard

## ui:components/Settings/Applications/AppLiveIndexing
애플리케이션의 실시간 인덱싱(Live Indexing) 상태를 보여 주는 AppLiveIndexing 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:components/common/StatusBadge, ui:components/common/Table, schema:entity/applications, schema:type

## ui:components/Settings/Applications/AppLogo
애플리케이션 로고를 그리는 AppLogo 컴포넌트. 앱 카드와 상세 화면에서 쓰인다.
- 파일 1개
- 이어진 모듈: ui:components/Settings/Applications/AppDetails, ui:components/Settings/Applications/AppInstallVerifyCard, ui:components/Settings/Applications/ApplicationCard, ui:components/Settings/Applications/MarketPlaceAppDetails

## ui:components/Settings/Applications/AppLogsViewer
앱 실행 로그 뷰어. AppLogsViewer 가 작업 통계와 엔티티별 재색인 통계를 보여 주고 ReindexFailures 가 재색인 실패 목록을 표시한다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/applications, ui:components/common/Table, ui:constants

## ui:components/Settings/Applications/AppRunsHistory
애플리케이션 실행 이력 표. AppRunsHistory 컴포넌트가 AppRunRecordWithId 목록을 조회해 상태와 실행 시간을 보여 준다.
- 파일 2개
- 이어진 모듈: schema:entity/applications, ui:utils, ui:components/Settings/Applications/AppDetails, ui:components/Settings/Applications/AppSchedule

## ui:components/Settings/Applications/AppSchedule
애플리케이션 실행 스케줄 설정 화면. AppSchedule 컴포넌트가 AppScheduleProps 로 크론 주기를 선택하고 저장한다.
- 파일 2개
- 이어진 모듈: schema:entity/applications, ui:components/Settings/Applications/AppDetails, ui:components/Settings/Applications/AppRunsHistory, ui:components/Settings/Services/AddIngestion/Steps

## ui:components/Settings/Applications/ApplicationCard
애플리케이션 목록에서 앱 하나를 카드로 보여 주는 ApplicationCard 컴포넌트. ApplicationCardProps 로 앱 정보를 받는다.
- 파일 2개
- 이어진 모듈: ui:components/Settings/Applications/AppLogo, ui:components/common/RichTextEditor, ui:pages/Application, ui:pages/MarketPlacePage

## ui:components/Settings/Applications/ApplicationConfiguration
애플리케이션 설정 폼. ApplicationConfiguration 컴포넌트가 앱의 설정 스키마로 폼을 그리고 값을 저장한다.
- 파일 1개
- 이어진 모듈: ui:components/Settings/Applications/AppDetails, schema:entity/applications, schema:entity/applications/marketplace, ui:components/common/FormBuilder

## ui:components/Settings/Applications/ApplicationsProvider
설치된 애플리케이션 목록을 공유하는 컨텍스트. ApplicationsProvider 가 값을 제공하고 useApplicationsProvider 훅으로 읽는다.
- 파일 2개
- 이어진 모듈: ui:components/AppRouter, schema:entity, ui:components/Settings/Applications/AppDetails, ui:components/Settings/Applications/plugins

## ui:components/Settings/Applications/MarketPlaceAppDetails
마켓플레이스 앱 상세 화면. MarketPlaceAppDetails 컴포넌트가 앱 설명과 설치 버튼을 보여 주고 ApplicationTabs 로 탭을 구분한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/Settings/Applications/AppDetails, ui:rest, schema:entity/applications/marketplace

## ui:components/Settings/Applications/McpApplicationConfiguration
MCP 애플리케이션 설정 폼. McpApplicationConfiguration 컴포넌트가 Base URL 과 허용 origin 목록을 편집한다.
- 파일 1개
- 이어진 모듈: ui:components/Settings/Applications/AppDetails, ui:enums, ui:utils, schema:configuration

## ui:components/Settings/Applications/plugins
애플리케이션 플러그인 인터페이스. AppPlugin 과 PluginRouteProps 가 플러그인 경로와 사이드바 항목이 붙을 위치(RoutePosition)를 정의한다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/Settings/Applications/ApplicationsProvider, ui:components/Settings/Applications/AppDetails, ui:components/discovery/context-center

## ui:components/Settings/Bot/BotDetails
봇(Bot) 상세 화면. BotDetails 가 봇 정보를 보여 주고 AuthMechanism 과 AuthMechanismForm 이 봇 인증 토큰과 방식을 관리한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AuthMechanism.tsx, BotDetails.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/teams, ui:components/Settings/Users/AccessTokenCard, ui:constants

## ui:components/Settings/Bot/BotListV1
봇 목록 화면. BotListV1 컴포넌트가 커서 기반 페이지네이션으로 봇을 조회해 표로 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BotListV1.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:enums, schema:type

## ui:components/Settings/CustomProperty
엔티티의 커스텀 속성 표. CustomPropertyTable 컴포넌트가 CustomPropertyTableProp 으로 속성 목록을 보여 주고 수정과 삭제를 연결한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CustomPropertyTable.interface.ts, CustomPropertyTable.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, schema:type, ui:components/common/Table

## ui:components/Settings/CustomProperty/AddCustomProperty
커스텀 속성 추가 화면. AddCustomProperty 컴포넌트가 속성 이름, 타입, 설명을 입력받아 엔티티 타입에 추가한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddCustomProperty.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:enums, schema:entity

## ui:components/Settings/CustomProperty/EditCustomPropertyModal
커스텀 속성 수정 모달. EditCustomPropertyModal 이 FormData 로 속성 설명과 타입별 설정을 고쳐 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EditCustomPropertyModal.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui:components/Settings/CustomProperty, ui:components/common/Banner, ui:components/common/EntityDescription/EntityAttachmentProvider

## ui:components/Settings/Email/EmailConfigForm
이메일 설정 폼. EmailConfigForm 컴포넌트가 SMTP 서버, 계정, 발신자 정보를 입력받아 저장한다.
- 파일 1개
- 이어진 모듈: ui:constants, schema:email, ui:pages/EditEmailConfigPage

## ui:components/Settings/Email/TestEmail
테스트 이메일 발송 화면. TestEmail 컴포넌트가 받는 사람 주소를 입력받아 이메일 설정이 동작하는지 확인한다.
- 파일 1개
- 이어진 모듈: ui:constants, ui:pages/EmailConfigSettingsPage, ui:rest, ui:utils

## ui:components/Settings/Persona/CustomizeUI
페르소나별 UI 사용자 지정 화면. CustomizeUI 컴포넌트가 페르소나에 적용할 메뉴와 페이지 구성을 고르게 한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomizeUI.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Settings/SettingItemCard, ui:constants, ui:hooks, ui:hooks/useCustomLocation

## ui:components/Settings/Services
서비스 목록 화면. Services 컴포넌트가 데이터베이스, 메시징 등 서비스 유형별 서비스를 조회해 표나 카드로 보여 준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:components/common/RichTextEditor, ui:enums

## ui:components/Settings/Services/AddIngestion
인제스천 파이프라인 추가와 편집 화면. AddIngestion 컴포넌트가 단계별로 워크플로 설정을 받고 AddIngestionHandle 로 외부에서 제어된다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, schema:api/services/ingestionPipelines

## ui:components/Settings/Services/AddIngestion/IngestionNameCard
인제스천 파이프라인 이름 입력 카드. IngestionNameCard 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components/base/input, ui:components/Settings/Services/AddIngestion

## ui:components/Settings/Services/AddIngestion/IngestionObjectFieldTemplate
인제스천 워크플로 폼의 객체 필드 레이아웃. IngestionObjectFieldTemplate 이 RJSF 객체 속성을 접이식 영역으로 그린다.
- 파일 1개
- 이어진 모듈: ui:constants, ui-core:components/base/buttons, ui-core:components/base/card, ui-core:components/base/divider

## ui:components/Settings/Services/AddIngestion/IngestionOwnersField
수집(Ingestion) 추가 단계에서 소유자를 고르는 IngestionOwnersField 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components/base/input, schema:entity, ui-core:components/application/owner, ui:components/Settings/Services/AddIngestion

## ui:components/Settings/Services/AddIngestion/Steps
수집 스케줄 단계. ScheduleInterval 과 ScheduleSelectionCards 가 주기를 고르고 validateCronExpression 이 크론 표현식을 검증한다.
- 파일 6개
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, ui:constants, ui:utils, ui-core:components/application/form-field

## ui:components/Settings/Services/AddService/ServiceFlowStepper
서비스 추가 단계 진행 표시. ServiceFlowStepper 컴포넌트가 서비스 생성 흐름의 현재 단계를 보여 준다.
- 파일 1개
- 이어진 모듈: ui:components/Settings/Services/AddIngestion, ui:pages/AddServicePage, ui:pages/EditConnectionFormPage, ui:pages/EmbeddedAddServicePage

## ui:components/Settings/Services/AddService/ServiceNameCard
서비스 이름 입력 카드. ServiceNameCard 컴포넌트가 서비스 추가 단계에서 이름을 받는다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/input, ui:components/common/RichTextEditor, ui:pages/AddServicePage

## ui:components/Settings/Services/AddService/Steps
서비스 추가의 서비스 유형 선택 단계. SelectServiceType 컴포넌트가 SelectServiceTypeProps 로 유형 목록에서 하나를 고르게 한다.
- 파일 2개
- 이어진 모듈: schema:entity/services, ui:constants, ui:enums, ui:utils

## ui:components/Settings/Services/Ingestion
서비스의 인제스천 탭. Ingestion 컴포넌트가 파이프라인 목록을 보여 주고 AddIngestionButton 이 파이프라인 유형별 추가 버튼을 제공한다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/services/ingestionPipelines, ui:components/ServiceAgents/components, ui:enums

## ui:components/Settings/Services/Ingestion/IngestionListTable
인제스천 파이프라인 표. IngestionListTable 컴포넌트가 ModifiedIngestionPipeline 목록의 상태, 스케줄, 동작 열을 그린다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/Table, schema:entity/services/ingestionPipelines

## ui:components/Settings/Services/Ingestion/IngestionListTable/IngestionStatusCount
인제스천 파이프라인의 실행 상태별 개수를 보여 주는 IngestionStatusCount 컴포넌트.
- 파일 2개
- 이어진 모듈: schema:entity/services/ingestionPipelines, ui:components/DataQuality/TestSuite/TestSuitePipelineTab, ui:components/Settings/Services/Ingestion/IngestionListTable, ui:utils

## ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions
인제스천 파이프라인 행의 동작 버튼. PipelineActions 와 PipelineActionsDropdown 이 실행, 편집, 삭제, 배포, 중지 동작을 제공한다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/services/ingestionPipelines, schema:entity/policies/accessControl, ui:components/Settings/Services/Ingestion

## ui:components/Settings/Services/Ingestion/IngestionPipelineList
인제스천 파이프라인 목록 화면. IngestionPipelineList 컴포넌트가 이름 정렬, 검색, 페이지네이션으로 파이프라인을 조회한다.
- 파일 1개
- 이어진 모듈: ui:enums, ui:utils, ui:constants, schema:entity/services/ingestionPipelines

## ui:components/Settings/Services/Ingestion/IngestionRecentRun
인제스천 파이프라인의 최근 실행 결과를 보여 주는 IngestionRecentRuns 컴포넌트. 실행 상태 배지와 상세 정보를 표시한다.
- 파일 2개
- 이어진 모듈: schema:entity/applications, schema:entity/services/ingestionPipelines, ui:components/DataQuality/TestSuite/TestSuitePipelineTab, ui:components/Modals/IngestionRunDetailsModal

## ui:components/Settings/Services/Ingestion/IngestionStepper
인제스천 추가 흐름의 단계 표시기. IngestionStepper 컴포넌트가 현재 단계를 보여 준다.
- 파일 1개
- 이어진 모듈: ui:components/common/EntityImport, ui:pages/AppInstall

## ui:components/Settings/Services/Ingestion/IngestionWorkflowForm
인제스천 워크플로 설정 폼. IngestionWorkflowForm 이 파이프라인 스키마로 폼을 그리고 ProfileSampleConfigField 가 프로파일 샘플링 설정을 입력받는다.
- 파일 2개
- 이어진 모듈: ui:components/common/FormBuilderV1/widgets, ui:components/common/FormBuilderV1/templates, ui:utils, ui:components/common/Form/JSONSchema/JSONSchemaTemplate

## ui:components/Settings/Services/Ingestion/MetadataAgentsWidget
서비스의 메타데이터 에이전트 목록 위젯. MetadataAgentsWidget 컴포넌트가 에이전트 파이프라인을 요약해 보여 준다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/services/ingestionPipelines, schema:type, ui:components/AppRouter

## ui:components/Settings/Services/ServiceAttributes
서비스 상세의 속성 카드 ServiceAttributesCard. 편집 권한이 없으면 편집 버튼을 숨긴다.
- 파일 1개
- 이어진 모듈: schema:entity/services, ui-core:, ui-core:components/base/buttons, ui-core:components/base/input

## ui:components/Settings/Services/ServiceConfig
서비스 연결 설정과 필터 설정 폼. ConnectionConfigForm 이 연결 정보를 받고 FiltersConfigForm 이 FilterCondition 으로 필터 패턴 정규식을 만든다.
- 파일 12개
- 이어진 모듈: ui:utils, ui:interface, ui:components/common/Form/JSONSchema/JSONSchemaTemplate, ui:enums

## ui:components/Settings/Services/ServiceConnectionDetails
서비스 연결 상세 화면. ServiceConnectionDetails 컴포넌트가 서비스의 연결 설정 값을 읽기 전용으로 보여 준다.
- 파일 1개
- 이어진 모듈: schema:entity/services, ui:utils, ui:components/integration/ConnectionServiceDetailsPage, ui:components/integration/ServiceConnectionView

## ui:components/Settings/Services/ServiceSectionCard
서비스 상세의 섹션 카드 ServiceSectionCard. 제목 옆 오른쪽 위에 액션 영역을 그린다.
- 파일 1개
- 이어진 모듈: ui-core:icons, ui:components/Settings/Services/ServiceAttributes, ui:pages/ServiceDetailsPage

## ui:components/Settings/SettingItemCard
설정 메뉴 항목 카드. SettingItemCard 컴포넌트가 설정 페이지의 항목을 아이콘과 이름으로 보여 준다.
- 파일 1개
- 이어진 모듈: ui:components/Settings/Persona/CustomizeUI, ui:pages/GlobalSettingPage, ui:pages/GlobalSettingPage/GlobalSettingCategory, ui:pages/SearchSettingsPage

## ui:components/Settings/Team/TeamDetails
팀 상세 화면. TeamDetailsV1 이 팀 정보, 사용자, 자산 탭을 구성하고 TeamHierarchy 가 팀 계층 표, RolesAndPoliciesList 가 팀의 역할과 정책을 보여 준다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(RolesAndPoliciesList.tsx, TeamDetailsV1.tsx, TeamDetailsV1.utils.tsx, TeamHierarchy.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, schema:entity/teams, ui:components/Settings/Team/TeamDetails/TeamsHeaderSection

## ui:components/Settings/Team/TeamDetails/TeamsHeaderSection
팀 상세 상단 영역. TeamsInfo 가 팀 정보, TeamsSubscription 이 구독 웹훅, TeamsHeadingLabel 이 제목을 보여 주고 TeamHierarchyNameCell 이 계층 표의 이름 셀을 그린다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(TeamHierarchyNameCell.tsx, TeamsHeadingLabel.component.tsx, TeamsInfo.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Settings/Team/TeamDetails, ui:constants, ui:hooks

## ui:components/Settings/Team/TeamDetails/UserTab
팀 상세의 사용자 탭. UserTab 컴포넌트가 팀 소속 사용자를 조회해 표로 보여 주고 사용자 추가와 제거를 처리한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/teams, ui:constants, ui:enums

## ui:components/Settings/Team/TeamImportResult
팀 CSV 가져오기 결과 화면. TeamImportResult 컴포넌트가 TeamCSVRecord 별 성공과 실패를 표로 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TeamImportResult.component.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui:components/common/Table, ui:components/common/RichTextEditor, ui:pages/TeamsPage/ImportTeamsPage

## ui:components/Settings/Team/TeamsSelectable
팀을 선택하는 TeamsSelectable 컴포넌트와 buildTeamsSelectableTree 가 만드는 팀 트리. TeamsSelectableNew 신형 버전도 있다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/teams, schema:entity, ui:rest

## ui:components/Settings/Team/UserImportResult
사용자 CSV 가져오기 결과 화면. UserImportResult 컴포넌트가 UserCSVRecord 별 성공과 실패를 표로 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserImportResult.component.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui:components/common/Table, ui:components/common/RichTextEditor, ui:pages/TeamsPage/ImportTeamsPage

## ui:components/Settings/Users
사용자 프로필 화면. Users 컴포넌트가 UserPageTabs 탭으로 활동, 자산, 토큰을 보여 주고 ChangePasswordForm 이 비밀번호 변경을 받는다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Users.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:hooks, schema:auth

## ui:components/Settings/Users/AccessTokenCard
사용자 액세스 토큰 카드. AccessTokenCard 컴포넌트가 개인 액세스 토큰을 보여 주고 생성, 재생성, 폐기를 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AccessTokenCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Settings/Bot/BotDetails, schema:entity/teams, schema:auth, schema:entity

## ui:components/Settings/Users/AdminPermissionDebugger
관리자용 권한 디버거. AdminPermissionDebugger 컴포넌트가 PERMISSION_RESOURCES 와 PERMISSION_OPERATIONS 로 사용자의 권한 결과를 확인한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AdminPermissionDebugger.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/policies/accessControl, ui:components/common/TitleBreadcrumb, ui:rest, ui:utils

## ui:components/Settings/Users/CreateUser
사용자 생성 폼. CreateUser 컴포넌트가 이메일, 팀, 역할, 봇 여부 등 CreateUserFormData 를 받아 제출한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CreateUser.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:rest, schema:api/teams, ui:components/common/AsyncSelect

## ui:components/Settings/Users/UserProfileIcon
내비게이션 바의 사용자 프로필 아이콘 메뉴. UserProfileIcon 컴포넌트가 사용자 이름, 팀, 페르소나 전환, 로그아웃을 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfileIcon.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity, ui:components/AppModeSwitcher, ui:components/Auth/AuthProviders

## ui:components/Settings/Users/UserProfilePersona
사용자 프로필의 페르소나 영역. UserProfilePersona 컴포넌트가 사용자에게 지정된 페르소나를 보여 주고 변경하게 한다.
- 파일 1개
- 이어진 모듈: ui:hooks, schema:entity/teams, ui:components/MyData/Persona/PersonaSelectableList, ui:components/Settings/Users

## ui:components/Settings/Users/UsersProfile/UserPermissions
사용자 프로필의 권한 탭. UserPermissions 컴포넌트가 사용자에게 적용되는 역할과 정책 권한을 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserPermissions.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Settings/Users, ui:components/Settings/Users/AdminPermissionDebugger, ui:enums

## ui:components/Settings/Users/UsersProfile/UserProfileImage
사용자 프로필 화면에서 사용자 프로필 이미지를 보여주는 컴포넌트. UserProfileImageProps 로 속성을 받는다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, ui:components/common/ProfilePicture

## ui:components/Settings/Users/UsersProfile/UserProfileInheritedRoles
사용자 프로필 화면에서 팀이나 폴리시를 통해 상속받은 역할을 보여주는 UserProfileInheritedRoles 컴포넌트.
- 파일 2개
- 이어진 모듈: schema:entity/teams, ui:components/Settings/Users/UsersProfile/UserProfileRoles, ui:components/common/Chip, ui:enums

## ui:components/Settings/Users/UsersProfile/UserProfileRoles
사용자 프로필 화면에서 사용자에게 직접 지정된 역할을 보여주고 편집하는 UserProfileRoles 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfileRoles.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/teams, ui:utils, ui:components/Settings/Users, ui:components/Settings/Users/UsersProfile/UserProfileInheritedRoles

## ui:components/Settings/Users/UsersProfile/UserProfileTeams
사용자 프로필 화면에서 사용자가 속한 팀 목록을 보여주고 편집하는 UserProfileTeams 컴포넌트.
- 파일 2개
- 이어진 모듈: schema:entity, schema:entity/teams, ui:components/Settings/Team/TeamsSelectable, ui:components/Settings/Users

## ui:components/Settings/Users/UsersTab
사용자 설정 화면의 탭에서 사용자 목록을 보여주는 UsersTab 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UsersTabs.component.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, schema:entity, schema:entity/teams, ui:components/common/ErrorWithPlaceholder

## ui:components/Sidebar
애플리케이션 왼쪽 사이드바 내비게이션을 그리는 Sidebar 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui-core:components/application/app-navigation, ui-core:components/application/app-navigation/base-components, ui:components/AppSidebar

## ui:components/discovery/home
AI 사이드바의 시작 화면인 Home 앱 모듈. homeModule 이 홈 메뉴 항목과 라우트를 등록한다.
- 파일 1개
- 이어진 모듈: ui:components/platform/ai-shell, ui:constants, ui:utils

## ui:components/discovery/personal-space
개인 공간(Inbox, My Data) 앱 모듈. personalSpaceModule 과 PERSONAL_SPACE_ROUTES 가 라우트를 등록하고 인박스 열린 작업 수 쿼리 키 상수를 둔다.
- 파일 3개
- 이어진 모듈: ui:components/discovery/personal-space/InboxPage, ui:components/discovery/personal-space/InboxIconButton, ui:constants, ui:components/AppRouter

## ui:components/discovery/personal-space/AIUserMenu
사이드바의 사용자 메뉴. AIUserMenu 가 현재 사용자, 페르소나, 메뉴 항목(MenuItemConfig)을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils/i18next, ui:hooks, ui:utils, schema:entity

## ui:components/discovery/personal-space/InboxIconButton
사이드바와 접힌 Rail 에 쓰는 인박스 실행 버튼. InboxIconButton 이 인박스로 이동시키고 열린 작업 수 배지를 표시한다.
- 파일 1개
- 이어진 모듈: ui:hooks, ui:components/discovery/personal-space, ui-core:components/base/tooltip, ui:components/discovery/personal-space/InboxPage

## ui:components/discovery/personal-space/InboxPage
인박스 페이지의 Activity/Tasks 본문. InboxContent, useInboxActivity, useInboxCounts, useInboxInfiniteList 가 활동과 작업을 조회하고 taskResolve.utils 가 작업 처리 액션을 만든다.
- 파일 11개
- 이어진 모듈: ui:components/discovery/personal-space/InboxPage/components, ui:rest, ui:components/discovery/personal-space/InboxPage/tabs, schema:entity/tasks

## ui:components/discovery/personal-space/InboxPage/components
인박스의 활동 카드와 작업 상세 컴포넌트 모음. ActivityDetailDrawer, ActivityFeedItem, TaskDetailPanel, TaskOverview, TaskActionCommentModal, TaskActivityTimeline, 날짜 필터 등이 있다.
- 파일 16개
- 이어진 모듈: ui:utils, ui:components/discovery/personal-space/InboxPage, ui-core:components/base/box, ui-core:components/foundations

## ui:components/discovery/personal-space/InboxPage/tabs
인박스의 두 탭. ActivityTab 이 사용자 활동 목록을, TasksTab 이 작업 목록과 상태별 개수(TASK_STATUS_COUNTS_QUERY_KEY)를 보여준다.
- 파일 2개
- 이어진 모듈: ui:components/discovery/personal-space/InboxPage/components, ui:components/discovery/personal-space/InboxPage, ui-core:components/application/empty-placeholder, ui-core:components/base/box

## ui:components/discovery/personal-space/MyData
개인 공간의 My Data 화면. MyData 가 내 자산과 통계 카드를 묶어 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/discovery/personal-space/MyData/components, ui:enums, ui:rest, ui:utils

## ui:components/discovery/personal-space/MyData/components
My Data 화면의 구성 요소. MyDataAssetsList 가 내 자산 목록을, StatCard 가 항목별 내역이 있는 통계 카드를 그린다.
- 파일 2개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/foundations, ui:components/discovery/personal-space/MyData, ui:utils

## ui:components/discovery/personal-space/PersonalSpaceGate
개인 공간 접근 권한 게이트. PersonalSpaceGate 가 Inbox 와 My Data 를 볼 권한을 확인해 자식 화면을 보여주거나 막는다.
- 파일 1개
- 이어진 모듈: ui:context/PermissionProvider, ui:enums, ui:hooks, ui:utils

## ui:components/discovery/personal-space/PersonalSpaceModal
개인 공간 프로필 화면을 띄우는 상시 마운트 오버레이. PersonalSpaceModal 이 ProfilePage 를 모달로 호스팅한다.
- 파일 1개
- 이어진 모듈: ui:hooks, ui-core:components/application/modals, ui:components/discovery/personal-space/PersonalSpaceGate, ui:components/discovery/personal-space/Profile

## ui:components/discovery/personal-space/Profile
프로필 설정 페이지. ProfilePage, ProfileSideNav, profileNavConfig 가 계정과 자격 증명 등 그룹별 내비게이션을 만들고 ProfileDetailsPanel, canUserChangePassword 가 상세를 그린다.
- 파일 6개
- 이어진 모듈: ui:components/discovery/personal-space/Profile/components, ui:hooks, ui-core:components/base/box, ui:utils

## ui:components/discovery/personal-space/Profile/components
프로필 편집 행 컴포넌트. 역할, 팀, 도메인, 페르소나, 비밀번호 변경, 액세스 토큰 행과 InlineEditCard, PasswordStrengthMeter, RemovableChip 을 둔다.
- 파일 16개
- 이어진 모듈: ui:utils, schema:entity/teams, ui-core:components/base/box, ui:components/discovery/personal-space/Profile

## ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel
프로필의 커스텀 속성 패널. 목록, 추가, 수정, 상세 페이지와 buildCustomPropertyConfig 및 엔티티 그룹 상수(ENTITY_GROUP_MAP)로 엔티티 유형별 커스텀 속성을 관리한다.
- 파일 8개
- 이어진 모듈: ui:utils, ui-core:components/application/form-field, ui:constants, schema:type

## ui:components/discovery/personal-space/Profile/tabs
프로필의 Permissions 탭. PermissionsTab 이 사용자의 직접 역할, 팀 권한, 상속 권한 섹션을 쌓아 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/permissions, schema:entity/teams, ui-core:components/base/badges, ui-core:components/base/box

## ui:components/discovery/personal-space/Profile/tabs/access-control
프로필의 접근 제어 관리 화면. 역할, 정책, 규칙 폼과 상세, 감사 로그, 디버거, 사용자 권한 패널(AccessControlPanel)로 정책과 역할을 만들고 조회한다.
- 파일 16개
- 이어진 모듈: ui:utils, ui:rest, ui-core:components/base/buttons, ui-core:icons

## ui:components/discovery/personal-space/Profile/tabs/notification
프로필의 알림 설정 화면. NotificationAlertsPanel, NotificationAlertForm, NotificationFiltersEditor, 대상 연결(NotificationDestinationBridge), 최근 이벤트로 알림 알럿을 관리한다.
- 파일 14개
- 이어진 모듈: ui:utils, ui-core:components/base/buttons, ui-core:components/base/box, ui-core:components/foundations

## ui:components/discovery/personal-space/Profile/tabs/permissions
Permissions 탭의 섹션 컴포넌트. MembershipSection, DirectRolesSection, TeamPermissionsSection, InheritedPermissionsSection, RoleCard, PolicyAccordion 이 역할과 정책을 보여준다.
- 파일 9개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/foundations, ui:rest, ui:utils

## ui:components/platform/ai-shell
AI 앱 모드의 바깥 틀. AppShell 이 사이드바, 배너, 라우트 콘텐츠, 오버레이를 배치하고 sharedAppModules 와 useIntent 가 모듈 목록과 인텐트를 다룬다.
- 파일 5개
- 이어진 모듈: ui:components/platform/ai-shell/Sidebar, ui:components/platform/ai-shell/AppModeRoutes, ui:utils, ui:components/ContextCenter/ContextCenterLayout

## ui:components/platform/ai-shell/AINotFoundPage
AI 앱 모드에서 없는 페이지에 접속했을 때 보여 주는 AINotFoundPage 화면. 점선 리니지 간선이 있는 일러스트를 그린다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations, ui:components/platform/ai-shell/AppModeRoutes

## ui:components/platform/ai-shell/AppModeRoutes
앱 모드의 최상위 라우트 컴포넌트 AppModeRoutes. resolveAppModuleRoutes 가 각 모듈의 라우트를 하나의 라우트 표로 합친다.
- 파일 2개
- 이어진 모듈: ui:components/platform/ai-shell, ui:components/AppRouter, ui:components/platform/ai-shell/KeepAliveRoutes, ui:utils

## ui:components/platform/ai-shell/KeepAliveRoutes
앱 모드에서 방문한 페이지를 유지해 두는 KeepAliveRoutes. isCacheableRoutePath 와 getActiveCacheableRoute 로 캐시 가능한 활성 라우트를 고른다.
- 파일 1개
- 이어진 모듈: ui:components/platform/ai-shell/AppModeRoutes, ui:components/platform/ai-shell/context, ui:context/RouteVisibilityProvider

## ui:components/platform/ai-shell/LiveRefreshBoundary
유지된 앱 모드 페이지를 다시 활성화할 때 데이터를 새로 고치는 LiveRefreshBoundary 래퍼. 자체 조회 훅이 없는 임베드 화면에 쓴다.
- 파일 1개
- 이어진 모듈: ui:components/ContextCenter/ContextCenterLayout, ui:components/governance/marketplace, ui:components/observability/ObservabilityModule, ui:components/platform/ai-shell/PermissionedLiveRoute

## ui:components/platform/ai-shell/PermissionedLiveRoute
PermissionedLiveRoute 는 리소스 보기 권한을 확인한 뒤에만 앱 모드 페이지를 보여 주고, 라이브 갱신 라우트로 감싼다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/governance/marketplace, ui:components/platform/ai-shell/LiveRefreshBoundary, ui:context/PermissionProvider

## ui:components/platform/ai-shell/Sidebar
앱 모드 왼쪽 사이드바. Rail, MainPanel, SubPanel, NavItem, MoreNavPopover, UserProfileCard 와 navConfig, sidebarCustomization 으로 메뉴와 More 그룹을 구성한다.
- 파일 17개
- 이어진 모듈: ui:components/platform/ai-shell, ui:rest, ui-core:components/base/tooltip, ui:constants

## ui:components/platform/ai-shell/context
앱 모드 라우트가 활성화될 때 재검증을 알리는 RouteActivationContext 저장소와, 탭 포커스 시에도 반응하는 useRouteActivation 훅.
- 파일 2개
- 이어진 모듈: ui:components/integration/ConnectionsPage, ui:components/observability/ObservabilityLayout, ui:components/platform/ai-shell/KeepAliveRoutes, ui:components/platform/ai-shell/LiveRefreshBoundary

## ui:components/platform/ai-shell/state
사용자가 마지막으로 들어간 앱 모듈을 메모리에 보관하는 useActiveModuleStore. matchModuleByPathname 과 useSyncActiveModule 로 경로와 맞춘다.
- 파일 1개
- 이어진 모듈: ui:components/platform/ai-shell, ui:components/platform/ai-shell/Sidebar, ui:components/platform/ai-shell/AppModeRoutes, ui:constants

## ui:pages/AccessNotAllowedPage
접근 권한이 없을 때 보여주는 AccessNotAllowedPage 화면.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/common/DocumentTitle, ui:components/common/ErrorWithPlaceholder, ui:enums

## ui:pages/AppearanceConfigSettingsPage
로고, 브랜드 색 등 외관(Appearance) 설정을 편집하는 AppearanceConfigSettingsPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppearanceConfigSettingsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:configuration, ui:components/common/TitleBreadcrumb, ui:constants

## ui:pages/AuditLogsPage
감사 로그(Audit Log) 목록을 조회하고 필터링하는 AuditLogsPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AuditLogsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui-core:components/base/buttons, ui:components/AuditLog

## ui:pages/Configuration/DataAssetRules
데이터 자산 규칙(Data Asset Rules) 설정 페이지 DataAssetRulesPage.
- 파일 1개
- 이어진 모듈: schema:settings, ui:components/AppRouter, ui:components/DataAssetRules, ui:components/PageHeader

## ui:pages/Configuration/EditLoginConfiguration
로그인 설정을 수정하는 EditLoginConfigurationPage.
- 파일 1개
- 이어진 모듈: ui:constants, ui:utils, schema:configuration, schema:settings

## ui:pages/Configuration/EditUrlConfiguration
URL 설정(사이트 주소 등)을 수정하는 EditUrlConfigurationPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EditUrlConfigurationPage.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, schema:configuration, schema:settings

## ui:pages/Configuration/LoginConfigurationDetails
로그인 설정의 현재 값을 보여주는 LoginConfigurationPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LoginConfigurationPage.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:components/common/TitleBreadcrumb, ui:utils, schema:configuration

## ui:pages/Configuration/UrlConfiguration
URL 설정의 현재 값을 보여주는 UrlConfigurationPage.
- 파일 1개
- 이어진 모듈: ui:constants, ui:components/common/TitleBreadcrumb, ui:utils, schema:configuration

## ui:pages/CustomPropertiesPageV1
엔티티 유형별 사용자 정의 속성(Custom Properties)을 관리하는 CustomPropertiesPageV1.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomPropertiesPageV1.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/AppRouter, ui:components/common/TitleBreadcrumb, ui:constants

## ui:pages/CustomizablePage
페르소나별 페이지(랜딩, 상세) 레이아웃을 편집하는 CustomizablePage. 위젯 설정 타입과 useCustomizeStore 스토어를 포함한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(CustomizablePage.interface.ts, CustomizablePage.tsx, CustomizeStore.ts); 없어진 이름: WidgetConfig, WidgetCommonProps
- 이어진 모듈: ui:utils, schema:system/ui, ui:utils/CustomizePage, ui:components/Customization/GenericTab

## ui:pages/CustomizeAppModeSidebarPage
페르소나별로 AI 앱 모드 사이드바를 편집하는 CustomizeAppModeSidebarPage. 메뉴 순서, 표시 여부, More 그룹 이동을 트리로 다룬다.
- 파일 2개
- 이어진 모듈: ui:components/platform/ai-shell/Sidebar, schema:system/ui, ui:enums, ui:rest

## ui:pages/EditEmailConfigPage
이메일 서버 설정 수정 페이지. EditEmailConfigPage.component.tsx 가 SMTP 이메일 설정을 폼으로 편집하고 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EditEmailConfigPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, schema:email, schema:settings

## ui:pages/EmailConfigSettingsPage
이메일 설정 조회 페이지. EmailConfigSettingsPage.component.tsx 가 현재 이메일 설정을 보여주고 수정 화면으로 이동시킨다.
- 파일 1개
- 이어진 모듈: ui:constants, ui:utils, ui:components/common/TitleBreadcrumb, schema:email

## ui:pages/ForbiddenPage
권한이 없을 때 보여주는 접근 금지 페이지. ForbiddenPage.tsx 가 안내 문구를 출력한다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/common/ErrorWithPlaceholder, ui:enums, ui:hoc

## ui:pages/GlobalSettingPage
전역 설정 페이지. GlobalSettingPage.tsx 가 설정 카테고리 목록을 보여주고 각 카테고리로 이동시킨다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlobalSettingPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:hooks, ui:components/AppRouter

## ui:pages/GlobalSettingPage/GlobalSettingCategory
전역 설정의 카테고리별 하위 페이지. GlobalSettingCategoryPage.tsx 가 선택한 카테고리의 설정 항목 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlobalSettingCategoryPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:components/common/TitleBreadcrumb, ui:hooks

## ui:pages/LearningResourcesPage
학습 리소스 관리 페이지. LearningResourcesPage 가 목록을 보이고, LearningResourceForm 이 리소스를 만들고 수정하는 폼을 제공한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LearningResourceForm.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:pages/LearningResourcesPage/hooks, ui:rest, ui-core:components/base/buttons

## ui:pages/LearningResourcesPage/hooks
학습 리소스 페이지용 훅. useLearningResources 가 목록을 가져오고, useLearningResourceFilters 가 필터를, useLearningResourceActions 가 작업을 처리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(useLearningResourceFilters.tsx, useLearningResources.ts); 이름은 그대로
- 이어진 모듈: ui:pages/LearningResourcesPage, ui-core:components/base/buttons, ui:constants, ui:rest

## ui:pages/MyDataPage
내 데이터(홈) 페이지. MyDataPage.component.tsx 가 페르소나 레이아웃의 위젯을 보여주고, MyDataPageSkeleton 이 로딩 중 위젯 격자를 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MyDataPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:utils, ui:components/AppRouter, ui:rest

## ui:pages/OmHealth
OpenMetadata 상태 점검 페이지. OmHealthPage.tsx 가 서버 구성 요소의 상태를 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/common/TitleBreadcrumb, ui:constants, ui:utils, schema:system

## ui:pages/PageNotFound
존재하지 않는 경로의 404 페이지. PageNotFound.tsx 가 안내 문구와 이동 링크를 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PageNotFound.tsx); 이름은 그대로
- 이어진 모듈: ui:components/AppRouter, ui-core:components/base/buttons, ui:components/common/DocumentTitle, ui:constants

## ui:pages/Persona/PersonaDetailsPage
페르소나 상세 페이지. PersonaDetailsPage 가 페르소나 정보, 소속 사용자, 화면 커스터마이징 설정을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PersonaDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:utils, ui:hooks, ui:rest

## ui:pages/Persona/PersonaListPage
페르소나 목록 페이지. PersonaPage 가 페르소나를 목록으로 보여주고 추가 기능을 제공한다.
- 파일 1개
- 이어진 모듈: ui:enums, ui:components/common/NextPrevious, ui:components/common/TitleBreadcrumb, ui:constants

## ui:pages/Settings/DefaultAppModePage
설정 메뉴의 기본 앱 모드를 정하는 DefaultAppModePage.
- 파일 1개
- 이어진 모듈: schema:api/configuration, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/radio-buttons

## ui:pages/SettingsAppModePage
설정 화면의 앱 모드 페이지 SettingsAppModePage. 애플리케이션 모드 관련 설정을 보여 주고 변경한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SettingsAppModePage.tsx); 이름은 그대로
- 이어진 모듈: ui:pages/CustomizablePage, schema:entity/teams, schema:type, ui:components/MyData/CustomizableComponents/CustomizablePageHeader

## ui:pages/SettingsNavigationPage
설정 화면의 내비게이션 페이지 SettingsNavigationPage. 좌측 메뉴 같은 내비게이션 항목 표시 설정을 편집한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SettingsNavigationPage.tsx); 이름은 그대로
- 이어진 모듈: ui:pages/CustomizablePage, ui:utils, schema:entity/teams, schema:system/ui

## ui:pages/SwaggerPage
API 문서를 보여 주는 SwaggerPage 와 RapiDoc 을 감싼 RapiDocReact 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:components/AppRouter, ui:components/common/DocumentTitle, ui:components/common/Loader, ui:constants
