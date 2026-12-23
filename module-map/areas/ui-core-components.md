# 영역: ui-core-components

코어 패키지의 버튼, 입력, 표 같은 기본 UI 컴포넌트 모음 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui-core:components
체크박스 아이콘 컴포넌트. CheckboxBlankIcon, CheckboxCheckedIcon, CheckboxIndeterminateIcon을 제공하며 index.ts에서 컴포넌트를 내보낸다.
- 파일 2개
- 이어진 모듈: ui-core:components/application/date-picker, ui-core:components/base/buttons, ui-core:components/application/form-field, ui-core:components/base/select

## ui-core:components/application/accordion
접고 펼치는 Accordion UI 컴포넌트. Accordion, AccordionItem, AccordionHeader, AccordionPanel로 구성된다.
- 파일 1개
- 이어진 모듈: ui-core:components, ui-core:stories, ui-core:utils, ui:components/Alerts/DestinationFormItemV2/DestinationSelectItemV2/DestinationConfigField

## ui-core:components/application/app-navigation
앱 내비게이션 항목 타입 정의. config.ts의 NavItemType, NavItemDividerType이 메뉴 항목과 구분선의 형태를 나타낸다.
- 파일 1개
- 이어진 모듈: ui-core:components, ui-core:components/application/app-navigation/base-components, ui:components/Sidebar, ui:constants

## ui-core:components/application/app-navigation/base-components
앱 내비게이션 기본 부품. NavItemBase, NavItemButton, NavList, NavAccountCard, MobileNavigationHeader가 사이드 메뉴와 모바일 헤더를 구성한다.
- 파일 5개
- 이어진 모듈: ui-core:components, ui-core:utils, ui-core:stories, ui-core:components/application/app-navigation

## ui-core:components/application/breadcrumbs
경로를 보여 주는 Breadcrumbs 컴포넌트. 유형, 구분자, 크기와 BreadcrumbItemType 항목을 받아 렌더링한다.
- 파일 1개
- 이어진 모듈: ui:components/common/HeaderBreadcrumb, ui-core:components/application/page-header, ui-core:stories, ui:utils

## ui-core:components/application/date-picker
날짜 선택 UI. DatePicker, DateRangePicker, Calendar, RangeCalendar, CalendarCell, DateInput, RangePresetButton으로 날짜와 기간 선택을 구성한다.
- 파일 7개
- 이어진 모듈: ui-core:components, ui-core:utils, ui-core:components/base/buttons, ui-core:i18n

## ui-core:components/application/empty-placeholder
빈 상태 안내 화면. EmptyPlaceholder가 variant에 따라 BlankEmptyPlaceholder, FeaturesEmptyPlaceholder를 고르고 EmptyPlaceholderShell이 공통 틀을 그린다.
- 파일 4개
- 이어진 모듈: ui:components/common/EmptyPlaceholder, ui-core:components/base/box, ui-core:utils, ui:components/DataQuality/TestSuite/TestSuiteList

## ui-core:components/application/file-upload
파일 업로드 UI. FileUploadDropZone이 드래그 앤 드롭을 받고 FileListItemProgressBar가 진행률을 보이며 getReadableFileSize가 크기를 표시한다.
- 파일 2개
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components, ui-core:components/application/form-field/fields, ui-core:components/base/progress-indicators

## ui-core:components/application/filter-bar
목록 위에 필터와 동작 버튼을 배치하는 FilterBar 레이아웃 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components, ui-core:i18n, ui-core:stories, ui-core:utils

## ui-core:components/application/form-field
폼 필드 렌더링과 필드 도움말. FormFields, renderFieldElement가 FieldTypes별 입력을 그리고 FieldDocProvider, FieldDocPanel이 포커스된 필드의 문서를 보여 준다.
- 파일 7개
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, ui:components/Domain/AddDomainForm, ui-core:components, ui:components/TestLibrary/TestDefinitionForm

## ui-core:components/application/form-field/fields
폼 전용 필드 입력 컴포넌트. ColorPickerField, CoverImageUploadField, IconPickerField가 색상, 커버 이미지, 아이콘 선택을 처리한다.
- 파일 3개
- 이어진 모듈: ui-core:components/application/form-field, ui-core:colors, ui-core:utils, ui-core:components/base/box

## ui-core:components/application/modals
모달 대화상자 컴포넌트. DialogTrigger, ModalOverlay, Modal, Dialog로 오버레이 창을 구성한다.
- 파일 1개
- 이어진 모듈: ui-core:stories, ui:components/WorkflowDefinitions/WorkflowBuilder, ui-core:components, ui-core:components/base/buttons

