# 영역: platform-settings-shell

상단 앱 바와 검색 제안, 상세 페이지 커스터마이징, 설정 화면 같은 플랫폼 공통 UI 셸 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/AppBar
상단 앱 바의 검색창에 뜨는 검색어 제안 목록. Suggestions 와 SearchOptions 가 엔티티별 검색 결과 항목을 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(SearchOptions.tsx, Suggestions.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/buttons, ui-core:components/foundations, ui:components/GlobalSearchBar

## ui:components/AppContainer
로그인 뒤 앱의 전체 틀을 그리는 AppContainer 컴포넌트. 사이드바, 상단 바, 라우터를 한데 묶는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppContainer.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:utils, ui-core:components/base/box, ui:components/AppRouter

## ui:components/AppModeSwitcher
인터페이스 모드 전환기 AppModeSwitcher. 모드 옵션과 트리거 스타일을 정의하고 ClassicDeprecationNotice 가 Classic 모드 지원 중단 안내 카드를 보여 준다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui-core:icons, ui-core:components/base/badges, ui-core:components/foundations, ui:constants

## ui:components/AppSidebar
화면 왼쪽의 앱 사이드바 메뉴를 그리는 AppSidebar 컴포넌트. 메뉴 항목과 현재 경로 강조를 다룬다.
- 파일 1개
- 이어진 모듈: ui:components/AppContainer, ui:components/MyData/LeftSidebar, ui:components/Sidebar, ui:utils

## ui:components/AuditLog
감사 로그(AuditLog) 화면. AuditLogList 가 변경 이력을 필드별 이전, 이후 값으로 그리고 AuditLogFilters 가 이벤트 유형과 사용자 필터를 제공하며 AuditLogList.utils 가 변경 값을 파싱한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AuditLogFilters.component.tsx, AuditLogList.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:types, ui:components/common/EmptyPlaceholder, ui:enums

## ui:components/Customization/CustomizeTabWidget
페이지 커스터마이징 화면에서 탭의 위젯을 끌어 놓아 배치하는 CustomizeTabWidget. tabLayouts 와 leftPanelWidget 이 바뀔 때만 위젯 배열을 다시 만든다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomizeTabWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils/CustomizePage, ui-core:icons, ui:components/common/CustomPropertyTable/CustomPropertiesWidget, ui:enums

## ui:components/Customization/GenericProvider
상세 페이지의 데이터를 하위 위젯에 전달하는 GenericProvider 와 GenericContext. useGenericContext 훅으로 엔티티 데이터와 권한 등을 꺼내 쓴다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(GenericProvider.interface.ts, GenericProvider.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/DataAssets/CommonWidgets/widgets, ui:components/Database/ColumnDetailPanel, schema:entity

## ui:components/Customization/GenericTab
엔티티 상세 페이지의 공통 탭인 GenericTab. 위젯 배치를 렌더링하며 LeftPanelContainer 와 DynamicHeightWidget 으로 왼쪽 패널과 위젯 높이를 다룬다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DynamicHeightWidget.tsx, GenericTab.tsx, LeftPanelContainer.tsx); 없어진 이름: GenericTabVariant
- 이어진 모듈: ui:utils, ui:pages/CustomizablePage, ui:utils/CustomizePage, schema:system/ui

## ui:components/Customization/GenericWidget
커스터마이징된 레이아웃 안에서 위젯 하나를 그리는 GenericWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GenericWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/CustomPropertyTable/CustomPropertiesWidget, ui-core:icons, ui:enums, ui:pages/CustomizablePage

## ui:components/Learning
Learning 리소스의 카테고리(ResourceCategory), 유형, 난이도와 LEARNING_CATEGORIES, 배지 색상(CATEGORY_BADGE_COLORS)을 정의하는 인터페이스 모듈.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Learning.interface.ts); 이름은 그대로
- 이어진 모듈: ui-core:components/base/badges, ui:components/Learning/LearningResourceCard, ui:components/Learning/ResourcePlayer, ui:components/discovery/personal-space/Profile/tabs/platform-settings

## ui:components/Learning/LearningDrawer
학습 리소스 목록을 보여 주는 LearningDrawer 패널 컴포넌트와 LearningDrawerProps 타입을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LearningDrawer.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/EmptyPlaceholder, ui-core:components/application/modals, ui-core:components/application/slideout-menus, ui-core:components/base/box

## ui:components/Learning/LearningIcon
학습 리소스를 여는 진입 아이콘 LearningIcon 컴포넌트와 LearningIconProps 타입을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(LearningIcon.component.tsx, LearningIcon.interface.ts); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:icons, ui-core:components/application/popover, ui-core:components/base/box

## ui:components/Learning/LearningResourceCard
학습 리소스 하나를 카드로 표시하는 LearningResourceCard 컴포넌트와 LearningResourceCardProps 타입을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LearningResourceCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/badges, ui-core:components/application/popover, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/Learning/ResourcePlayer
학습 리소스를 재생하는 ResourcePlayerModal 과 ArticleViewer, PdfViewer, VideoPlayer, StorylaneTour 뷰어 컴포넌트.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ResourcePlayerModal.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/box, ui-core:components/foundations, ui-core:icons

## ui:components/Learning/ResourceTypeIcon
학습 리소스 유형(영상, 문서, 투어 등)별 아이콘을 그리는 ResourceTypeIcon 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:icons, ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui-core:icons-static, ui:components/Learning/LearningResourceCard

## ui:components/MyData/CustomizableComponents/AddDetailsPageWidgetModal
상세 페이지 위젯 추가 모달(AddDetailsPageWidgetModal). 위젯 크기를 고르고 미리 보는 패널과 커스텀 속성 위젯 탭을 둔다.
- 파일 12개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui:constants, ui-core:components/foundations, ui:components/common/CustomPropertyTable/CustomPropertiesWidget, ui-core:components/base/box

## ui:components/MyData/CustomizableComponents/AddWidgetModal
홈 화면 사용자 지정에서 위젯을 추가하는 AddWidgetModal 과 탭 내용 AddWidgetTabContent, WidgetSizeInfo 타입.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AddWidgetModal.tsx, AddWidgetTabContent.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, schema:entity/docStore, ui-core:components/base/box

## ui:components/MyData/CustomizableComponents/AllWidgetsContent
사용자 지정 화면에서 추가 가능한 모든 위젯 목록을 보여 주는 AllWidgetsContent 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AllWidgetsContent.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/docStore, ui-core:components/base/grid, ui:components/MyData/CustomizableComponents/CustomiseHomeModal, ui:components/MyData/CustomizableComponents/WidgetCard

## ui:components/MyData/CustomizableComponents/CustomiseGlossaryTermDetailPage
용어집 용어 상세 페이지의 레이아웃을 사용자 지정하는 CustomiseGlossaryTermDetailPage 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomiseGlossaryTermDetailPage.tsx); 이름은 그대로
- 이어진 모듈: ui:pages/CustomizablePage, schema:system/ui, ui-core:components/base/grid, ui:components/AppRouter

## ui:components/MyData/CustomizableComponents/CustomiseHomeModal
홈 화면 사용자 지정 옵션을 고르는 CustomiseHomeModal 모달 컴포넌트와 CustomiseHomeModalProps 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomiseHomeModal.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/docStore, ui:constants, ui:enums

## ui:components/MyData/CustomizableComponents/CustomiseLandingPageHeader
맞춤형 랜딩 페이지 헤더의 검색창이 쓰는 검색 인덱스별 경로 상수(SEARCH_INDEX_PATH_MAP).
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomiseSearchBar.constants.ts); 이름은 그대로
- 이어진 모듈: ui:enums, ui:constants, ui:utils

## ui:components/MyData/CustomizableComponents/CustomizablePageHeader
맞춤 설정 페이지 헤더(CustomizablePageHeader)와 상단 크럼 상태를 나누는 CustomizePageChrome 컨텍스트 및 useCustomizePageChrome 훅.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomizablePageHeader.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui-core:components/application/breadcrumbs, ui-core:components/base/buttons

## ui:components/MyData/CustomizableComponents/CustomizeMyData
홈 화면 위젯을 드래그해 배치하는 CustomizeMyData 컴포넌트. 레이아웃 변경 핸들러가 불필요한 재렌더링을 막는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomizeMyData.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:system/ui, ui:pages/CustomizablePage, schema:entity/docStore

