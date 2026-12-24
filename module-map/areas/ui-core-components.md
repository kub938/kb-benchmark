# 영역: ui-core-components

코어 패키지의 버튼, 입력, 표 같은 기본 UI 컴포넌트 모음 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui-core:components
체크박스 아이콘 컴포넌트. CheckboxBlankIcon, CheckboxCheckedIcon, CheckboxIndeterminateIcon을 제공하며 index.ts에서 컴포넌트를 내보낸다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(index.ts); 이름은 그대로
- 이어진 모듈: ui-core:components/application/tag, ui-core:components/application/date-picker, ui-core:components/base/buttons, ui-core:components/base/select

## ui-core:components/application/accordion
접고 펼치는 Accordion UI 컴포넌트. Accordion, AccordionItem, AccordionHeader, AccordionPanel로 구성된다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(accordion.tsx); 새 이름: AccordionItemVariant
- 이어진 모듈: ui:components/observability/Alerts, ui-core:components, ui-core:icons, ui-core:stories

## ui-core:components/application/app-navigation
앱 내비게이션 항목 타입 정의. config.ts의 NavItemType, NavItemDividerType이 메뉴 항목과 구분선의 형태를 나타낸다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(config.ts); 이름은 그대로
- 이어진 모듈: ui-core:components, ui-core:components/application/app-navigation/base-components, ui:components/Sidebar, ui:constants

## ui-core:components/application/app-navigation/base-components
앱 내비게이션 기본 부품. NavItemBase, NavItemButton, NavList, NavAccountCard, MobileNavigationHeader가 사이드 메뉴와 모바일 헤더를 구성한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(mobile-header.tsx, nav-account-card.tsx, nav-item-button.tsx, nav-item.tsx, nav-list.tsx); 새 이름: NavItemVariant, NavItemSize
- 이어진 모듈: ui-core:components, ui-core:utils, ui-core:stories, ui-core:icons