## ui-core:components/application/page-header
PageHeader 컴포넌트. 브레드크럼 줄 위에 제목, 동작 버튼, 하단 탭 영역을 배치하며 PageHeaderTab, PageHeaderVariant 타입이 있다.
- 파일 2개
- 이어진 모듈: ui-core:components/application/breadcrumbs, ui-core:components/base/input, ui-core:components, ui-core:components/application/page-layout

## ui-core:components/application/page-layout
PageLayout 컴포넌트. 헤더, 패널, 콘텐츠 영역을 배치하고 content·page 스크롤 모드와 PanelSize 크기를 지원한다.
- 파일 2개
- 이어진 모듈: ui-core:components, ui-core:components/application/page-header, ui-core:components/common/document-title, ui-core:stories

## ui-core:components/application/pagination
페이지 이동 UI. Pagination 기반 컴포넌트와 PaginationDot, PaginationLine, 카드·버튼 그룹 형태의 PaginationPageDefault 등 여러 변형을 제공한다.
- 파일 4개
- 이어진 모듈: ui-core:components, ui-core:utils, ui-core:i18n, ui-core:stories

## ui-core:components/application/popover
Popover와 PopoverTrigger 컴포넌트. 트리거 요소를 눌렀을 때 내용을 띄워 보여 준다.
- 파일 1개
- 이어진 모듈: ui-core:components, ui-core:stories, ui-core:utils, ui:components/BlockEditor/Extensions/File

## ui-core:components/application/progress-steps
단계 진행을 표시하는 ProgressSteps 컴포넌트. 단계 상태, 유형, 가로·세로 방향, 크기, 라벨 위치를 지원한다.
- 파일 1개
- 이어진 모듈: ui-core:components, ui-core:components/foundations/featured-icon, ui-core:stories, ui-core:utils

## ui-core:components/application/slideout-menus
화면 옆에서 밀려 나오는 슬라이드아웃 메뉴. slideout-menu.tsx의 ModalOverlay, Modal, Dialog로 구성한다.
- 파일 1개
- 이어진 모듈: ui:components/common/atoms/drawer, ui:components/WorkflowDefinitions/WorkflowBuilder, ui:pages/TagsPage, ui-core:components

## ui-core:components/application/table
테이블 행마다 붙는 동작 메뉴 TableRowActionsDropdown을 제공하는 table 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components, ui-core:components/base/badges, ui-core:components/base/checkbox, ui-core:components/base/dropdown

## ui-core:components/application/tabs
탭 UI 컴포넌트. Tabs, TabList, Tab, TabPanel로 탭 전환 화면을 구성한다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/badges, ui-core:utils, ui-core:components, ui-core:components/application/form-field/fields

## ui-core:components/application/toast
토스트 알림. toast-store의 showToast, toast가 toastQueue에 메시지를 넣고 ToastProvider가 위치에 맞춰 Toast를 렌더링한다.
- 파일 4개
- 이어진 모듈: ui-core:components, ui-core:stories, ui-core:utils, ui:utils

## ui-core:components/application/tree
트리 UI 컴포넌트 Tree. 항목 확장 버튼, 더 불러오기 항목, 헤더, 섹션과 드래그로 항목을 옮기는 TreeItemMoveEvent를 다룬다.
- 파일 1개
- 이어진 모듈: ui-core:components/application/tree-select, ui-core:components, ui-core:i18n, ui-core:stories

## ui-core:components/application/tree-select
트리 선택 컴포넌트 TreeSelect. useTreeSelectData, useTreeSelectSearch, useTreeSelectSelection 훅이 비동기 데이터 로드, 검색, 선택 상태를 관리한다.
- 파일 6개
- 이어진 모듈: ui:components/common/GlossaryTermTreeSelect, ui-core:components, ui-core:components/application/tree, ui-core:components/base/input

## ui-core:components/base/alert
알림 메시지 Alert 컴포넌트. AlertVariant에 따라 정보, 경고, 오류 등의 스타일로 표시한다.
- 파일 1개
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, ui:components/Settings/Services/ServiceConfig, ui-core:components, ui-core:components/application/form-field

## ui-core:components/base/autocomplete
자동완성 입력 컴포넌트. AutocompleteBase가 입력과 목록을 관리하고 AutocompleteItem이 각 선택지를 그린다.
- 파일 2개
- 이어진 모듈: ui-core:utils, ui-core:components/base/select, ui-core:components, ui-core:components/base/avatar

## ui-core:components/base/avatar
사용자 아바타. Avatar, AvatarLabelGroup, AvatarProfilePhoto가 이미지나 이니셜을 보여 주며 getInitials가 이름에서 이니셜을 만든다.
- 파일 4개
- 이어진 모듈: ui-core:components, ui-core:components/base/select, ui-core:stories, ui-core:utils

