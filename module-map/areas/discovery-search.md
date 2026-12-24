# 영역: discovery-search

탐색(Explore) 화면, 검색 필터와 요약 패널, 검색 설정, 지식 그래프 훅을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/Explore
탐색(Explore) 화면의 고급 검색 모달, 빠른 필터 드롭다운, 정렬 드롭다운과 ExplorePage 관련 타입(ExploreProps 등)을 담당한다.
- 파일 7개
- 이어진 모듈: schema:entity/data, ui:utils, schema:entity/services, ui:components/SearchDropdown

## ui:components/Explore/AdvanceSearchProvider
탐색 화면의 고급 검색 쿼리 빌더 상태를 제공하는 AdvanceSearchProvider 컨텍스트와 useAdvanceSearch 훅.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/Explore, ui:components/WorkflowDefinitions/WorkflowBuilder/forms, ui:components/AppRouter

## ui:components/Explore/AppliedFilterText
탐색 화면에서 적용된 검색 필터를 텍스트로 표시하는 AppliedFilterText 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations, ui:components/ExploreV1

## ui:components/Explore/EntitySummaryPanel
탐색 화면에서 검색 결과를 선택하면 오른쪽에 뜨는 EntitySummaryPanel. 엔티티 종류별 요약 컴포넌트를 선택해 그린다.
- 파일 2개
- 이어진 모듈: ui:rest, ui:utils, schema:entity, schema:settings

## ui:components/Explore/EntitySummaryPanel/APIEndpointSummary
엔티티 요약 패널에서 API 엔드포인트의 요청·응답 스키마 등을 보여주는 APIEndpointSummary 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Explore/EntitySummaryPanel/SummaryList, ui:enums, ui:utils, schema:entity/data

## ui:components/Explore/EntitySummaryPanel/ColumnSummaryList
엔티티 요약 패널에서 테이블 컬럼 목록을 보여주는 ColumnSummaryList 컴포넌트.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:enums, ui:rest, ui:utils

## ui:components/Explore/EntitySummaryPanel/CommonEntitySummaryInfo
엔티티 요약 패널 상단에 소유자, 도메인, 티어 등 공통 정보를 보여주는 CommonEntitySummaryInfo 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/KnowledgeCenter/KnowledgePageSummary, ui:constants

## ui:components/Explore/EntitySummaryPanel/CustomPropertiesSection
엔티티 요약 패널에서 엔티티 타입별 커스텀 속성 값을 보여주는 CustomPropertiesSection 컴포넌트.
- 파일 3개
- 이어진 모듈: schema:entity, ui:enums, ui:components/Database/ColumnDetailPanel, ui:components/Explore

## ui:components/Explore/EntitySummaryPanel/DataProductSummary
엔티티 요약 패널에서 데이터 프로덕트의 정보를 보여주는 DataProductSummary 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/domains, ui:components/SearchedData, ui:components/common/DomainLabel

## ui:components/Explore/EntitySummaryPanel/DataQualityTab
엔티티 요약 패널의 데이터 품질 탭. 테스트 케이스 상태와 인시던트 개수를 필터링해 카드로 보여주는 DataQualityTab.
- 파일 2개
- 이어진 모듈: ui:utils, schema:tests, ui:components/common/StatusBadge, ui:enums

## ui:components/Explore/EntitySummaryPanel/DomainSummary
엔티티 요약 패널에서 도메인의 정보를 보여주는 DomainSummary 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/domains, ui:components/SearchedData, ui:components/common/OwnerLabel

## ui:components/Explore/EntitySummaryPanel/GlossaryTermSummary
엔티티 요약 패널에서 용어집 용어의 정의, 관련 용어 등을 보여주는 GlossaryTermSummary 컴포넌트.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:components/Explore/EntitySummaryPanel/SummaryList, ui:enums, ui:utils

## ui:components/Explore/EntitySummaryPanel/LineageTab
엔티티 요약 패널의 리니지 탭. 업스트림과 다운스트림 엔티티를 목록으로 보여주는 LineageTabContent 컴포넌트.
- 파일 4개
- 이어진 모듈: ui:utils, ui:enums, schema:entity, ui-core:components/base/tooltip

## ui:components/Explore/EntitySummaryPanel/SummaryList
엔티티 요약 패널에서 항목 목록(컬럼, 태스크 등)을 그리는 SummaryList 컴포넌트와 HighlightedTagLabel 등 타입.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:utils, ui:components/Explore/EntitySummaryPanel/APIEndpointSummary, ui:components/Explore/EntitySummaryPanel/GlossaryTermSummary

## ui:components/Explore/EntitySummaryPanel/SummaryList/SummaryListItems
SummaryList 의 개별 항목을 그리는 SummaryListItems 컴포넌트. 이름, 설명, 태그를 한 줄 항목으로 표시한다.
- 파일 2개
- 이어진 모듈: ui:components/Explore/EntitySummaryPanel/SummaryList, ui:utils, ui:components/Tag/TagsViewer, ui:components/common/Badge

## ui:components/Explore/EntitySummaryPanel/TagsSummary
엔티티 요약 패널에서 태그와 용어집 용어를 보여주는 TagsSummary 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/classification, schema:type, ui:components/Explore