## ui-core:components/application/breadcrumbs
경로를 보여 주는 Breadcrumbs 컴포넌트. 유형, 구분자, 크기와 BreadcrumbItemType 항목을 받아 렌더링한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(breadcrumbs.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/HeaderBreadcrumb, ui-core:components/application/page-header, ui-core:stories, ui:components/MyData/CustomizableComponents/CustomizablePageHeader

## ui-core:components/application/confirm-popover
UI 코어 컴포넌트의 확인 팝오버. ConfirmPopover 가 삭제 같은 동작 전에 확인을 받고 ConfirmPopoverAction 의 결과를 처리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(confirm-popover.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/access-control, ui:components/discovery/personal-space/Profile/tabs/bots, ui:components/discovery/personal-space/Profile/tabs/members, ui:components/discovery/personal-space/Profile/tabs/platform-settings

## ui-core:components/application/context-card
UI 코어 컴포넌트의 엔터티 ContextCard. 헤더, 설명, 필, 행, 상태를 담은 카드와 ContextHoverCard, 경로 축약과 숫자 및 시간 서식 유틸을 제공한다.
- 파일 4개
- 이어진 모듈: ui:utils/entity/hover-card, ui-core:components, ui-core:stories, ui:components/Entity/EntityHoverCardBody

## ui-core:components/application/credential-file-input
UI 코어 컴포넌트의 자격 증명 파일 입력. CredentialFileInput이 파일 크기와 UTF-8 텍스트를 검증하고 decodeCredentialText, readCredentialText로 내용을 읽는다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(credential-file-input.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components, ui-core:components/base/input, ui-core:components/application/file-upload, ui-core:utils

## ui-core:components/application/date-picker
날짜 선택 UI. DatePicker, DateRangePicker, Calendar, RangeCalendar, CalendarCell, DateInput, RangePresetButton으로 날짜와 기간 선택을 구성한다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(calendar.tsx, date-picker.tsx, date-range-picker.tsx, range-calendar.tsx); 새 이름: getDateRangePresets, DateRangePresetKey
- 이어진 모듈: ui-core:components, ui-core:components/base/buttons, ui-core:utils, ui-core:icons

## ui-core:components/application/empty-placeholder
빈 상태 안내 화면. EmptyPlaceholder가 variant에 따라 BlankEmptyPlaceholder, FeaturesEmptyPlaceholder를 고르고 EmptyPlaceholderShell이 공통 틀을 그린다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(blank-empty-placeholder.tsx, empty-placeholder-shell.tsx, empty-placeholder.tsx, features-empty-placeholder.tsx); 새 이름: EmptyPlaceholderSize
- 이어진 모듈: ui:components/common/EmptyPlaceholder, ui-core:components/base/box, ui-core:components/foundations, ui-core:utils

## ui-core:components/application/file-upload
파일 업로드 UI. FileUploadDropZone이 드래그 앤 드롭을 받고 FileListItemProgressBar가 진행률을 보이며 getReadableFileSize가 크기를 표시한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(file-upload.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/credential-file-input, ui-core:components/base/buttons, ui-core:components, ui-core:components/application/form-field/fields

## ui-core:components/application/filter-bar
목록 위에 필터와 동작 버튼을 배치하는 FilterBar 레이아웃 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(filter-bar.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components, ui-core:i18n, ui-core:icons, ui-core:stories

## ui-core:components/application/filter-select
UI 코어의 필터 선택 드롭다운(FilterSelect). 단일/다중 선택, 즉시 또는 확정 적용, 칩 형태 트리거 버튼, 검색창과 하단 푸터 컴포넌트를 제공한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(filter-select.shared.tsx, filter-select.tsx, filter-select.types.ts); 새 이름: selectedTriggerClassName
- 이어진 모듈: ui-core:utils, ui-core:components, ui-core:stories, ui-core:components/application/tree-select

## ui-core:components/application/form-field
폼 필드 렌더링과 필드 도움말. FormFields, renderFieldElement가 FieldTypes별 입력을 그리고 FieldDocProvider, FieldDocPanel이 포커스된 필드의 문서를 보여 준다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(field-doc-popover.tsx, form-field.tsx, form-field.types.ts, form-item-label.tsx, render-field-element.tsx); 새 이름: FieldDocPopoverVariant
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui:components/discovery/personal-space/Profile/tabs/access-control, ui:components/Domain/AddDomainForm

## ui-core:components/application/form-field/fields
폼 전용 필드 입력 컴포넌트. ColorPickerField, CoverImageUploadField, IconPickerField가 색상, 커버 이미지, 아이콘 선택을 처리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(color-picker-field.tsx, cover-image-upload-field.tsx, icon-picker-field.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, ui-core:colors, ui-core:components/base/buttons, ui-core:utils

## ui-core:components/application/hover-card
마우스를 올리면 부가 정보를 띄우는 HoverCard 컴포넌트. UI 코어에서 호버 팝업의 위치와 표시를 담당한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(hover-card.tsx); 새 이름: HOVER_CARD_CLOSE_DELAY
- 이어진 모듈: ui-core:components, ui-core:components/application/context-card, ui-core:components/base/avatar, ui-core:stories

## ui-core:components/application/modals
UI 코어의 모달 컴포넌트. Modal, ModalOverlay, Dialog, DialogTrigger와 제목·푸터·삭제 확인을 갖춘 SimpleModal을 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(modal.tsx, simple-modal.tsx); 새 이름: DialogDividers
- 이어진 모듈: ui-core:stories, ui-core:components, ui-core:components/base/buttons, ui:components/Settings/Team/TeamDetails

## ui-core:components/application/owner
UI 코어 컴포넌트의 소유자(Owner) 표시. Owner 컴포넌트와 OwnerChip, OwnerAvatarStack, OwnerInheritedBadge 가 소유자 목록과 상속 표시를 그리고 owner-renderer 가 앱 전역 렌더러와 링크를 등록한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(owner-avatar-stack.tsx, owner-chip.tsx, owner-utils.ts, owner.tsx, owner.types.ts); 새 이름: OwnerAvatarVariant, getSubtleOwnerAvatarProps, OwnerInteractivity
- 이어진 모듈: ui-core:components/base/avatar, ui-core:components, ui-core:, ui-core:icons

## ui-core:components/application/page-header
PageHeader 컴포넌트. 브레드크럼 줄 위에 제목, 동작 버튼, 하단 탭 영역을 배치하며 PageHeaderTab, PageHeaderVariant 타입이 있다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(page-header.tsx, page-header.types.ts); 새 이름: PageHeaderDensity
- 이어진 모듈: ui-core:components/application/breadcrumbs, ui-core:components/base/input, ui-core:components, ui-core:components/application/page-layout

## ui-core:components/application/page-layout
PageLayout 컴포넌트. 헤더, 패널, 콘텐츠 영역을 배치하고 content·page 스크롤 모드와 PanelSize 크기를 지원한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(page-layout.tsx, page-layout.types.ts); 이름은 그대로
- 이어진 모듈: ui-core:stories, ui:components/observability/Alerts, ui:pages/ContextCenterPage/ContextCenterAIContextPage, ui:pages/governance/ai-registry

## ui-core:components/application/pagination
UI 코어 컴포넌트의 페이지네이션. Pagination 기본 요소와 점, 선 표시, 카드형과 버튼 그룹형 변형, DEFAULT_PAGE_SIZE 상수를 제공한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(pagination.tsx); 이름은 그대로
- 이어진 모듈: ui-core:stories, ui-core:components, ui:components/discovery/personal-space/Profile/tabs/members, ui-core:utils

## ui-core:components/application/popover
Popover와 PopoverTrigger 컴포넌트. 트리거 요소를 눌렀을 때 내용을 띄워 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(popover.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/knowledge-graph, ui:components/discovery/personal-space/Profile/tabs/access-control, ui:components/discovery/personal-space/Profile/tabs/members, ui:utils

## ui-core:components/application/progress-steps
단계 진행을 표시하는 ProgressSteps 컴포넌트. 단계 상태, 유형, 가로·세로 방향, 크기, 라벨 위치를 지원한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(progress-steps.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components, ui-core:components/foundations/featured-icon, ui-core:icons, ui-core:stories

## ui-core:components/application/scroll-shadow
UI 코어 컴포넌트의 ScrollShadow. 가로로 스크롤되는 영역의 양끝에 가려진 내용이 있음을 그림자로 보여 준다.
- 파일 1개
- 이어진 모듈: ui-core:components, ui-core:components/application/table, ui-core:hooks, ui-core:utils

## ui-core:components/application/slideout-menus
화면 옆에서 밀려 나오는 슬라이드아웃 메뉴. slideout-menu.tsx의 ModalOverlay, Modal, Dialog로 구성한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(slideout-menu.tsx); 새 이름: SlideoutMenuVariant
- 이어진 모듈: ui:components/common/atoms/drawer, ui-core:components/base/buttons, ui:components/WorkflowDefinitions/WorkflowBuilder, ui:pages/TagsPage

## ui-core:components/application/stat-card
UI 코어 컴포넌트의 StatCard. 값, 증감 추세(상승, 하락, 보합)를 보여 주는 KPI 통계 카드를 제공한다.
- 파일 1개
- 이어진 모듈: ui-core:stories, ui-core:components, ui-core:components/base/badges, ui-core:components/base/box

## ui-core:components/application/table
테이블 행마다 붙는 동작 메뉴 TableRowActionsDropdown을 제공하는 table 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(table.tsx); 새 이름: TableCardVariant, MUTED_TABLE_SURFACE_CLASSES
- 이어진 모듈: ui-core:stories, ui-core:utils, ui:components/common/Table, ui-core:components

## ui-core:components/application/tabs
탭 UI 컴포넌트. Tabs, TabList, Tab, TabPanel로 탭 전환 화면을 구성한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(tabs.tsx); 새 이름: TabItemState, useTabItemState
- 이어진 모듈: ui-core:components/base/badges, ui-core:utils, ui:components/OntologyExplorer, ui:components/common/CustomPropertyTable/CustomPropertiesWidget

## ui-core:components/application/tag
엔티티 태그 칩 컴포넌트. ClassificationTag, GlossaryTag, DomainTag, DataProductTag, MetricTag, AutoClassificationTag와 크기·색상 상수를 제공한다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(auto-classification-tag.tsx, classification-tag.tsx, data-product-tag.tsx, domain-tag.tsx, glossary-tag.tsx, metric-tag.tsx 외 1개); 이름은 그대로
- 이어진 모듈: ui-core:stories, ui-core:components, ui-core:icons, ui-core:utils

## ui-core:components/application/toast
토스트 알림. toast-store의 showToast, toast가 toastQueue에 메시지를 넣고 ToastProvider가 위치에 맞춰 Toast를 렌더링한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(toast-provider.tsx, toast.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components, ui-core:stories, ui-core:utils, ui:utils

## ui-core:components/application/tree
트리 UI 컴포넌트 Tree. 항목 확장 버튼, 더 불러오기 항목, 헤더, 섹션과 드래그로 항목을 옮기는 TreeItemMoveEvent를 다룬다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(tree.tsx); 새 이름: TreeDragButtonProps
- 이어진 모듈: ui-core:components/application/tree-select, ui-core:components, ui-core:i18n, ui-core:icons

## ui-core:components/application/tree-select
트리 선택 컴포넌트 TreeSelect. useTreeSelectData, useTreeSelectSearch, useTreeSelectSelection 훅이 비동기 데이터 로드, 검색, 선택 상태를 관리한다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(tree-select-node.tsx, tree-select.tsx, tree-select.types.ts, use-tree-select-data.ts, use-tree-select-search.ts, use-tree-select-selection.ts); 새 이름: TreeSelectEmptyItemContent, TreeSelectLoadMoreItemContent, DROPDOWN_CHROME_WIDTH, useDropdownPlacement, TreeSelectTriggerVariant, TreeSelectCommitMode, TreeSelectTriggerRenderProps, DescendantSelection, getNodeSelectionState, hasExclusiveChildren
- 이어진 모듈: ui:components/Settings/Team/TeamsSelectable, ui:components/common/DomainSelect, ui:components/common/GlossaryTermPicker, ui-core:components/base/buttons

## ui-core:components/application/user
UI 코어 컴포넌트의 사용자 표시. UserAvatar 가 이니셜 아바타를, UserAvatarStack 이 겹친 아바타 목록을, UserBadge 가 이름 배지를 그린다.
- 파일 3개
- 이어진 모듈: ui-core:components, ui-core:stories, ui-core:utils, ui:components/governance/glossary/GlossaryReview

## ui-core:components/base/alert
알림 메시지 Alert 컴포넌트. AlertVariant에 따라 정보, 경고, 오류 등의 스타일로 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(alert.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, ui:components/ExploreV1, ui:components/OntologyExplorer, ui:components/Settings/Services/ServiceConfig

## ui-core:components/base/autocomplete
자동완성 입력 컴포넌트. AutocompleteBase가 입력과 목록을 관리하고 AutocompleteItem이 각 선택지를 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(autocomplete-item.tsx, autocomplete.tsx); 새 이름: AutocompleteCheckedKeysContext
- 이어진 모듈: ui-core:utils, ui-core:components/base/select, ui-core:components, ui-core:components/base/avatar

## ui-core:components/base/avatar
아바타 기본 컴포넌트. Avatar, AvatarGroup, AvatarStack, AvatarLabelGroup, AvatarProfilePhoto와 이름 이니셜·색상을 정하는 getInitials 유틸이 있다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(avatar-group.tsx, avatar-profile-photo.tsx, avatar.tsx, utils.ts); 이름은 그대로
- 이어진 모듈: ui-core:components/application/owner, ui-core:stories, ui-core:components, ui-core:utils

## ui-core:components/base/avatar/base-components
아바타 부속 요소. AvatarAddButton, AvatarCompanyIcon, AvatarOnlineIndicator, VerifiedTick이 추가 버튼, 회사 아이콘, 온라인 표시, 인증 표시를 그린다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(avatar-add-button.tsx); 이름은 그대로
- 이어진 모듈: ui-core:utils, ui-core:components/base/avatar, ui-core:components, ui-core:components/base/tooltip

## ui-core:components/base/badges
배지 컴포넌트. Badge, BadgeWithDot, BadgeWithIcon, BadgeWithFlag, BadgeWithImage, BadgeWithButton과 BadgeGroup이 색상과 크기별로 상태 표시를 한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(badge-groups.tsx, badge-types.ts, badges.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/InboxPage/components, ui:utils, ui-core:stories, ui:pages/governance/ai-registry

## ui-core:components/base/box
레이아웃용 Box 컴포넌트. Direction, GapValues 속성으로 flex 방향과 간격을 지정해 자식을 배치한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(box.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui:components/discovery/personal-space/InboxPage/components, ui:components/discovery/personal-space/Profile/tabs/members, ui:components/discovery/personal-space/Profile/tabs/access-control

## ui-core:components/base/button-group
관련 버튼을 한 줄로 묶는 ButtonGroup과 ButtonGroupItem 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(button-group.tsx); 이름은 그대로
- 이어진 모듈: ui-core:utils, ui-core:components, ui-core:components/application/pagination, ui-core:stories

## ui-core:components/base/buttons
버튼 컴포넌트. Button, ButtonUtility, CloseButton, SocialButton과 소셜 로고, 앱 스토어(GooglePlay, AppStore) 버튼을 제공한다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(button-utility.tsx, button.tsx, close-button.tsx); 새 이름: ButtonLoadingIcon
- 이어진 모듈: ui-core:stories, ui:components/discovery/personal-space/Profile/tabs/members, ui:components/OntologyExplorer, ui:components/discovery/personal-space/Profile/tabs/access-control

## ui-core:components/base/card
카드 컴포넌트 Card. CardSize에 따른 스타일과 CardHeader, CardContent, CardFooter 속성을 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(card.tsx); 이름은 그대로
- 이어진 모듈: ui:components/OntologyExplorer, ui:components/WorkflowDefinitions/WorkflowBuilder, ui:components/DataInsight, ui:components/discovery/personal-space/Profile/tabs/access-control

## ui-core:components/base/checkbox
체크박스 컴포넌트. CheckboxBase와 Checkbox가 선택, 미선택, 부분 선택 상태를 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(checkbox.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/tree-select, ui-core:utils, ui:components/WorkflowDefinitions/WorkflowBuilder/forms, ui-core:components

## ui-core:components/base/divider
구분선 Divider 컴포넌트. 가로·세로 방향과 라벨 정렬 위치를 지정할 수 있다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(divider.tsx); 새 이름: DividerColor
- 이어진 모듈: ui:components/platform/ai-shell/GlobalSearch, ui:components/WorkflowDefinitions/WorkflowBuilder, ui:utils, ui:components/OntologyExplorer

## ui-core:components/base/dropdown
드롭다운 메뉴 Dropdown 컴포넌트. DropdownSectionHeaderProps로 구역 제목을 두고 항목을 나열한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(dropdown.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/InboxPage/components, ui-core:stories, ui:components/Entity/EntityLineage, ui:components/Explore

## ui-core:components/base/file-upload-trigger
파일 선택 창을 여는 FileTrigger 컴포넌트. 허용할 파일 mime 형식을 지정할 수 있다.
- 파일 1개
- 이어진 모듈: ui-core:components, ui:components/governance/ai-registry

## ui-core:components/base/form
react-hook-form 과 연결되는 폼 컴포넌트 모듈. Form, HookForm, FormField 와 필드 컨텍스트를 꺼내는 useFormFieldContext 를 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(hook-form.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui-core:components/application/form-field, ui:components/DataQuality/AddDataQualityTest/components, ui:components/discovery/personal-space/Profile/tabs/access-control

## ui-core:components/base/grid
12칸 격자 레이아웃을 만드는 Grid 와 GridItem 컴포넌트. 각 항목이 차지하는 칸 수와 간격을 props 로 받는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(grid.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataInsight, ui:utils, ui:components/discovery/personal-space/Profile/tabs/applications, ui-core:stories

## ui-core:components/base/input
코어 컴포넌트의 입력 요소. Input, InputGroup, NumberInput, PasswordInput, Label, HintText 컴포넌트를 제공한다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(input.tsx, password-input.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/select, ui:components/WorkflowDefinitions/WorkflowBuilder/forms, ui-core:stories, ui-core:utils

## ui-core:components/base/progress-indicators
진행률 표시 컴포넌트. ProgressBar, 원형·반원형 진행 표시(ProgressBarCircle), CircleProgressBar, 실행 이력을 막대로 보여 주는 RunHistoryBar를 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(progress-circles.tsx, progress-indicators.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components, ui-core:stories, ui-core:utils, ui:components/DataInsight

## ui-core:components/base/radio-buttons
라디오 버튼 컴포넌트. RadioGroup 이 선택 상태를 컨텍스트로 공유하고 RadioButton, RadioButtonBase 가 개별 항목을 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(radio-buttons.tsx); 이름은 그대로
- 이어진 모듈: ui-core:stories, ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui-core:utils, ui:components/common/DeleteWidget

## ui-core:components/base/select
UI 코어의 선택 컴포넌트. Select, ComboBox, MultiSelect, TagSelect, SelectListBox, NativeSelect, Popover 와 Tab 키 포커스 옵션 처리 forgetFocusedOptionOnTab 을 담는다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(combobox.tsx, popover.tsx, select-item.tsx, select-list-box.tsx, select.tsx, tag-select.tsx); 새 이름: SelectLoadingState
- 이어진 모듈: ui-core:utils, ui-core:components/base/input, ui-core:stories, ui-core:components

## ui-core:components/base/skeleton
로딩 중 자리표시용 Skeleton, SkeletonParagraph 컴포넌트. 모양(variant)과 애니메이션을 지정할 수 있다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(skeleton-paragraph.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataInsight, ui:components/discovery/personal-space/InboxPage/components, ui:components/discovery/personal-space/Profile/tabs/applications, ui:components/observability/Alerts

## ui-core:components/base/slider
값이나 범위를 드래그로 고르는 Slider 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(slider.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/platform-settings/search, ui-core:utils, ui-core:components, ui-core:components/application/form-field

## ui-core:components/base/sparkline
UI 코어 컴포넌트의 Sparkline. 오래된 값부터 나열한 점들로 추세선을 작게 그리고 tone 에 따라 색을 바꾼다.
- 파일 1개
- 이어진 모듈: ui-core:colors, ui-core:components, ui-core:stories

## ui-core:components/base/tags
태그 목록 컴포넌트. TagGroup, TagList, Tag, TagItem 으로 태그를 보여주고 선택하거나 닫을 수 있게 한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(tags.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/tags/base-components, ui-core:utils, ui-core:components, ui-core:components/base/avatar

## ui-core:components/base/tags/base-components
Tag 안에 쓰는 하위 부품. 선택용 TagCheckbox 와 삭제용 TagCloseX 를 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(tag-checkbox.tsx, tag-close-x.tsx); 이름은 그대로
- 이어진 모듈: ui-core:utils, ui-core:components, ui-core:components/base/tags, ui-core:components/base/select

## ui-core:components/base/textarea
여러 줄 텍스트 입력 컴포넌트. TextAreaBase 와 이를 감싼 TextArea 를 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(textarea.tsx); 새 이름: TextAreaAutoSize
- 이어진 모듈: ui-core:stories, ui-core:components/base/input, ui-core:utils, ui:components/WorkflowDefinitions/WorkflowBuilder/forms

## ui-core:components/base/time-picker
시간을 고르는 TimePicker 컴포넌트. react-aria 날짜 타입 대신 단순한 TimePickerValue 로 값을 주고받는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(time-picker.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/input, ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers, ui-core:components, ui-core:icons

## ui-core:components/base/toggle
켜고 끄는 스위치 컴포넌트. ToggleBase 와 이를 감싼 Toggle 을 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(toggle.tsx); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/platform-settings/search, ui:components/WorkflowDefinitions/WorkflowBuilder/forms, ui:components/discovery/personal-space/Profile/tabs/members, ui:components/discovery/personal-space/Profile/tabs/notification

## ui-core:components/base/tooltip
마우스를 올리면 설명을 띄우는 Tooltip 과 TooltipTrigger 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(tooltip.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/platform/ai-shell/Sidebar, ui:components/integration/ConnectionsPage, ui-core:components/base/buttons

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
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(dot-icon.tsx, typography.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui:components/discovery/knowledge-graph, ui:components/discovery/personal-space/InboxPage/components

## ui-core:components/foundations/featured-icon
강조용 아이콘 배경을 그리는 FeaturedIcon 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(featured-icon.tsx); 이름은 그대로
- 이어진 모듈: ui-core:stories, ui:components/MyData/Widgets/Common/TopicWidget, ui-core:utils, ui:components/DataAssets/DataAssetsHeader

## ui-core:components/foundations/icon
아이콘 이름 또는 이미지 URL을 그리는 Icon 컴포넌트. ICON_MAP, isImageUrl, getTagImageSrc 로 이미지 로딩 스켈레톤과 대체 아이콘을 처리한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(icon.constants.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icon, ui-core:components, ui-core:components/application/form-field/fields