## ui-core:components/base/avatar/base-components
아바타 부속 요소. AvatarAddButton, AvatarCompanyIcon, AvatarOnlineIndicator, VerifiedTick이 추가 버튼, 회사 아이콘, 온라인 표시, 인증 표시를 그린다.
- 파일 5개
- 이어진 모듈: ui-core:utils, ui-core:components/base/avatar, ui-core:components, ui-core:components/base/tooltip

## ui-core:components/base/badges
배지 컴포넌트. Badge, BadgeWithDot, BadgeWithIcon, BadgeWithFlag, BadgeWithImage, BadgeWithButton과 BadgeGroup이 색상과 크기별로 상태 표시를 한다.
- 파일 3개
- 이어진 모듈: ui-core:stories, ui:components/ServiceAgents/components, ui-core:components, ui-core:utils

## ui-core:components/base/box
레이아웃용 Box 컴포넌트. Direction, GapValues 속성으로 flex 방향과 간격을 지정해 자식을 배치한다.
- 파일 1개
- 이어진 모듈: ui:components/ServiceAgents/components, ui-core:components/application/empty-placeholder, ui-core:components/application/form-field/fields, ui:components/DataQuality/IncidentManager/TestCaseStatus/InlineIncidentStatus

## ui-core:components/base/button-group
관련 버튼을 한 줄로 묶는 ButtonGroup과 ButtonGroupItem 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:utils, ui-core:components, ui-core:components/application/pagination, ui-core:stories

## ui-core:components/base/buttons
버튼 컴포넌트. Button, ButtonUtility, CloseButton, SocialButton과 소셜 로고, 앱 스토어(GooglePlay, AppStore) 버튼을 제공한다.
- 파일 7개
- 이어진 모듈: ui-core:utils, ui-core:stories, ui-core:components, ui:components/OntologyExplorer

## ui-core:components/base/card
카드 컴포넌트 Card. CardSize에 따른 스타일과 CardHeader, CardContent, CardFooter 속성을 제공한다.
- 파일 1개
- 이어진 모듈: ui:components/WorkflowDefinitions/WorkflowBuilder, ui:components/ServiceAgents/components, ui:components/ContextCenter/DocumentsView, ui:components/OntologyExplorer

## ui-core:components/base/checkbox
체크박스 컴포넌트. CheckboxBase와 Checkbox가 선택, 미선택, 부분 선택 상태를 표시한다.
- 파일 1개
- 이어진 모듈: ui-core:utils, ui-core:components, ui-core:components/application/form-field, ui-core:components/application/table

## ui-core:components/base/divider
구분선 Divider 컴포넌트. 가로·세로 방향과 라벨 정렬 위치를 지정할 수 있다.
- 파일 1개
- 이어진 모듈: ui:components/WorkflowDefinitions/WorkflowBuilder, ui:components/DataAssets/AssetsSelectionModal, ui-core:components, ui-core:components/application/form-field

## ui-core:components/base/dropdown
드롭다운 메뉴 Dropdown 컴포넌트. DropdownSectionHeaderProps로 구역 제목을 두고 항목을 나열한다.
- 파일 1개
- 이어진 모듈: ui:components/Entity/EntityLineage, ui:components/OntologyExplorer, ui-core:components, ui-core:components/application/breadcrumbs

## ui-core:components/base/file-upload-trigger
파일 선택 창을 여는 FileTrigger 컴포넌트. 허용할 파일 mime 형식을 지정할 수 있다.
- 파일 1개
- 이어진 모듈: ui-core:components

## ui-core:components/base/form
react-hook-form 과 연결되는 폼 컴포넌트 모듈. Form, HookForm, FormField 와 필드 컨텍스트를 꺼내는 useFormFieldContext 를 제공한다.
- 파일 2개
- 이어진 모듈: ui-core:components/application/form-field, ui:components/DataQuality/AddDataQualityTest/components, ui-core:components, ui-core:stories

## ui-core:components/base/grid
12칸 격자 레이아웃을 만드는 Grid 와 GridItem 컴포넌트. 각 항목이 차지하는 칸 수와 간격을 props 로 받는다.
- 파일 1개
- 이어진 모듈: ui:components/DataQuality/DataQualityDashboard, ui-core:components, ui-core:stories, ui-core:utils

## ui-core:components/base/input
텍스트 입력 필드 모음. Input, InputBase, TextField, InputGroup, InputPrefix, Label, HintText, PasswordInput 컴포넌트를 담는다.
- 파일 5개
- 이어진 모듈: ui-core:components/base/select, ui:components/WorkflowDefinitions/WorkflowBuilder/forms, ui-core:utils, ui-core:components

