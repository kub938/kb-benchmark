# 영역: discovery-search

탐색(Explore) 화면, 검색 필터와 요약 패널, 검색 설정, 지식 그래프 훅을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/Explore
Explore 페이지의 고급 검색 모달, 빠른 필터(ExploreQuickFilters), 정렬 드롭다운(SortingDropDown)과 ExploreProps 등 탐색 화면 타입을 둔다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ExplorePage.interface.ts, ExploreQuickFilters.tsx, SortingDropDown.tsx); 새 이름: ExploreTabItem
- 이어진 모듈: schema:entity/data, ui:utils, schema:entity/services, ui:enums

## ui:components/Explore/AdvanceSearchProvider
탐색 화면의 고급 검색 쿼리 빌더 상태를 제공하는 AdvanceSearchProvider 컨텍스트와 useAdvanceSearch 훅.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AdvanceSearchProvider.component.tsx, AdvanceSearchProvider.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/WorkflowDefinitions/WorkflowBuilder/forms, ui:components/Explore, ui:utils/queryBuilder

## ui:components/Explore/AppliedFilterText
탐색 화면에서 적용된 검색 필터를 텍스트로 표시하는 AppliedFilterText 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppliedFilterText.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/Explore/EntitySummaryPanel
탐색 화면에서 검색 결과를 선택하면 오른쪽에 뜨는 EntitySummaryPanel. 엔티티 종류별 요약 컴포넌트를 선택해 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntitySummaryPanel.component.tsx); 이름은 그대로
- 이어진 모듈: ui:rest, ui:utils, schema:entity, schema:settings

## ui:components/Explore/EntitySummaryPanel/APIEndpointSummary
엔티티 요약 패널에서 API 엔드포인트의 요청·응답 스키마 등을 보여주는 APIEndpointSummary 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(APIEndpointSummary.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Explore/EntitySummaryPanel/SummaryList, ui:enums, ui:utils, schema:entity/data

## ui:components/Explore/EntitySummaryPanel/ColumnSummaryList
엔티티 요약 패널에서 테이블 컬럼 목록을 보여주는 ColumnSummaryList 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ColumnsSummaryList.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:enums, ui:rest, ui:utils

## ui:components/Explore/EntitySummaryPanel/CommonEntitySummaryInfo
엔티티 요약 패널 상단에 소유자, 도메인, 티어 등 공통 정보를 보여주는 CommonEntitySummaryInfo 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CommonEntitySummaryInfo.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/grid, ui-core:components/foundations, ui:components/KnowledgeCenter/KnowledgePageSummary

## ui:components/Explore/EntitySummaryPanel/CustomPropertiesSection
엔티티 요약 패널에서 엔티티 타입별 커스텀 속성 값을 보여주는 CustomPropertiesSection 컴포넌트.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CustomPropertiesSection.interface.ts, CustomPropertiesSection.tsx); 없어진 이름: EntityDetails
- 이어진 모듈: schema:entity, ui:components/common/EmptyPlaceholder, ui-core:components/base/box, ui-core:components/base/input

## ui:components/Explore/EntitySummaryPanel/DataProductSummary
엔티티 요약 패널에서 데이터 프로덕트의 정보를 보여주는 DataProductSummary 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataProductSummary.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/domains, ui-core:components/application/owner, ui-core:components/base/grid

## ui:components/Explore/EntitySummaryPanel/DataQualityTab
엔티티 요약 패널의 데이터 품질 탭. 테스트 케이스 상태와 인시던트 개수를 필터링해 카드로 보여주는 DataQualityTab.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DataQualityTab.interface.ts, DataQualityTab.tsx); 없어진 이름: MockTabItem
- 이어진 모듈: ui:utils, schema:tests, ui:components/common/EmptyPlaceholder, ui:components/common/StatusBadge

## ui:components/Explore/EntitySummaryPanel/DomainSummary
엔티티 요약 패널에서 도메인의 정보를 보여주는 DomainSummary 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DomainSummary.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/domains, ui-core:components/application/owner, ui-core:components/base/divider

## ui:components/Explore/EntitySummaryPanel/GlossaryTermSummary
엔티티 요약 패널에서 용어집 용어의 정의, 관련 용어 등을 보여주는 GlossaryTermSummary 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryTermSummary.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:components/Explore/EntitySummaryPanel/SummaryList, ui:enums, ui:utils