## ui:components/MyData/CustomizableComponents/EmptyWidgetPlaceholder
위젯이 없는 자리에 보여 주는 EmptyWidgetPlaceholder 와 EmptyWidgetPlaceholderV1 컴포넌트.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(EmptyWidgetPlaceholder.interface.ts, EmptyWidgetPlaceholder.tsx, EmptyWidgetPlaceholderV1.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/buttons, ui-core:components/base/box, ui-core:components/base/card

## ui:components/MyData/CustomizableComponents/WidgetCard
사용자 지정 화면에서 위젯 하나를 감싸는 WidgetCard 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WidgetCard.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/docStore, schema:system/ui, ui-core:components/base/box, ui-core:components/base/card

## ui:components/MyData/GithubStarCard
홈 화면에서 GitHub 스타를 안내하는 GithubStarCard 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GithubStarCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:icons, ui:constants, ui:utils

## ui:components/MyData/HeaderTheme
홈 화면 헤더의 테마(배경) 표시를 담당하는 HeaderTheme 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(HeaderTheme.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/page-header, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/MyData/HomeLandingPage
홈 랜딩 페이지 화면 모음. HomeLandingPage, 공지 배너·카드·레일(AnnouncementsRail), 닫은 공지 저장(useDismissedAnnouncements), 토픽 보기(useTopicsView), 헤더 색상을 다룬다.
- 파일 17개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AllAnnouncementsDialog.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui-core:icons, ui-core:components/foundations

## ui:components/MyData/LandingPageWidgetRenderer
위젯 키에 따라 홈 화면 위젯을 골라 렌더링하는 LandingPageWidgetRenderer 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/MyData/HomeLandingPage, ui:pages/CustomizablePage, ui:utils

## ui:components/MyData/LeftSidebar
My Data 화면 왼쪽 사이드바. LeftSidebar 와 LeftSidebarItem 이 메뉴 항목을 그린다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LeftSidebar.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, ui-core:components/application/app-navigation/base-components, ui-core:components/base/badges

## ui:components/MyData/Persona/AddEditPersona
페르소나를 추가하고 수정하는 폼 AddEditPersonaForm 과 AddPersonaFormProps 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AddEditPersona.component.tsx, AddEditPersona.interface.ts); 이름은 그대로
- 이어진 모듈: ui:components/common/UserTag, ui:rest, ui:utils, schema:entity

## ui:components/MyData/Persona/PersonaDetailsCard
페르소나 정보를 카드로 보여 주는 PersonaDetailsCard 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PersonaDetailsCard.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/teams, ui-core:components/base/badges, ui-core:components/base/box

## ui:components/MyData/Persona/PersonaSelectableList
페르소나를 고르는 선택 목록 컴포넌트. PersonaSelectableList 와 항목 렌더러 PersonaListItemRenderer, props 타입 PersonaSelectableListProps 를 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(PersonaSelectableList.component.tsx, PersonaSelectableList.interface.ts); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity, ui-core:components/foundations, ui:utils

## ui:components/MyData/RightSidebar
My Data 오른쪽 사이드바에서 공지사항을 보여주는 AnnouncementsWidget.
- 파일 1개
- 이어진 모듈: ui:rest

## ui:components/MyData/WelcomeScreen
첫 로그인 환영 화면(WelcomeScreen). WelcomeScreenGate 가 AI 모드 홈 경로에서 사용자가 닫기 전까지 대신 보여 준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(WelcomeScreen.component.tsx, WelcomeScreen.constants.ts); 새 이름: getWelcomeGlow, getWelcomeThemeStyle; 없어진 이름: WELCOME_GLOW_LIGHT, WELCOME_GLOW_DARK
- 이어진 모듈: ui:hooks, ui-core:components/base/buttons, ui-core:icons, ui:utils/BrandData

## ui:components/MyData/Widgets/Common/TopicWidget
홈의 '따라잡을 토픽' 카드 위젯 공용 부품. TopicCard 와 헤더·푸터, 필터 칩, 소유자 표시, 플랫폼 상태 행, 스파크라인, KPI 진행 행, 활동 문장(ActivitySentence)을 제공한다.
- 파일 22개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(BucketServiceRow.tsx, ConnectorBreakdown.tsx, FailingServiceRow.tsx, TopicCardControls.tsx, TopicFilterChips.tsx, activityVerb.tsx 외 1개); 없어진 이름: TOGGLE_ICON_CLASS
- 이어진 모듈: ui-core:components/foundations, ui:components/MyData/Widgets/PlatformHealthWidget, ui:utils, ui:components/MyData/Widgets/MyTasksWidget

## ui:components/MyData/Widgets/Common/WidgetEmptyState
내 데이터 위젯에서 보여줄 데이터가 없을 때 표시하는 빈 상태 컴포넌트 WidgetEmptyState.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WidgetEmptyState.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/buttons, ui-core:icons, ui:components/common/EmptyPlaceholder

## ui:components/MyData/Widgets/Common/WidgetFooter
내 데이터 위젯 하단에 붙는 공통 푸터 WidgetFooter 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WidgetFooter.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/divider, ui-core:icons

## ui:components/MyData/Widgets/Common/WidgetHeader
내 데이터 위젯 상단의 공통 헤더 WidgetHeader 와 더보기 메뉴 항목 상수 WIDGET_MORE_MENU_ITEMS.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WidgetHeader.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/MyData/Widgets/Common/WidgetMoreOptions
위젯 헤더의 더보기(…) 메뉴 WidgetMoreOptions. MoreOption 목록을 받아 드롭다운으로 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WidgetMoreOptions.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/dropdown, ui-core:icons, ui:components/MyData/Widgets/Common/WidgetHeader

## ui:components/MyData/Widgets/Common/WidgetSortFilter
위젯의 정렬 기준을 고르는 WidgetSortFilter 드롭다운. SortOption 목록을 받는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WidgetSortFilter.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/buttons, ui-core:components/base/dropdown, ui:components/MyData/Widgets/Common/WidgetHeader

## ui:components/MyData/Widgets/Common/WidgetWrapper
내 데이터 위젯을 감싸 레이아웃과 편집 동작을 맡는 WidgetWrapper 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WidgetWrapper.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/card, ui:components/MyData/CustomizableComponents/EmptyWidgetPlaceholder, ui:components/common/Skeleton/MyData/EntityListSkeleton, ui:utils

## ui:components/MyData/Widgets/ContextCenterWidget
홈 컨텍스트 센터 위젯(ContextCenterWidget). 최근 갱신된 컨텍스트 페이지를 최신순으로 조회해 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextCenterWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/MyData/Widgets/Common/TopicWidget, ui-core:icons, ui:interface

## ui:components/MyData/Widgets/CuratedAssetsSummaryWidget
큐레이트된 자산 요약 위젯. 규칙에 맞는 자산 행(CuratedAssetRows)과 규칙 요약, 같은 규칙으로 탐색을 여는 링크를 보여 준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(CuratedAssetRows.tsx, CuratedAssetsSummaryWidget.tsx, CuratedRuleSummary.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/foundations, ui-core:icons, ui:components/MyData/Widgets/Common/TopicWidget

## ui:components/MyData/Widgets/CuratedAssetsWidget
My Data 의 큐레이션된 자산 위젯(CuratedAssetsWidget)이 쓰는 정렬 기준과 더보기 메뉴 상수.
- 파일 1개
- 이어진 모듈: ui:constants

## ui:components/MyData/Widgets/CuratedAssetsWidget/AdvancedAssetsFilterField
Curated Assets 설정 모달에서 자산 조회 조건을 고르는 고급 필터 필드 AdvancedAssetsFilterField.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AdvancedAssetsFilterField.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/MyData/Widgets/CuratedAssetsWidget/CuratedAssetsModal, ui-core:components/base/box, ui-core:components/base/skeleton

## ui:components/MyData/Widgets/CuratedAssetsWidget/CuratedAssetsModal
Curated Assets 위젯 설정 모달 CuratedAssetsModal. 설정 타입 CuratedAssetsConfig 와 props 를 interface 파일에 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CuratedAssetsModal.tsx); 이름은 그대로
- 이어진 모듈: ui:components/MyData/Widgets/CuratedAssetsWidget/AdvancedAssetsFilterField, ui:components/MyData/Widgets/CuratedAssetsWidget/SelectAssetTypeField, ui:utils, ui-core:components/application/modals

## ui:components/MyData/Widgets/CuratedAssetsWidget/SelectAssetTypeField
Curated Assets 설정에서 자산 유형을 선택하는 필드 SelectAssetTypeField.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SelectAssetTypeField.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/tree-select, ui:components/MyData/Widgets/CuratedAssetsWidget/CuratedAssetsModal, ui-core:components/base/badges

## ui:components/MyData/Widgets/DataEstateWidget
데이터 자산 현황 위젯(DataEstateWidget). 전체 자산 규모와 구성, 설명 작성 정도를 요약한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataEstateWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:components/MyData/Widgets/Common/TopicWidget, ui-core:icons, ui:hooks, ui-core:components/foundations

## ui:components/MyData/Widgets/DataProductsOverviewWidget
데이터 제품 개요 위젯(DataProductsOverviewWidget). 가져온 페이지 안에서 정렬하고 소유자와 상태를 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataProductsOverviewWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:components/MyData/Widgets/Common/TopicWidget, ui:utils, ui-core:icons, ui:hooks

## ui:components/MyData/Widgets/DataQualityWidget
데이터 품질 위젯(DataQualityWidget). 테스트를 테이블별로 묶고(groupTestsByTable) 실패한 테스트와 인시던트 상태를 행으로 보여 준다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataQualityTestRows.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:tests, ui:components/MyData/Widgets/Common/TopicWidget

## ui:components/MyData/Widgets/DomainsOverviewWidget
도메인 개요 위젯(DomainsOverviewWidget). 도메인과 소유자, 보유 자산 규모를 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DomainsOverviewWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:components/MyData/Widgets/Common/TopicWidget, ui:utils, ui-core:components/base/badges, ui-core:components/foundations

## ui:components/MyData/Widgets/KpiProgressWidget
KPI 진행 위젯(KpiProgressWidget). 거버넌스 목표와 진행 속도, 기한 내 달성 여부를 보여 준다.
- 파일 1개
- 이어진 모듈: ui:components/MyData/Widgets/Common/TopicWidget, ui-core:icons, ui:utils, ui:constants

## ui:components/MyData/Widgets/MyTasksWidget
내 태스크 위젯(MyTasksWidget). 열린 태스크와 인시던트 요약, 행 선택과 useBulkResolveTasks 일괄 승인·거절, 태스크 목록 경로를 맡는다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(MyTaskRow.tsx, MyTasksSelectionBar.tsx, MyTasksWidget.constants.ts, MyTasksWidget.tsx, useBulkResolveTasks.ts, useMyTasksPath.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/MyData/Widgets/Common/TopicWidget, ui-core:icons, schema:entity/tasks

## ui:components/MyData/Widgets/PipelineStatusWidget
파이프라인 상태 위젯(PipelineStatusWidget). 파이프라인별 최근 실행 결과를 실패 우선으로 정렬해 실행 이력과 함께 보여 준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(PipelineStatusRow.tsx, PipelineStatusWidget.constants.ts, PipelineStatusWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:components/MyData/Widgets/Common/TopicWidget, ui-core:icons, ui:utils, schema:type

## ui:components/MyData/Widgets/PlatformHealthWidget
플랫폼 상태 위젯(PlatformHealthWidget). useIngestionPipelineStats 로 인제스천 파이프라인을 서비스별로 집계해 실패 서비스와 사유를 보여 준다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PlatformHealthWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:components/MyData/Widgets/Common/TopicWidget, ui:utils, ui:components/integration/ConnectionsPage, ui:enums

## ui:components/MyData/Widgets/TeamActivityWidget
홈의 팀 활동 위젯. TeamActivityWidget 이 최근 팀 활동 건수를 보여 주고 useTeamActivityPath 가 전체 피드 경로를 정한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useTeamActivityPath.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/MyData/Widgets/Common/TopicWidget, ui-core:icons, schema:entity/activity

## ui:components/MyData/Widgets/TotalDataAssetsWidget
전체 데이터 자산 위젯(TotalDataAssetsWidget). 자산 유형별 개수와 증감(deltaColor)을 점유 막대와 행으로 보여 준다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AssetTypeRows.tsx, TotalDataAssetsWidget.constants.ts, TotalDataAssetsWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:components/MyData/Widgets/Common/TopicWidget, ui:utils, ui-core:components/base/badges, ui-core:components/foundations

## ui:components/MyData/Widgets/YoursAndFollowedWidget
홈의 '내 것과 팔로우' 위젯. YoursAndFollowedWidget 이 소유 자산과 팔로우 자산 목록을 보여 주고 getDefaultTrackedFilter 가 첫 필터를 고른다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(YoursAndFollowedWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:components/MyData/Widgets/Common/TopicWidget, ui:hooks, ui:utils, ui-core:icons

## ui:components/NavBar
상단 내비게이션 바 NavBar 컴포넌트와 팝업 알림 설정을 담는 PopupAlertClassBase.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(NavBar.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:constants, ui:hooks

## ui:components/ProductTour
제품 투어. ProductTour 가 앱 셸에서 투어 열림 여부를 보고, ProductTourModal 이 Storylane 데모를 모달로 보여 준다.
- 파일 2개
- 이어진 모듈: ui-core:icons, ui:components/AppRouter, ui:hooks, ui-core:components/application/modals

## ui:components/Settings/Alerts/AlertsDetails
알림(Alert) 상세 화면. AlertDetailsComponent 가 알림 설정과 정보를 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AlertDetails.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/PageHeader, ui:components/common/TitleBreadcrumb, ui:utils/Alerts

## ui:components/Settings/Applications/AppDetails
애플리케이션 상세 화면. AppDetails 가 설정, 스케줄, 최근 실행, 라이브 인덱싱 탭을 그리고 ApplicationsClassBase 가 앱 로고와 스키마를 로드한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AppDetails.component.tsx, ApplicationsClassBase.assets.ts, ApplicationsClassBase.ts); 없어진 이름: appLogoLoaders
- 이어진 모듈: ui-core:icons, ui:utils, ui:components/discovery/personal-space/Profile/tabs/applications, schema:entity/applications

## ui:components/Settings/Applications/AppInstallVerifyCard
애플리케이션 설치 확인 카드. AppInstallVerifyCard 컴포넌트가 설치 전 앱 정보를 확인하는 단계를 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppInstallVerifyCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, schema:entity/applications/marketplace, ui-core:components/application/accordion

## ui:components/Settings/Applications/AppLiveIndexing
애플리케이션의 실시간 인덱싱(Live Indexing) 상태를 보여 주는 AppLiveIndexing 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppLiveIndexing.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/StatusBadge, ui:components/common/Table, ui:utils, schema:entity/applications

## ui:components/Settings/Applications/AppLogo
애플리케이션 로고를 그리는 AppLogo 컴포넌트. 앱 카드와 상세 화면에서 쓰인다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppLogo.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Settings/Applications/AppDetails, ui-core:components/base/box, ui:components/Settings/Applications/AppInstallVerifyCard, ui:components/Settings/Applications/ApplicationCard

## ui:components/Settings/Applications/AppLogsViewer
앱 실행 로그 뷰어. AppLogsViewer 가 작업 통계와 엔티티별 재색인 통계를 보여 주고 ReindexFailures 가 재색인 실패 목록을 표시한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(AppLogsViewer.component.tsx, AppLogsViewer.interface.ts, ReindexFailures.component.tsx, ReindexFailures.interface.ts); 새 이름: ReindexFailureRecord
- 이어진 모듈: ui:components/common/Table, ui:utils, schema:entity/applications, ui-core:components/base/badges

## ui:components/Settings/Applications/AppRunsHistory
애플리케이션 실행 이력 표. AppRunsHistory 컴포넌트가 AppRunRecordWithId 목록을 조회해 상태와 실행 시간을 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AppRunsHistory.component.tsx, AppRunsHistory.interface.ts); 이름은 그대로
- 이어진 모듈: schema:entity/applications, ui:components/Settings/Applications/AppSchedule, ui:utils, ui-core:icons

## ui:components/Settings/Applications/AppSchedule
애플리케이션 스케줄 선택 컴포넌트 AppSchedule. useAppScheduleOptions 가 제공할 실행 주기 옵션을 정한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AppSchedule.component.tsx, AppScheduleProps.interface.ts); 이름은 그대로
- 이어진 모듈: schema:entity/applications, ui:components/Settings/Applications/AppRunsHistory, ui:components/Settings/Applications/AppDetails, ui:components/discovery/personal-space/Profile/tabs/applications

## ui:components/Settings/Applications/ApplicationCard
애플리케이션 목록에서 앱 하나를 카드로 보여 주는 ApplicationCard 컴포넌트. ApplicationCardProps 로 앱 정보를 받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ApplicationCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/card, ui-core:components/base/tooltip, ui-core:components/foundations

## ui:components/Settings/Applications/ApplicationConfiguration
애플리케이션 설정 폼. ApplicationConfiguration 컴포넌트가 앱의 설정 스키마로 폼을 그리고 값을 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ApplicationConfiguration.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Settings/Applications/AppDetails, schema:entity/applications, schema:entity/applications/marketplace, ui:components/common/FormBuilderV1

## ui:components/Settings/Applications/ApplicationsProvider
설치된 애플리케이션 목록을 공유하는 컨텍스트. ApplicationsProvider 가 값을 제공하고 useApplicationsProvider 훅으로 읽는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ApplicationsProvider.interface.ts, ApplicationsProvider.tsx); 없어진 이름: ApplicationsContext, useApplicationsProvider
- 이어진 모듈: ui:components/AppRouter, ui:components/discovery/personal-space/Profile/tabs/members, schema:entity, ui:components/Settings/Applications/AppDetails

## ui:components/Settings/Applications/MarketPlaceAppDetails
애플리케이션 마켓플레이스 상세 화면(MarketPlaceAppDetails). 앱 정보 탭과 스크린샷(AppScreenshots)을 보여 준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MarketPlaceAppDetails.component.tsx, MarketPlaceAppDetails.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/Settings/Applications/McpApplicationConfiguration
MCP 애플리케이션 설정 화면. McpApplicationConfiguration 이 useMcpConfiguration 으로 기본 URL 과 허용 origin 을 읽고 저장한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(McpApplicationConfiguration.tsx, useMcpConfiguration.ts); 이름은 그대로
- 이어진 모듈: schema:configuration, ui:components/Settings/Applications/AppDetails, ui:utils, schema:settings

## ui:components/Settings/Applications/plugins
애플리케이션 플러그인 인터페이스. AppPlugin 과 PluginRouteProps 가 플러그인 경로와 사이드바 항목이 붙을 위치(RoutePosition)를 정의한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppPlugin.ts); 없어진 이름: LeftSidebarItemExample, RoutePosition, PluginRouteProps, AppPlugin
- 이어진 모듈: ui:components/AppRouter, ui:components/Settings/Applications/ApplicationsProvider, ui:components/Settings/Applications/AppDetails, ui:components/discovery/context-center