## ui-core:components/base/progress-indicators
진행률 표시 컴포넌트 모음. 막대형 ProgressBar 와 원형 CircleProgressBar, ProgressBarCircle, ProgressBarHalfCircle 이 있다.
- 파일 3개
- 이어진 모듈: ui-core:components, ui-core:utils, ui-core:components/application/file-upload, ui-core:stories

## ui-core:components/base/radio-buttons
라디오 버튼 컴포넌트. RadioGroup 이 선택 상태를 컨텍스트로 공유하고 RadioButton, RadioButtonBase 가 개별 항목을 그린다.
- 파일 1개
- 이어진 모듈: ui-core:utils, ui-core:components, ui-core:components/application/app-navigation/base-components, ui-core:components/application/tree-select

## ui-core:components/base/select
선택 입력 컴포넌트 모음. Select, ComboBox, MultiSelectBase, NativeSelect, SelectItem 과 드롭다운을 띄우는 Popover 를 제공한다.
- 파일 6개
- 이어진 모듈: ui-core:utils, ui-core:components/base/input, ui-core:stories, ui-core:components

## ui-core:components/base/skeleton
로딩 자리 표시용 Skeleton 컴포넌트. SkeletonVariant 와 SkeletonAnimation 으로 모양과 애니메이션을 고른다.
- 파일 1개
- 이어진 모듈: ui:components/ServiceAgents/components, ui:components/ContextCenter/DocumentsView, ui-core:components, ui-core:utils

## ui-core:components/base/slider
값이나 범위를 드래그로 고르는 Slider 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:utils, ui-core:components, ui-core:components/application/form-field, ui-core:hooks

## ui-core:components/base/tags
태그 목록 컴포넌트. TagGroup, TagList, Tag, TagItem 으로 태그를 보여주고 선택하거나 닫을 수 있게 한다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/tags/base-components, ui-core:utils, ui-core:components, ui-core:components/base/avatar

## ui-core:components/base/tags/base-components
Tag 안에 쓰는 하위 부품. 선택용 TagCheckbox 와 삭제용 TagCloseX 를 제공한다.
- 파일 2개
- 이어진 모듈: ui-core:utils, ui-core:components, ui-core:components/base/tags, ui-core:components/base/select

## ui-core:components/base/textarea
여러 줄 텍스트 입력 컴포넌트. TextAreaBase 와 이를 감싼 TextArea 를 제공한다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/input, ui-core:stories, ui-core:utils, ui:components/WorkflowDefinitions/WorkflowBuilder/forms

## ui-core:components/base/time-picker
시간을 고르는 TimePicker 컴포넌트. react-aria 날짜 타입 대신 단순한 TimePickerValue 로 값을 주고받는다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/input, ui-core:components, ui-core:utils, ui:components/Domain/AddDomainForm

## ui-core:components/base/toggle
켜고 끄는 스위치 컴포넌트. ToggleBase 와 이를 감싼 Toggle 을 제공한다.
- 파일 1개
- 이어진 모듈: ui-core:utils, ui:components/OntologyExplorer, ui:pages/IntakeForms, ui:utils

## ui-core:components/base/tooltip
마우스를 올리면 설명을 띄우는 Tooltip 과 TooltipTrigger 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components/base/input, ui:components/DataAssets/DataAssetsHeader, ui:components/OntologyExplorer, ui:components/ServiceAgents/components

## ui-core:components/base/video-player
비디오 플레이어에 쓰는 아이콘 모듈. PlayIcon, PauseIcon 과 흐린 배경의 둥근 PlayButtonIcon 을 제공한다.
- 파일 2개
- 이어진 모듈: ui-core:components, ui-core:utils

## ui-core:components/common/document-title
페이지 제목(document title)을 설정하는 DocumentTitle 컴포넌트와 DocumentTitleProps 타입. HelmetProvider 아래에서 쓴다.
- 파일 2개
- 이어진 모듈: ui-core:components, ui-core:components/application/page-layout

## ui-core:components/foundations
기초 UI 요소. 글자 스타일을 정하는 Typography 컴포넌트와 작은 원 모양 Dot 아이콘을 제공한다.
- 파일 2개
- 이어진 모듈: ui:components/WorkflowDefinitions/WorkflowBuilder, ui:components/WorkflowDefinitions/WorkflowBuilder/forms, ui:components/ContextCenter/DocumentsView, ui:components/OntologyExplorer

## ui-core:components/foundations/featured-icon
강조용 아이콘 배경을 그리는 FeaturedIcon 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:stories, ui-core:utils, ui-core:components, ui-core:components/application/file-upload