## ui:components/Explore/EntitySummaryPanel/LineageTab
엔티티 요약 패널의 리니지 탭. 업스트림과 다운스트림 엔티티를 목록으로 보여주는 LineageTabContent 컴포넌트.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(LineageTabContent.interface.ts, LineageTabContent.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity, ui-core:components/application/owner, ui-core:components/application/tabs

## ui:components/Explore/EntitySummaryPanel/SummaryList
엔티티 요약 패널에서 항목 목록(컬럼, 태스크 등)을 그리는 SummaryList 컴포넌트와 HighlightedTagLabel 등 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SummaryList.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:utils, ui:components/Explore/EntitySummaryPanel/APIEndpointSummary, ui:components/Explore/EntitySummaryPanel/GlossaryTermSummary

## ui:components/Explore/EntitySummaryPanel/SummaryList/SummaryListItems
SummaryList 의 개별 항목을 그리는 SummaryListItems 컴포넌트. 이름, 설명, 태그를 한 줄 항목으로 표시한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SummaryListItems.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Explore/EntitySummaryPanel/SummaryList, ui-core:components/base/box, ui-core:components/base/grid

## ui:components/Explore/EntitySummaryPanel/TagsSummary
엔티티 요약 패널에서 태그와 용어집 용어를 보여주는 TagsSummary 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TagsSummary.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/classification, schema:type, ui-core:components/base/box

## ui:components/Explore/ExploreQueryFilterChips
탐색 화면에서 적용된 쿼리 필터를 칩으로 보여주고 제거할 수 있게 하는 ExploreQueryFilterChips 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ExploreQueryFilterChips.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/badges, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/Explore/ExploreTree
탐색 화면 왼쪽의 데이터 자산 트리 ExploreTree. 집계 검색 결과로 서비스, 데이터베이스 노드를 만들고 getExploreTreeAggregationResponse 를 쓴다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ExploreTree.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/Explore, ui:constants

## ui:components/ExploreV1
탐색 화면 본체 ExploreV1 컴포넌트와 검색 인덱스가 없을 때 띄우는 IndexNotFoundBanner. 트리, 필터, 결과 목록을 배치한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ExploreV1.component.tsx, IndexNotFoundBanner.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:enums, ui:components/Explore

## ui:components/ExploreV1/ExploreSearchCard
탐색 결과의 개별 항목 카드 ExploreSearchCard. 엔티티 정보와 검색 점수 설명(Elasticsearch explanation)을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ExploreSearchCard.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:rest/queries, ui:components/SearchedData, schema:entity/data

## ui:components/GlobalSearchBar
상단의 전역 검색창 GlobalSearchBar. 입력어로 엔티티를 검색해 추천 목록을 보이고 탐색 화면으로 이동시킨다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlobalSearchBar.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/AppBar, ui:hooks, ui-core:

## ui:components/SearchDropdown
검색 드롭다운 컴포넌트의 SearchDropdownProps 타입을 정의한다.
- 파일 1개
- 이어진 모듈: ui:components/DataQuality/AddTestCaseList, ui:components/DataInsight/DataInsightProvider, ui:components/Database/TableQueries, ui:utils

## ui:components/SearchIndexVersion
검색 인덱스 버전 비교 화면 SearchIndexVersion 컴포넌트. props 타입은 SearchIndexVersionProps.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SearchIndexVersion.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/TabsLabel

## ui:components/SearchSettings/EntitySeachSettings
검색 설정에서 엔티티별 검색 설정을 보여주고 편집하는 EntitySearchSettings 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntitySearchSettings.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/TitleBreadcrumb, ui:constants, ui:hooks

## ui:components/SearchSettings/FieldConfiguration
검색 설정에서 필드 하나의 가중치 등 설정을 편집하는 FieldConfiguration 컴포넌트. props 는 FieldConfigurationProps.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FieldConfiguration.tsx); 이름은 그대로
- 이어진 모듈: schema:configuration, ui-core:, ui-core:components/application/accordion, ui-core:components/base/badges

## ui:components/SearchSettings/FieldValueBoostList
검색 설정에서 필드 값 부스트 규칙 목록을 보여주는 FieldValueBoostList 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FieldValueBoostList.tsx); 이름은 그대로
- 이어진 모듈: schema:configuration, ui-core:components/base/buttons, ui-core:components/foundations, ui:components/SearchSettings/EntitySeachSettings

## ui:components/SearchSettings/GlobalSettingsItem
검색 설정 화면의 전역 설정 항목 GlobalSettingsItem 컴포넌트. 타입은 GlobalSettingItem.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlobalSettingsItem.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/input, ui-core:components/foundations, ui:components/common/InlineEdit

## ui:components/SearchSettings/SearchPreview
검색 설정을 바꾼 결과를 미리 검색해 보여주는 SearchPreview 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SearchPreview.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/NextPrevious, ui:constants, ui:utils, schema:api/search