## ui:components/Settings/ArchitectureLayersEditor
리니지 설정 화면의 아키텍처 레이어 편집기 컴포넌트. ArchitectureLayersEditor 가 레이어별 입력과 저장 시도 후 오류 표시를 다룬다.
- 파일 1개
- 이어진 모듈: ui-core:icons, ui-core:components/base/buttons, ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui:utils/Lineage

## ui:components/Settings/Bot/BotDetails
봇(Bot) 상세 화면. BotDetails 가 봇 정보를 보여 주고 AuthMechanism 과 AuthMechanismForm 이 봇 인증 토큰과 방식을 관리한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AuthMechanism.tsx, AuthMechanismForm.tsx, BotDetails.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/teams, ui-core:components/base/buttons

## ui:components/Settings/Bot/BotListV1
봇 목록 화면. BotListV1 컴포넌트가 커서 기반 페이지네이션으로 봇을 조회해 표로 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BotListV1.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, schema:type, ui-core:components/base/buttons

## ui:components/Settings/CustomProperty
커스텀 속성 목록 화면(CustomPropertyTable). 속성 유형 배지와 설정 요약을 표로 보여 주고 필터링, 유형 옵션을 만든다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(CustomPropertiesListTable.interface.ts, CustomPropertiesListTable.tsx, CustomPropertyTable.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui:utils, ui:components/common/CustomPropertyTable/CustomPropertyCard, ui:components/common/EmptyPlaceholder

## ui:components/Settings/CustomProperty/AddCustomProperty
커스텀 속성 추가 화면. AddCustomProperty 컴포넌트가 속성 이름, 타입, 설명을 입력받아 엔티티 타입에 추가한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddCustomProperty.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/custom-properties, ui:constants, ui:enums, schema:entity

## ui:components/Settings/CustomProperty/CustomPropertyEditForm
커스텀 속성 수정 폼(CustomPropertyEditForm). 열거형과 엔티티 참조 설정만 편집하고 getCustomPropertyChanges 로 변경분을 만든다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CustomPropertyEditForm.interface.ts, CustomPropertyEditForm.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, schema:type, ui:components/Settings/CustomProperty/EditCustomPropertyModal, ui:constants

## ui:components/Settings/CustomProperty/EditCustomPropertyModal
커스텀 속성을 수정하는 모달(EditCustomPropertyModal). CustomPropertyEditForm 을 감싸 저장한다.
- 파일 2개
- 이어진 모듈: ui:components/Settings/CustomProperty/CustomPropertyEditForm, ui:rest, schema:type, ui-core:components/application/modals

## ui:components/Settings/Email/EmailConfigForm
이메일 설정 폼. EmailConfigForm 컴포넌트가 SMTP 서버, 계정, 발신자 정보를 입력받아 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EmailConfigForm.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, schema:email, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/Settings/Email/TestEmail
테스트 이메일 발송 화면. TestEmail 컴포넌트가 받는 사람 주소를 입력받아 이메일 설정이 동작하는지 확인한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestEmail.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/base/form, ui-core:components/base/input, ui:constants

## ui:components/Settings/Persona/CustomizeUI
페르소나별 UI 사용자 지정 화면. CustomizeUI 컴포넌트가 페르소나에 적용할 메뉴와 페이지 구성을 고르게 한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomizeUI.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/grid, ui:components/Settings/SettingItemCard, ui:constants, ui:hooks

## ui:components/Settings/Services
설정의 서비스 목록 화면 Services. 서비스 카테고리별 목록을 보여 주며 NO_URL_FILTERS 상수를 쓴다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, schema:type, ui:components/common/ListView

## ui:components/Settings/Services/AddIngestion
인제스천 파이프라인 추가와 편집 화면. AddIngestion 컴포넌트가 단계별로 워크플로 설정을 받고 AddIngestionHandle 로 외부에서 제어된다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AddIngestion.component.tsx, IngestionWorkflow.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, schema:api/services/ingestionPipelines

## ui:components/Settings/Services/AddIngestion/IngestionNameCard
인제스천 파이프라인 이름 입력 카드. IngestionNameCard 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionNameCard.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/input, ui:components/Settings/Services/AddIngestion

## ui:components/Settings/Services/AddIngestion/IngestionObjectFieldTemplate
인제스천 워크플로 폼의 객체 필드 레이아웃. IngestionObjectFieldTemplate 이 RJSF 객체 속성을 접이식 영역으로 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionObjectFieldTemplate.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:constants, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/Settings/Services/AddIngestion/IngestionOwnersField
수집(Ingestion) 추가 단계에서 소유자를 고르는 IngestionOwnersField 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionOwnersField.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/input, ui-core:icons, schema:entity, ui-core:components/application/owner

## ui:components/Settings/Services/AddIngestion/Steps
수집 스케줄 단계. ScheduleInterval 과 ScheduleSelectionCards 가 주기를 고르고 validateCronExpression 이 크론 표현식을 검증한다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(ScheduleInterval.tsx, ScheduleInterval.types.ts, ScheduleInterval.utils.ts, ScheduleIntervalStep.tsx, ScheduleSelectionCards.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/DataQuality/AddDataQualityTest/components, ui:constants, ui:utils

## ui:components/Settings/Services/AddService/ServiceFlowStepper
서비스 추가 단계 진행 표시. ServiceFlowStepper 컴포넌트가 서비스 생성 흐름의 현재 단계를 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceFlowStepper.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/Settings/Services/AddIngestion, ui:pages/AddServicePage, ui:pages/EditConnectionFormPage

## ui:components/Settings/Services/AddService/ServiceNameCard
서비스 이름 입력 카드. ServiceNameCard 컴포넌트가 서비스 추가 단계에서 이름을 받는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceNameCard.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/input, ui-core:icons, ui:components/common/RichTextEditor

## ui:components/Settings/Services/AddService/Steps
서비스 추가의 서비스 유형 선택 단계. SelectServiceType 컴포넌트가 SelectServiceTypeProps 로 유형 목록에서 하나를 고르게 한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SelectServiceType.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/services, ui:constants, ui-core:components/base/select

## ui:components/Settings/Services/Ingestion
서비스의 인제스천 탭. Ingestion 컴포넌트가 파이프라인 목록을 보여 주고 AddIngestionButton 이 파이프라인 유형별 추가 버튼을 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AddIngestionButton.component.tsx, AddIngestionButton.interface.ts, Ingestion.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/services/ingestionPipelines, ui:components/ServiceAgents/components

## ui:components/Settings/Services/Ingestion/IngestionListTable
인제스천 파이프라인 표. IngestionListTable 컴포넌트가 ModifiedIngestionPipeline 목록의 상태, 스케줄, 동작 열을 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(IngestionListTable.interface.ts, IngestionListTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/Table, schema:entity/services/ingestionPipelines

## ui:components/Settings/Services/Ingestion/IngestionListTable/IngestionStatusCount
인제스천 목록 표의 실행 상태 개수 셀(IngestionStatusCount). 상태별 배지 색(STATUS_BADGE_COLOR)으로 개수를 보여 준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(IngestionStatusCount.constants.ts, IngestionStatusCount.tsx); 새 이름: STATUS_TILE_CLASS; 없어진 이름: STATUS_BADGE_COLOR
- 이어진 모듈: schema:entity/services/ingestionPipelines, ui-core:components/base/box, ui:components/DataQuality/TestSuite/TestSuitePipelineTab, ui:components/Settings/Services/Ingestion/IngestionListTable

## ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions
인제스천 파이프라인 행의 동작 버튼. PipelineActions 와 PipelineActionsDropdown 이 실행, 편집, 삭제, 배포, 중지 동작을 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(PipelineActions.interface.ts, PipelineActions.tsx, PipelineActionsDropdown.interface.ts, PipelineActionsDropdown.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/services/ingestionPipelines, ui:utils, schema:entity/policies/accessControl

## ui:components/Settings/Services/Ingestion/IngestionPipelineList
인제스천 파이프라인 목록 화면. IngestionPipelineList 컴포넌트가 이름 정렬, 검색, 페이지네이션으로 파이프라인을 조회한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionPipelineList.component.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:utils, ui:constants, schema:entity/services/ingestionPipelines

## ui:components/Settings/Services/Ingestion/IngestionRecentRun
인제스천 파이프라인의 최근 실행 결과를 보여 주는 IngestionRecentRuns 컴포넌트. 실행 상태 배지와 상세 정보를 표시한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionRecentRuns.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/applications, schema:entity/services/ingestionPipelines, ui-core:components/application/hover-card, ui-core:components/base/badges

## ui:components/Settings/Services/Ingestion/IngestionStepper
인제스천 추가 흐름의 단계 표시기. IngestionStepper 컴포넌트가 현재 단계를 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionStepper.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/progress-steps, ui:components/common/EntityImport, ui:pages/AppInstall

## ui:components/Settings/Services/Ingestion/IngestionWorkflowForm
인제스천 워크플로 설정 폼. IngestionWorkflowForm 이 파이프라인 스키마로 폼을 그리고 ProfileSampleConfigField 가 프로파일 샘플링 설정을 입력받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(IngestionWorkflowForm.tsx, ProfileSampleConfigField.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/FormBuilderV1/widgets, ui:utils, ui:components/common/FormBuilderV1/templates, ui-core:components/base/buttons

## ui:components/Settings/Services/Ingestion/MetadataAgentsWidget
서비스의 메타데이터 에이전트 목록 위젯. MetadataAgentsWidget 컴포넌트가 에이전트 파이프라인을 요약해 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MetadataAgentsWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/services/ingestionPipelines, schema:type, ui-core:components/base/card

## ui:components/Settings/Services/ServiceAttributes
서비스 상세의 속성 카드 ServiceAttributesCard. 편집 권한이 없으면 편집 버튼을 숨긴다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceAttributesCard.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/services, ui-core:, ui-core:components/base/buttons, ui-core:components/base/input

## ui:components/Settings/Services/ServiceConfig
서비스 연결 설정과 필터 설정 폼. ConnectionConfigForm 이 연결 정보를 받고 FiltersConfigForm 이 FilterCondition 으로 필터 패턴 정규식을 만든다.
- 파일 13개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui-core:icons, ui:utils, ui:interface, ui:components/common/Form/JSONSchema/JSONSchemaTemplate

## ui:components/Settings/Services/ServiceConnectionDetails
서비스 연결 상세 화면. ServiceConnectionDetails 컴포넌트가 서비스의 연결 설정 값을 읽기 전용으로 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceConnectionDetails.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/services, ui:utils, ui-core:components/base/box, ui-core:components/base/card

## ui:components/Settings/Services/ServiceSectionCard
서비스 상세의 섹션 카드 ServiceSectionCard. 제목 옆 오른쪽 위에 액션 영역을 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceSectionCard.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/Settings/Services/ServiceAttributes, ui:pages/ServiceDetailsPage

## ui:components/Settings/SettingItemCard
설정 메뉴 항목 카드. SettingItemCard 컴포넌트가 설정 페이지의 항목을 아이콘과 이름으로 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SettingItemCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/badges, ui-core:components/base/box, ui-core:components/base/card, ui-core:components/foundations

## ui:components/Settings/Team/TeamDetails
팀 상세 화면 TeamDetailsV1. 팀 탭, TeamHierarchy 드래그 이동 계층 표, RolesAndPoliciesList 역할·정책 목록, getTabs 를 담당한다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(RolesAndPoliciesList.tsx, TeamDetailsV1.constants.ts, TeamDetailsV1.tsx, TeamHierarchy.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui-core:icons, schema:entity/teams

## ui:components/Settings/Team/TeamDetails/TeamsHeaderSection
팀 상세 상단 영역. TeamsInfo 가 팀 정보, TeamsSubscription 이 구독 웹훅, TeamsHeadingLabel 이 제목을 보여 주고 TeamHierarchyNameCell 이 계층 표의 이름 셀을 그린다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(TeamHierarchyNameCell.tsx, TeamsHeadingLabel.component.tsx, TeamsInfo.component.tsx, TeamsSubscription.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:components/Settings/Team/TeamDetails, ui:constants

## ui:components/Settings/Team/TeamDetails/UserTab
팀 상세의 사용자 탭. UserTab 컴포넌트가 팀 소속 사용자를 조회해 표로 보여 주고 사용자 추가와 제거를 처리한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/teams, ui:components/common/EmptyPlaceholder

## ui:components/Settings/Team/TeamImportResult
팀 CSV 가져오기 결과 화면. TeamImportResult 컴포넌트가 TeamCSVRecord 별 성공과 실패를 표로 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TeamImportResult.component.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui-core:icons, ui:components/common/Table, ui-core:components/base/box

## ui:components/Settings/Team/TeamsSelectable
팀을 선택하는 TeamsSelectable 컴포넌트와 buildTeamsSelectableTree 가 만드는 팀 트리. TeamsSelectableNew 신형 버전도 있다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(TeamsSelectable.tsx, TeamsSelectable.utils.ts, TeamsSelectableNew.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/tree-select, ui:utils, schema:entity/teams, schema:entity

## ui:components/Settings/Team/UserImportResult
사용자 CSV 가져오기 결과 화면. UserImportResult 컴포넌트가 UserCSVRecord 별 성공과 실패를 표로 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserImportResult.component.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui-core:icons, ui:components/common/Table, ui-core:components/base/box

## ui:components/Settings/Users
사용자 프로필 화면. Users 컴포넌트가 UserPageTabs 탭으로 활동, 자산, 토큰을 보여 주고 ChangePasswordForm 이 비밀번호 변경을 받는다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ChangePasswordForm.tsx, Users.component.tsx, Users.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:auth, schema:entity/teams

## ui:components/Settings/Users/AccessTokenCard
사용자 액세스 토큰 카드. AccessTokenCard 컴포넌트가 개인 액세스 토큰을 보여 주고 생성, 재생성, 폐기를 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AccessTokenCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Settings/Bot/BotDetails, schema:entity/teams, schema:auth, schema:entity

## ui:components/Settings/Users/AdminPermissionDebugger
관리자용 권한 디버거. AdminPermissionDebugger 컴포넌트가 PERMISSION_RESOURCES 와 PERMISSION_OPERATIONS 로 사용자의 권한 결과를 확인한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AdminPermissionDebugger.component.tsx, AdminPermissionDebugger.constants.ts); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/access-control, schema:entity/policies/accessControl, ui:components/AppRouter, ui:components/PageLayoutV1

## ui:components/Settings/Users/CreateUser
사용자 생성 폼. CreateUser 컴포넌트가 이메일, 팀, 역할, 봇 여부 등 CreateUserFormData 를 받아 제출한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CreateUser.component.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:utils, ui-core:components/application/form-field, schema:api/teams

## ui:components/Settings/Users/UserProfileIcon
내비게이션 바의 사용자 프로필 아이콘 메뉴. UserProfileIcon 컴포넌트가 사용자 이름, 팀, 페르소나 전환, 로그아웃을 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfileIcon.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, schema:entity, ui-core:components/base/badges

## ui:components/Settings/Users/UserProfilePersona
사용자 프로필의 페르소나 영역. UserProfilePersona 컴포넌트가 사용자에게 지정된 페르소나를 보여 주고 변경하게 한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfilePersona.component.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, schema:entity/teams, ui-core:components/base/box, ui-core:components/base/divider

## ui:components/Settings/Users/UsersProfile/UserPermissions
사용자 프로필의 권한 탭. UserPermissions 컴포넌트가 사용자에게 적용되는 역할과 정책 권한을 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserPermissions.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/accordion, ui-core:components/base/badges, ui-core:components/base/box

## ui:components/Settings/Users/UsersProfile/UserProfileImage
사용자 프로필 화면에서 사용자 프로필 이미지를 보여주는 컴포넌트. UserProfileImageProps 로 속성을 받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfileImage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, ui:components/common/ProfilePicture

## ui:components/Settings/Users/UsersProfile/UserProfileInheritedRoles
사용자 프로필 화면에서 팀이나 폴리시를 통해 상속받은 역할을 보여주는 UserProfileInheritedRoles 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfileInheritedRoles.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/teams, ui-core:components/base/divider, ui-core:components/foundations, ui-core:icons

## ui:components/Settings/Users/UsersProfile/UserProfileRoles
사용자 프로필 화면에서 사용자에게 직접 지정된 역할을 보여주고 편집하는 UserProfileRoles 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfileRoles.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/teams, ui:hooks, ui-core:

## ui:components/Settings/Users/UsersProfile/UserProfileTeams
사용자 프로필 화면에서 사용자가 속한 팀 목록을 보여주고 편집하는 UserProfileTeams 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfileTeams.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity, schema:entity/teams, ui-core:components/application/popover

## ui:components/Settings/Users/UsersTab
사용자 설정 화면의 탭에서 사용자 목록을 보여주는 UsersTab 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UsersTabs.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity, schema:entity/teams, ui-core:components/application/modals, ui-core:components/base/buttons

## ui:components/Sidebar
애플리케이션 왼쪽 사이드바 내비게이션을 그리는 Sidebar 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui-core:components/application/app-navigation, ui-core:components/application/app-navigation/base-components, ui:components/AppSidebar

## ui:components/discovery/home
AI 사이드바의 시작 화면인 Home 앱 모듈. homeModule 이 홈 메뉴 항목과 라우트를 등록한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(home.module.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/platform/ai-shell, ui:constants, ui:utils

## ui:components/discovery/personal-space
개인 공간(Inbox, My Data) 앱 모드 모듈. personalSpaceModule, 라우트 상수, Inbox 열린 태스크 수 쿼리(openTaskCountQuery)와 쿼리 키를 정의한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(inbox.constants.ts, openTaskCount.ts, personalSpace.constants.ts, personalSpace.module.tsx); 새 이름: TASK_GROUPING_LABEL_KEY, INBOX_ACTIVITY_FILTER_PARAM, INBOX_MY_ASSETS_ACTIVITY_PATH
- 이어진 모듈: ui:components/discovery/personal-space/InboxPage, ui:components/discovery/personal-space/InboxPage/components, ui:components/MyData/Widgets/MyTasksWidget, ui:components/activity-feed/ActivityFeed

## ui:components/discovery/personal-space/AIUserMenu
AI 모드의 사용자 메뉴 AIUserMenu. 전환 가능한 페르소나(getUserPersonas)와 언어(getLanguageName)를 고르는 항목을 제공한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AIUserMenu.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:hooks, ui:utils/i18next, ui:constants

## ui:components/discovery/personal-space/InboxIconButton
사이드바와 접힌 Rail 에 쓰는 인박스 실행 버튼. InboxIconButton 이 인박스로 이동시키고 열린 작업 수 배지를 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(InboxIconButton.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/discovery/personal-space, ui:hooks, ui-core:components/base/tooltip

## ui:components/discovery/personal-space/InboxPage
개인 공간의 Inbox 페이지. Activity/Triage 탭, 활동 변경 파싱(inbox.utils), 태스크 목록·상세·해결·타임라인 유틸과 useTaskQueue, useInboxActivity 훅을 둔다.
- 파일 29개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(taskDetail.types.ts, taskDetail.utils.ts, taskLabel.utils.ts, useTaskAboutEntity.ts); 새 이름: TaskDetailCalloutTone
- 이어진 모듈: ui:components/discovery/personal-space/InboxPage/components, ui:utils, ui-core:icons, schema:type

## ui:components/discovery/personal-space/InboxPage/components
Inbox 의 UI 조각들. ActivityFeedItem, ActivityToolbar, TaskDetailPanel, TaskActionCommentModal, InboxTaskListItem 등 활동 카드와 태스크 상세 화면을 그린다.
- 파일 33개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui-core:icons, ui:components/discovery/personal-space/InboxPage, ui:utils, ui-core:components/base/box

## ui:components/discovery/personal-space/InboxPage/tabs
인박스의 두 탭. ActivityTab 이 사용자 활동 목록을, TasksTab 이 작업 목록과 상태별 개수(TASK_STATUS_COUNTS_QUERY_KEY)를 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ActivityTab.tsx, TasksTab.tsx); 없어진 이름: TASK_STATUS_COUNTS_QUERY_KEY
- 이어진 모듈: ui:components/discovery/personal-space/InboxPage, ui:components/discovery/personal-space/InboxPage/components, ui:components/common/EmptyPlaceholder, ui:utils

## ui:components/discovery/personal-space/MyData
개인 공간의 My Data 화면. MyData 가 내 자산과 통계 카드를 묶어 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MyData.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/UserAssets, ui:hooks, ui-core:components/application/tabs, ui-core:components/base/box

## ui:components/discovery/personal-space/PersonaFullscreenPortal
홈과 엔티티 페이지의 페르소나 커스터마이즈를 전체 화면으로 띄우는 PersonaFullscreenPortal.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PersonaFullscreenPortal.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, ui-core:components/application/breadcrumbs, ui:components/AppRouter, ui:components/MyData/CustomizableComponents/CustomizablePageHeader

## ui:components/discovery/personal-space/PersonalSpaceGate
개인 공간 접근 권한 게이트. PersonalSpaceGate 가 Inbox 와 My Data 를 볼 권한을 확인해 자식 화면을 보여주거나 막는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PersonalSpaceGate.tsx); 이름은 그대로
- 이어진 모듈: ui:context/PermissionProvider, ui:hooks, ui:utils, ui-core:components/base/box

## ui:components/discovery/personal-space/PersonalSpaceModal
개인 공간 프로필 화면을 띄우는 상시 마운트 오버레이. PersonalSpaceModal 이 ProfilePage 를 모달로 호스팅한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PersonalSpaceModal.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, ui-core:components/application/modals, ui:components/AppRouter, ui:components/discovery/personal-space/MyData

## ui:components/discovery/personal-space/Profile
개인 공간 프로필 페이지. ProfilePage 와 사이드 내비(profileNavConfig), OwnProfile 내 프로필, OtherUserProfile, ProfileDetailsPanel, 비밀번호 변경 가능 판별을 다룬다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(ProfileDetailsPanel.tsx, ProfileDetailsPanel.utils.ts, ProfilePage.tsx, ProfileSideNav.tsx, profileNavConfig.tsx); 새 이름: getApplicableSecurityRows
- 이어진 모듈: ui-core:icons, ui:components/discovery/personal-space/Profile/tabs/members, ui:components/discovery/personal-space/Profile/components, ui:hooks

## ui:components/discovery/personal-space/Profile/components
개인 공간 프로필 설정 화면의 구성 요소. 액세스 토큰, 비밀번호 변경과 강도 표시, 페르소나, 팀, 역할, 도메인, 설명 행과 SettingsSection 을 제공한다.
- 파일 19개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(AccessTokenRow.tsx, DefaultPersonaRow.tsx, PersonaRow.tsx, PreferredNameRow.tsx, RolesRow.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/teams, ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui-core:components/foundations

## ui:components/discovery/personal-space/Profile/customProperties
사용자 프로필의 커스텀 속성 목록. CustomPropertiesList, CustomPropertyRow, UserCustomPropertiesList 가 사용자 접근 권한에 따라 속성을 보여 준다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomPropertyRow.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/CustomPropertyTable/CustomPropertyCard, ui-core:icons, ui:hooks/discovery/personal-space, ui-core:components/base/box

## ui:components/discovery/personal-space/Profile/tabs
프로필의 Permissions 탭. PermissionsTab 이 사용자의 직접 역할, 팀 권한, 상속 권한 섹션을 쌓아 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PermissionsTab.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/permissions, ui-core:icons, schema:entity/teams, ui-core:components/base/badges

## ui:components/discovery/personal-space/Profile/tabs/access-control
프로필의 접근 제어 탭. 역할·정책·규칙 목록과 폼, 감사 로그, 디버거, 사용자 권한, PolicyEnforcementSection 을 담당한다.
- 파일 20개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(AccessControlAddPolicyForm.tsx, AccessControlAddRoleForm.tsx, AccessControlAuditLogFilters.tsx, AccessControlDebuggerPanel.tsx, AccessControlPoliciesPanel.tsx, AccessControlPolicyDetail.tsx 외 3개); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:rest, ui-core:components/base/box

## ui:components/discovery/personal-space/Profile/tabs/applications
프로필 설정의 애플리케이션 탭. ApplicationsPanel 목록, 마켓플레이스, AppInstall 설치, AppDetail 상세, 스케줄 편집, AppConfigForm 과 McpConfigForm 설정 폼을 다룬다.
- 파일 14개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 12개 바뀜(AppConfigForm.tsx, AppDetail.constants.ts, AppDetail.tsx, AppInstall.tsx, AppScheduleEdit.tsx, ApplicationCard.tsx 외 6개); 새 이름: TAB_MCP_CONNECTIONS, TAB_MCP_CLIENTS, APP_TAB_PARAM; 없어진 이름: PAGE_SIZE_OPTIONS
- 이어진 모듈: ui:utils, ui-core:icons, ui-core:components/base/box, ui:hooks

## ui:components/discovery/personal-space/Profile/tabs/bots
프로필 모달의 Bots 탭. 봇 목록, 추가 폼(BotAddForm), 상세, 토큰 발급과 만료 기간 선택(BotTokenSection)을 맡는다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(BotAddForm.tsx, BotDetailPanel.tsx, BotTokenSection.tsx, BotsListPanel.tsx, BotsPanel.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui-core:components/base/buttons, ui:hooks

## ui:components/discovery/personal-space/Profile/tabs/custom-properties
프로필 설정의 커스텀 속성 관리 탭. 엔티티 유형 그룹 목록, 속성 추가·수정·상세 페이지, 해시 경로 해석(parseCustomPropertiesHash), 페이로드 변환을 담당한다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 8개 바뀜(CustomPropertiesAddPage.tsx, CustomPropertiesDetailPage.tsx, CustomPropertiesEditPage.tsx, CustomPropertiesLandingPage.tsx, CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.tsx 외 2개); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, schema:entity, ui-core:components/base/box

## ui:components/discovery/personal-space/Profile/tabs/governance
프로필 모달의 Governance 탭. 용어집(Glossary) 목록과 폼, 인테이크(Intake) 목록과 폼, 랜딩 화면을 제공한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(Governance.utils.ts, GovernanceGlossaryFormPage.tsx, GovernanceGlossaryList.tsx, GovernanceIntakeFormPage.tsx, GovernanceIntakeList.tsx, GovernanceLanding.tsx 외 1개); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:pages/GlossaryTermRelationSettings, ui:rest

## ui:components/discovery/personal-space/Profile/tabs/members
프로필 설정의 멤버(Members) 탭. 사용자와 팀 목록·상세, 사용자 생성과 CSV 가져오기, 온라인 사용자, 팀 계층 드래그, 사용자 상세 접근 권한과 헤더 훅을 다룬다.
- 파일 31개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 24개 바뀜(Members.constants.ts, Members.types.ts, Members.utils.ts, MembersAddTeamForm.tsx, MembersAssetsTab.tsx, MembersCreateUserForm.tsx 외 18개); 새 이름: TEAMS_TABLE_SCROLL, TEAMS_PAGE_SIZE_OPTIONS, resolveSelectedItems; 없어진 이름: mergeRoleItems
- 이어진 모듈: ui:utils, ui-core:icons, ui:constants, ui-core:components/base/buttons

## ui:components/discovery/personal-space/Profile/tabs/notification
프로필 모달의 Notification 탭. 알림 규칙 목록·상세·폼, 대상(destination) 설정, 필터 편집기, 최근 이벤트, 진단 정보와 알림 섹션 구성을 맡는다.
- 파일 15개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 12개 바뀜(Notification.utils.ts, NotificationAlertArgFields.tsx, NotificationAlertConfigView.tsx, NotificationAlertDetail.tsx, NotificationAlertForm.tsx, NotificationAlertsPanel.tsx 외 6개); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui-core:components/base/box, ui:context/PermissionProvider

## ui:components/discovery/personal-space/Profile/tabs/permissions
Permissions 탭의 섹션 컴포넌트. MembershipSection, DirectRolesSection, TeamPermissionsSection, InheritedPermissionsSection, RoleCard, PolicyAccordion 이 역할과 정책을 보여준다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(DirectRolesSection.tsx, InheritedPermissionsSection.tsx, MembershipSection.tsx, PermissionSectionSkeleton.tsx, TeamPermissionsSection.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/box, ui-core:components/foundations, ui:rest, ui-core:components/base/card

## ui:components/discovery/personal-space/Profile/tabs/personas
프로필 모달의 Personas 탭. 페르소나 목록, 추가 폼, 상세, 사용자 탭, 커스터마이즈 카테고리 그리드와 전체 화면 카테고리 판단을 맡는다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(PersonaAddForm.tsx, PersonaCustomizeGrid.tsx, PersonaDetail.tsx, PersonaUsersTab.tsx, Personas.utils.ts, PersonasLanding.tsx 외 1개); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/discovery/personal-space/Profile/tabs/personas/customize
페르소나 UI 커스터마이즈 편집기. 랜딩 페이지, 마켓플레이스, 내비게이션, AI 사이드바, 앱 레이아웃, 엔티티 페이지를 편집하고 savePersonaDocument 로 저장한다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(AiSidebarEditor.tsx, AppLayoutEditor.tsx, LandingPageEditor.tsx, MarketplaceEditor.tsx, NavigationEditor.tsx, NavigationEditor.utils.ts 외 3개); 이름은 그대로
- 이어진 모듈: ui:utils, schema:system/ui, ui-core:components/base/box, ui-core:components/base/card

## ui:components/discovery/personal-space/Profile/tabs/platform-settings
플랫폼 설정 페이지. 이메일, 로그인, 테마, 로고, 시간 형식, 프로파일러, 데이터 품질 차원, 리니지, 테이블 스키마, 학습 리소스, 헬스 체크 설정의 조회 화면과 편집 폼을 담는다.
- 파일 49개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui:utils, ui:rest

## ui:components/discovery/personal-space/Profile/tabs/platform-settings/search
플랫폼 설정의 검색 설정. 전역 검색 설정, 엔티티별 랭킹과 필드 값 부스트 표, 용어 부스트, 하이브리드 가중치, 매칭 필드, 검색 미리보기를 편집한다.
- 파일 17개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(EntitySearchSettings.tsx, FieldValueBoostTable.tsx, GlobalSearchSettings.tsx, HybridWeightsSection.tsx, MatchingFieldCard.tsx, NumberSettingRow.tsx 외 3개); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui:components/discovery/personal-space/Profile/tabs/platform-settings, schema:configuration

## ui:components/discovery/personal-space/Profile/tabs/preferences
프로필 모달의 Preferences 패널. 기기별 테마, 컴팩트 사이드바, 언어 설정을 다룬다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PreferencesPanel.tsx); 이름은 그대로
- 이어진 모듈: ui:context/UntitledUIThemeProvider, ui:utils/i18next, ui-core:, ui-core:components/application/tabs

## ui:components/discovery/personal-space/Profile/tabs/sso
SSO 설정 화면. SsoPanel 이 제공자 선택 그리드(SsoProviderGrid), 개요(SsoOverview), 설정 폼(SsoConfigureForm)을 전환하고 해시 경로를 해석한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(SsoOverview.tsx, SsoProviderGrid.tsx); 이름은 그대로
- 이어진 모듈: schema:settings, ui-core:components/base/box, ui-core:components/foundations, ui:utils

## ui:components/discovery/personal-space/UserAssets
사용자가 소유하거나 팔로우한 자산 보기 UserAssetsView. 통계 타일, 검색·유형 필터, 자산 카드 목록과 useUserAssetsList, useUserAssetStats 훅을 가진다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(UserAssetCard.tsx, UserAssetStats.tsx, UserAssets.utils.ts, UserAssetsEmpty.tsx, UserAssetsView.tsx, useUserAssetsList.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/teams, ui-core:components/base/box

## ui:components/platform/ai-shell
AI 앱 모드의 바깥 틀. AppShell 이 사이드바, 배너, 라우트 콘텐츠, 오버레이를 배치하고 sharedAppModules 와 useIntent 가 모듈 목록과 인텐트를 다룬다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AppShell.tsx, appModeExtensions.ts); 새 이름: useAppModeUserMenuItems, useGlobalSearchSources, useGlobalSearchQueryAction
- 이어진 모듈: ui:components/platform/ai-shell/Sidebar, ui:components/platform/ai-shell/GlobalSearch, ui:components/platform/ai-shell/AppModeRoutes, ui:hooks

## ui:components/platform/ai-shell/AINotFoundPage
AI 앱 모드에서 없는 페이지에 접속했을 때 보여 주는 AINotFoundPage 화면. 점선 리니지 간선이 있는 일러스트를 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AINotFoundPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/platform/ai-shell/AiModeIntroVideo
AI 모드 첫 방문 시 Classic 페이지 위치를 알려주는 AiModeIntroVideo 와 소개 영상 모달.
- 파일 3개
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/base/badges, ui-core:components/base/box, ui-core:components/foundations

## ui:components/platform/ai-shell/AppModeRoutes
AI 쉘 앱 모드의 최상위 라우트 컴포넌트 AppModeRoutes. resolveAppModuleRoutes 가 모듈 라우트를 합치고 CLASSIC_ONLY_ROUTE_PATHS 는 클래식 전용 경로를 정한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AppModeRoutes.constants.ts, AppModeRoutes.tsx); 이름은 그대로
- 이어진 모듈: ui:components/platform/ai-shell, ui:components/AppRouter, ui:components/platform/ai-shell/KeepAliveRoutes, ui:constants

## ui:components/platform/ai-shell/GlobalSearch
AI 모드 전역 검색 GlobalSearchModal. 입력, 탭·필터 바, 결과 목록, 자산 요약 패널과 useGlobalSearchResults, 최근 항목 훅을 둔다.
- 파일 23개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui-core:icons, ui:utils, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/platform/ai-shell/KeepAliveRoutes
앱 모드에서 방문한 페이지를 유지해 두는 KeepAliveRoutes. isCacheableRoutePath 와 getActiveCacheableRoute 로 캐시 가능한 활성 라우트를 고른다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KeepAliveRoutes.tsx); 이름은 그대로
- 이어진 모듈: ui:components/platform/ai-shell/AppModeRoutes, ui-core:charts, ui:components/platform/ai-shell/context, ui:context/RouteVisibilityProvider

## ui:components/platform/ai-shell/LiveRefreshBoundary
유지된 앱 모드 페이지를 다시 활성화할 때 데이터를 새로 고치는 LiveRefreshBoundary 래퍼. 자체 조회 훅이 없는 임베드 화면에 쓴다.
- 파일 1개
- 이어진 모듈: ui:components/ContextCenter/ContextCenterLayout, ui:components/governance/marketplace, ui:components/observability/ObservabilityModule, ui:components/platform/ai-shell/PermissionedLiveRoute

## ui:components/platform/ai-shell/PermissionedLiveRoute
PermissionedLiveRoute 는 리소스 보기 권한을 확인한 뒤에만 앱 모드 페이지를 보여 주고, 라이브 갱신 라우트로 감싼다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/governance/marketplace, ui:components/platform/ai-shell/LiveRefreshBoundary, ui:context/PermissionProvider

## ui:components/platform/ai-shell/Sidebar
AI 모드 사이드바. Sidebar, Rail, MainPanel, SubPanel 과 navConfig 가 메뉴를 구성하고 sidebarCustomization 이 페르소나별 메뉴 순서와 More 그룹을 적용한다.
- 파일 19개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 13개 바뀜(ContextCenterSubNavSections.tsx, MainPanel.tsx, MoreNavPopover.tsx, Rail.tsx, Sidebar.tsx, SidebarSearchButton.tsx 외 7개); 새 이름: resolveSubNavHref, getSubNavItemId, getHiddenSubNavItemIds, filterSubNavConfig, applySubNavVisibility, readMainCollapsedPreference; 없어진 이름: SIDEBAR_COLLAPSED_EVENT, readCompactSidebarPreference, setCompactSidebarPreference
- 이어진 모듈: ui:components/platform/ai-shell, ui-core:icons, ui:rest, ui-core:components/base/buttons

## ui:components/platform/ai-shell/context
앱 모드 라우트가 활성화될 때 재검증을 알리는 RouteActivationContext 저장소와, 탭 포커스 시에도 반응하는 useRouteActivation 훅.
- 파일 2개
- 이어진 모듈: ui:components/MyData/HomeLandingPage, ui:components/ContextCenter/ContextCenterLayout, ui:components/MyData/Widgets/PlatformHealthWidget, ui:components/integration/ConnectionsPage

## ui:components/platform/ai-shell/state
사용자가 마지막으로 들어간 앱 모듈을 메모리에 보관하는 useActiveModuleStore. matchModuleByPathname 과 useSyncActiveModule 로 경로와 맞춘다.
- 파일 1개
- 이어진 모듈: ui:components/platform/ai-shell, ui:components/platform/ai-shell/Sidebar, ui:components/platform/ai-shell/AppModeRoutes, ui:constants

## ui:components/platform/persona/PersonaLandingRedirect
앱 첫 진입 경로를 선택한 페르소나의 기본 랜딩 페이지로 보내는 PersonaLandingRedirect.
- 파일 2개
- 이어진 모듈: ui:constants, ui:components/AppRouter, ui:components/common/Loader, ui:constants/platform

## ui:components/platform/settings/SettingsSourceBanner
설정 값이 어디서 왔는지 알리는 SettingsSourceBanner 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/platform-settings, schema:system, ui-core:components/application/modals, ui-core:components/base/alert

## ui:components/platform/settings/mcp
(설명 없음)
- 파일 1개
- 이어진 모듈: ui-core:components/application/table, ui:components/platform/settings/mcp/McpClientsTable, ui:components/platform/settings/mcp/McpConnectionsTable

## ui:components/platform/settings/mcp/McpClientsTable
플랫폼 설정의 MCP 클라이언트 목록 표 McpClientsTable.
- 파일 2개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:api/mcp, schema:type, ui-core:, ui-core:components/application/modals

## ui:components/platform/settings/mcp/McpConnectionsTable
(설명 없음)
- 파일 3개
- 이어진 모듈: schema:api/mcp, ui:components/common/EmptyPlaceholder, ui:constants, ui:rest

## ui:pages/AccessNotAllowedPage
접근 권한이 없을 때 보여주는 AccessNotAllowedPage 화면.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AccessNotAllowedPage.tsx); 이름은 그대로
- 이어진 모듈: ui:components/AppRouter, ui-core:components/foundations, ui:components/common/DocumentTitle, ui:components/common/EmptyPlaceholder

## ui:pages/AppearanceConfigSettingsPage
로고, 브랜드 색 등 외관(Appearance) 설정을 편집하는 AppearanceConfigSettingsPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppearanceConfigSettingsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:configuration, ui-core:components/base/input, ui-core:icons

## ui:pages/AuditLogsPage
감사 로그(Audit Log) 목록을 조회하고 필터링하는 AuditLogsPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AuditLogsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:constants, ui-core:components/base/buttons

## ui:pages/Configuration/DataAssetRules
데이터 자산 규칙(Data Asset Rules) 설정 페이지 DataAssetRulesPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataAssetRulesPage.tsx); 이름은 그대로
- 이어진 모듈: ui:components/AppRouter, ui:components/DataAssetRules, ui:components/PageHeader, ui:components/PageLayoutV1

## ui:pages/Configuration/EditLoginConfiguration
로그인 설정을 수정하는 EditLoginConfigurationPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EditLoginConfigurationPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, ui:constants, ui:utils, schema:configuration

## ui:pages/Configuration/EditUrlConfiguration
URL 설정(사이트 주소 등)을 수정하는 EditUrlConfigurationPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EditUrlConfigurationPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, schema:configuration, schema:settings

## ui:pages/Configuration/LoginConfigurationDetails
로그인 설정의 현재 값을 보여주는 LoginConfigurationPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LoginConfigurationPage.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui-core:icons, ui:components/common/TitleBreadcrumb, ui:utils

## ui:pages/Configuration/UrlConfiguration
URL 설정의 현재 값을 보여주는 UrlConfigurationPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UrlConfigurationPage.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:components/common/TitleBreadcrumb, ui:utils, schema:configuration

## ui:pages/CustomPropertiesPageV1
엔티티 유형별 사용자 정의 속성(Custom Properties)을 관리하는 CustomPropertiesPageV1.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomPropertiesPageV1.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/AppRouter, ui:components/common/TitleBreadcrumb, ui:constants

## ui:pages/CustomizablePage
페르소나별 화면 커스터마이즈 페이지 CustomizablePage. fetchPersonaCustomization 으로 페르소나와 레이아웃 문서를 불러오고 useCustomizeStore 를 둔다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:system/ui, ui:components/discovery/personal-space/Profile/tabs/personas/customize, ui:utils/CustomizePage

## ui:pages/CustomizeAppModeSidebarPage
페르소나별로 AI 앱 모드 사이드바를 편집하는 CustomizeAppModeSidebarPage. 메뉴 순서, 표시 여부, More 그룹 이동을 트리로 다룬다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CustomizeAppModeSidebarPage.tsx, CustomizeAppModeSidebarPage.utils.ts); 새 이름: getSidebarSubNavRows, getModulesWithHiddenSubItems
- 이어진 모듈: ui:components/platform/ai-shell/Sidebar, ui-core:icons, ui:utils, schema:system/ui

## ui:pages/EditEmailConfigPage
이메일 서버 설정 수정 페이지. EditEmailConfigPage.component.tsx 가 SMTP 이메일 설정을 폼으로 편집하고 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EditEmailConfigPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, schema:email, schema:settings

## ui:pages/EmailConfigSettingsPage
이메일 설정 조회 페이지. EmailConfigSettingsPage.component.tsx 가 현재 이메일 설정을 보여주고 수정 화면으로 이동시킨다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EmailConfigSettingsPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, ui:components/common/TitleBreadcrumb, schema:email

## ui:pages/ForbiddenPage
권한이 없을 때 보여주는 접근 금지 페이지. ForbiddenPage.tsx 가 안내 문구를 출력한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ForbiddenPage.tsx); 이름은 그대로
- 이어진 모듈: ui:components/AppRouter, ui:components/common/EmptyPlaceholder, ui:hoc

## ui:pages/GlobalSettingPage
전역 설정 페이지. GlobalSettingPage.tsx 가 설정 카테고리 목록을 보여주고 각 카테고리로 이동시킨다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlobalSettingPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:hooks, ui-core:components/base/grid

## ui:pages/GlobalSettingPage/GlobalSettingCategory
전역 설정의 카테고리별 하위 페이지. GlobalSettingCategoryPage.tsx 가 선택한 카테고리의 설정 항목 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlobalSettingCategoryPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:components/common/TitleBreadcrumb, ui:hooks

## ui:pages/LearningResourcesPage
학습 리소스 관리 페이지. LearningResourcesPage 가 목록을 보이고, LearningResourceForm 이 리소스를 만들고 수정하는 폼을 제공한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(LearningResourceForm.component.tsx, LearningResourcesPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/buttons, ui:pages/LearningResourcesPage/hooks, ui:rest

## ui:pages/LearningResourcesPage/hooks
학습 리소스 페이지용 훅. useLearningResources 가 목록을 가져오고, useLearningResourceFilters 가 필터를, useLearningResourceActions 가 작업을 처리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(useLearningResourceActions.ts, useLearningResourceFilters.tsx, useLearningResources.ts); 이름은 그대로
- 이어진 모듈: ui:pages/LearningResourcesPage, ui-core:components/base/buttons, ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui:constants

## ui:pages/MyDataPage
클래식 모드 홈 라우트인 MyDataPage.component. 내 데이터 홈 화면과 위젯 레이아웃을 렌더링한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MyDataPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/AppRouter, ui:components/MyData/HomeLandingPage, ui:components/MyData/WelcomeScreen, ui:components/common/DocumentTitle

## ui:pages/OmHealth
OpenMetadata 상태 점검 페이지. OmHealthPage.tsx 가 서버 구성 요소의 상태를 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(OmHealthPage.tsx); 이름은 그대로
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
- 이어진 모듈: ui-core:icons, ui:utils, ui:components/common/EntityPageInfos/ManageButton, ui:enums

## ui:pages/Persona/PersonaListPage
페르소나 목록 페이지. PersonaPage 가 페르소나를 목록으로 보여주고 추가 기능을 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PersonaPage.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:components/common/NextPrevious, ui:components/common/TitleBreadcrumb, ui:enums

## ui:pages/Settings/DefaultAppModePage
설정 메뉴의 기본 앱 모드를 정하는 DefaultAppModePage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DefaultAppModePage.tsx); 이름은 그대로
- 이어진 모듈: schema:api/configuration, schema:settings, ui-core:components/base/box, ui-core:components/base/buttons

## ui:pages/Settings/DefaultTimeFormatPage
설정의 기본 시간 형식 페이지. DefaultTimeFormatPage 에서 조직 전체에 적용할 시간 표시 형식(12/24시간)을 고르고 저장한다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:api/configuration, ui-core:components/base/box, ui-core:components/base/buttons

## ui:pages/Settings/MetricSettingsPage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui-core:components/base/box, ui:components/AppRouter, ui:components/PageHeader

## ui:pages/SettingsNavigationPage
설정 화면의 내비게이션 페이지 SettingsNavigationPage. 좌측 메뉴 같은 내비게이션 항목 표시 설정을 편집한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SettingsNavigationPage.tsx); 이름은 그대로
- 이어진 모듈: ui:pages/CustomizablePage, ui:utils, schema:entity/teams, schema:system/ui

## ui:pages/SwaggerPage
API 문서를 보여 주는 SwaggerPage 와 RapiDoc 을 감싼 RapiDocReact 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SwaggerPage.tsx); 이름은 그대로
- 이어진 모듈: ui:components/AppRouter, ui:components/common/DocumentTitle, ui:components/common/Loader, ui:hooks

## ui:pages/platform/persona/PersonaAppLayoutPage
페르소나 앱 레이아웃 설정 페이지. PersonaAppLayoutPage 에서 페르소나별 랜딩 페이지와 페이지 보기 모드 선호 항목을 편집한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PersonaAppLayoutPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:icons, ui:utils/CustomizePage, schema:entity/docStore

## ui:pages/platform/settings/SystemAnnouncementFormPage
시스템 공지를 추가, 수정, 복제하는 설정 페이지. SystemAnnouncementFormPage 가 공지 폼을 보여 주고 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SystemAnnouncementFormPage.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, ui-core:components/application/page-layout, ui:components/AppRouter, ui:components/common/DocumentTitle

## ui:pages/platform/settings/SystemAnnouncementsPage
설정의 알림 > 공지 목록 페이지. SystemAnnouncementsPage 가 시스템 공지를 조회하고 상태별로 나열하며 편집과 삭제로 이어 준다.
- 파일 1개
- 이어진 모듈: ui-core:components/application/page-layout, ui-core:components/base/buttons, ui-core:icons, ui:components/AppRouter