## ui:components/Explore/ExploreQueryFilterChips
탐색 화면에서 적용된 쿼리 필터를 칩으로 보여주고 제거할 수 있게 하는 ExploreQueryFilterChips 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, ui-core:components/base/buttons, ui-core:components/foundations, ui:components/Explore

## ui:components/Explore/ExploreTree
탐색 화면 왼쪽의 데이터 자산 트리 ExploreTree. 집계 검색 결과로 서비스, 데이터베이스 노드를 만들고 getExploreTreeAggregationResponse 를 쓴다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:enums, ui:components/Explore, ui:rest

## ui:components/ExploreV1
탐색 화면 본체 ExploreV1 컴포넌트와 검색 인덱스가 없을 때 띄우는 IndexNotFoundBanner. 트리, 필터, 결과 목록을 배치한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:enums, ui:components/Explore, ui:constants

## ui:components/ExploreV1/ExploreSearchCard
탐색 결과의 개별 항목 카드 ExploreSearchCard. 엔티티 정보와 검색 점수 설명(Elasticsearch explanation)을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:rest/queries, ui:components/SearchedData, schema:entity/data

## ui:components/GlobalSearchBar
상단의 전역 검색창 GlobalSearchBar. 입력어로 엔티티를 검색해 추천 목록을 보이고 탐색 화면으로 이동시킨다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/AppBar, ui:hooks, ui:components/NavBar

## ui:components/SearchDropdown
항목을 검색하고 여러 개 고르는 SearchDropdown 컴포넌트. SearchDropdownProps 와 SearchDropdownOption 타입을 둔다.
- 파일 2개
- 이어진 모듈: ui:components/Explore, ui:utils, ui:components/DataQuality/AddTestCaseList, ui:components/Database/TableQueries

## ui:components/SearchIndexVersion
검색 인덱스 버전 비교 화면 SearchIndexVersion 컴포넌트. props 타입은 SearchIndexVersionProps.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:constants

## ui:components/SearchSettings/EntitySeachSettings
검색 설정에서 엔티티별 검색 설정을 보여주고 편집하는 EntitySearchSettings 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/common/TitleBreadcrumb, ui:constants, ui:hooks

## ui:components/SearchSettings/FieldConfiguration
검색 설정에서 필드 하나의 가중치 등 설정을 편집하는 FieldConfiguration 컴포넌트. props 는 FieldConfigurationProps.
- 파일 2개
- 이어진 모듈: schema:configuration, ui:components/SearchSettings/EntitySeachSettings, ui:pages/SearchSettingsPage

## ui:components/SearchSettings/FieldValueBoostList
검색 설정에서 필드 값 부스트 규칙 목록을 보여주는 FieldValueBoostList 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:configuration, ui:components/SearchSettings/EntitySeachSettings, ui:constants, ui:pages/SearchSettingsPage

## ui:components/SearchSettings/FieldValueBoostModal
검색 설정에서 필드 값 부스트를 추가하거나 수정하는 FieldValueBoostModal 모달.
- 파일 1개
- 이어진 모듈: schema:configuration, ui:components/SearchSettings/EntitySeachSettings, ui:pages/SearchSettingsPage, ui:utils

## ui:components/SearchSettings/GlobalSettingsItem
검색 설정 화면의 전역 설정 항목 GlobalSettingsItem 컴포넌트. 타입은 GlobalSettingItem.
- 파일 1개
- 이어진 모듈: ui:components/common/InlineEdit, ui:pages/SearchSettingsPage

## ui:components/SearchSettings/SearchPreview
검색 설정을 바꾼 결과를 미리 검색해 보여주는 SearchPreview 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/common/NextPrevious, ui:constants, ui:enums, ui:utils

## ui:components/SearchSettings/TermBoost
검색 설정에서 용어 부스트 하나를 편집하는 TermBoost 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:configuration, ui:components/SearchSettings/TermBoostList, ui:components/common/AsyncSelect

## ui:components/SearchSettings/TermBoostList
검색 설정에서 용어 부스트 목록을 보여주는 TermBoostList 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:configuration, ui:components/SearchSettings/EntitySeachSettings, ui:components/SearchSettings/TermBoost, ui:pages/SearchSettingsPage

## ui:components/SearchedData
검색 결과 목록을 그리는 SearchedData 컴포넌트. SourceType 과 SearchedDataProps 타입을 둔다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/ExploreV1/ExploreSearchCard, ui:components/DataProducts/InputOutputPortsTab/PortsLineageView, ui:components/Explore

## ui:context/GlobalSearchProvider/GlobalSearchSuggestions
전역 검색 추천 결과의 엔티티별 소스 타입(TableSource, DashboardSource, GlossarySource 등)을 정의한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/AppBar, ui:interface

## ui:pages/ExplorePage
탐색(Explore) 페이지. ExplorePageV1.component.tsx 가 검색 결과와 탭을 보여주고, ExplorePage.interface.ts 가 ES 쿼리 필터 타입을 정의한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/Explore, ui:enums, ui:components/DataAssets/AssetsSelectionModal

## ui:pages/SearchSettingsPage
검색 설정 화면 SearchSettingsPage. 엔티티별 검색 필드와 가중치 설정을 불러와 수정하고 저장하며 상태 타입은 searchSettings.interface 에 있다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, schema:configuration, ui:components/common/TitleBreadcrumb