## ui:components/SearchSettings/TermBoostList
검색 설정에서 용어 부스트 목록을 보여주는 TermBoostList 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TermBoostList.tsx); 이름은 그대로
- 이어진 모듈: schema:configuration, ui:components/SearchSettings/EntitySeachSettings, ui:components/discovery/personal-space/Profile/tabs/platform-settings/search, ui:pages/SearchSettingsPage

## ui:components/SearchedData
검색 결과 목록을 그리는 SearchedData 컴포넌트. SourceType 과 SearchedDataProps 타입을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(SearchedData.interface.ts, SearchedData.tsx); 없어진 이름: SourceType
- 이어진 모듈: ui:utils, ui:components/ExploreV1/ExploreSearchCard, ui:interface, ui:components/DataProducts/InputOutputPortsTab/PortsLineageView

## ui:components/SearchedData/SearchEmptyState
검색 결과가 없을 때 보여 주는 SearchEmptyState 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/common/EmptyPlaceholder, ui:constants, ui:hooks, ui-core:components/base/box

## ui:components/discovery/explore
AI 사이드바의 데이터 탐색 진입점인 Explore 앱 모듈. exploreModule 이 탐색 메뉴와 라우트를 등록한다.
- 파일 1개
- 이어진 모듈: ui:components/platform/ai-shell, ui:constants, ui:utils

## ui:components/discovery/explore/ExploreHeader
Explore 화면 상단의 검색과 빠른 필터. ExploreSearchInput, ExploreQuickFilters(QUICK_FILTERS, buildQuickFilterQuery), 검색 결과 카드 ExploreSearchCard 를 둔다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ExploreSearchCard.tsx, ExploreSearchInput.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/box, ui:utils, ui:enums, ui:constants

## ui:context/GlobalSearchProvider/GlobalSearchSuggestions
전역 검색 추천 결과의 엔티티별 소스 타입(TableSource, DashboardSource, GlossarySource 등)을 정의한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/AppBar, ui:interface

## ui:hooks/discovery/context-center
컨텍스트 센터의 메모리 충돌 검토를 조회하는 훅 useMemoryConflictReviews. 관리자에게는 전체, 그 외에는 본인과 팀에 배정된 열린 검토를 돌려준다.
- 파일 1개
- 이어진 모듈: schema:api/tasks, schema:entity/tasks, ui:pages/ContextCenterPage/ContextCenterMemoriesPage, ui:rest

## ui:hooks/discovery/knowledge-graph
지식 그래프 캔버스를 G6 로 그리는 훅. useKnowledgeGraphCanvas, 데이터·컬럼·온톨로지 조회 훅, 선택·확대·링 상태와 KnowledgeGraphNode 를 둔다.
- 파일 12개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(useCanvasResize.ts, useKnowledgeGraphCanvas.ts, useKnowledgeGraphData.ts, useKnowledgeGraphExplorer.ts, useKnowledgeGraphOntology.ts); 없어진 이름: useKnowledgeGraphConceptDetails
- 이어진 모듈: ui:utils/discovery/knowledge-graph, ui:interface/discovery, ui:components/discovery/knowledge-graph, ui:rest

## ui:hooks/discovery/personal-space
개인 공간(프로필) 화면용 훅. useUserProfile 이 사용자를 불러와 패치하고, 사용자 커스텀 속성 편집(useCustomPropertyEditor)과 접근 권한, 이름 표시를 다룬다.
- 파일 4개
- 이어진 모듈: ui:components/discovery/personal-space/Profile/components, ui:utils, ui:components/discovery/personal-space/Profile/customProperties, ui:enums

## ui:pages/ExplorePage
탐색(Explore) 페이지. ExplorePageV1.component.tsx 가 검색 결과와 탭을 보여주고, ExplorePage.interface.ts 가 ES 쿼리 필터 타입을 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ExplorePage.interface.ts, ExplorePageV1.component.tsx); 없어진 이름: FieldValue, EsTermQuery, EsTermsQuery, EsExistsQuery, EsWildCard, EsBoolQuery, QueryFieldInterface, QueryFilterInterface
- 이어진 모듈: ui:utils, ui:components/AppRouter, ui:enums, ui:hooks

## ui:pages/SearchSettingsPage
검색 설정 화면 SearchSettingsPage. 엔티티별 검색 필드와 가중치 설정을 불러와 수정하고 저장하며 상태 타입은 searchSettings.interface 에 있다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(SearchSettingsPage.tsx, searchSettings.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, schema:configuration, ui:components/common/TitleBreadcrumb
