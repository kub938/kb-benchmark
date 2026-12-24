# 영역: data-marketplace

데이터 마켓플레이스의 개요, 검색, 도메인과 데이터 프로덕트 목록 위젯을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/DataMarketplace/AnnouncementsWidgetV2
데이터 마켓플레이스의 공지 위젯. AnnouncementsWidgetV2 컴포넌트가 공지를 보여 준다.
- 파일 1개
- 이어진 모듈: ui:components/common/AnnouncementsWidget, ui:enums, ui:pages/CustomizablePage, ui:pages/DataMarketplacePage

## ui:components/DataMarketplace/MarketplaceDataProductsWidget
데이터 마켓플레이스에서 데이터 프로덕트 목록을 보여 주는 MarketplaceDataProductsWidget.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MarketplaceDataProductsWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:components/Domain/AddDomainForm, ui:enums

## ui:components/DataMarketplace/MarketplaceDomainsWidget
데이터 마켓플레이스에서 도메인 목록을 보여 주는 MarketplaceDomainsWidget.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MarketplaceDomainsWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:components/Domain/AddDomainForm, ui:enums

## ui:components/DataMarketplace/MarketplaceGreetingBanner
데이터 마켓플레이스 첫 화면의 인사말 배너 MarketplaceGreetingBanner.
- 파일 1개
- 이어진 모듈: ui-core:components/foundations, ui:hooks, ui:pages/CustomizableDataMarketplacePage, ui:pages/DataMarketplacePage

## ui:components/DataMarketplace/MarketplaceItemCard
데이터 마켓플레이스에서 도메인이나 데이터 프로덕트 항목을 카드로 그리는 MarketplaceItemCard.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MarketplaceItemCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/card, ui-core:components/foundations, ui:components/DataMarketplace/MarketplaceDataProductsWidget, ui:components/DataMarketplace/MarketplaceDomainsWidget

## ui:components/DataMarketplace/MarketplaceSearchBar
데이터 마켓플레이스의 검색 입력창 MarketplaceSearchBar.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MarketplaceSearchBar.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/DataMarketplace/MarketplaceSearchResults, ui:hooks, ui-core:components/base/input

## ui:components/DataMarketplace/MarketplaceSearchInput
데이터 마켓플레이스 검색 입력. MarketplaceSearchInput이 URL과 맞춰 둔 현재 검색어를 받아 입력창을 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MarketplaceSearchInput.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataMarketplace/MarketplaceSearchResults, ui:components/DataProduct, ui:components/DomainListing, ui:components/common/atoms/navigation

## ui:components/DataMarketplace/MarketplaceSearchResults
데이터 마켓플레이스 검색 결과. MarketplaceSearchResults와 useMarketplaceEntitySearch 훅이 NLQ 토글에 따라 도메인과 데이터 제품을 검색한다.
- 파일 2개
- 이어진 모듈: schema:entity/domains, ui:utils, ui:components/DataMarketplace/MarketplaceSearchBar, ui:components/DataMarketplace/MarketplaceSearchInput

## ui:components/governance/marketplace
Data Marketplace 사이드바 섹션 모듈. marketplaceModule 이 개요, 도메인, 데이터 제품 메뉴와 라우트를 등록한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(marketplace.module.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/AppRouter, ui:components/Settings/Applications/plugins, ui:components/governance/marketplace/MarketplaceDataProductsPage

## ui:components/governance/marketplace/AddNewMenu
마켓플레이스 개요 헤더의 Add New 분할 버튼. AddNewMenu 가 도메인 또는 데이터 제품 생성 드로어를 여는 메뉴를 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddNewMenu.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/dropdown, ui-core:icons, ui:components/DataProduct/hooks

## ui:components/governance/marketplace/MarketplaceDataProductsPage
마켓플레이스 데이터 제품 목록 라우트 페이지. MarketplaceDataProductsPage 가 데이터 제품 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MarketplaceDataProductsPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/DataProduct, ui:components/common/ListPageHeader, ui:components/governance/marketplace

## ui:components/governance/marketplace/MarketplaceDomainsPage
마켓플레이스 도메인 목록 라우트 페이지. MarketplaceDomainsPage 가 도메인 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MarketplaceDomainsPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/DomainListing, ui:components/common/ListPageHeader, ui:components/governance/marketplace

## ui:components/governance/marketplace/MarketplaceOverviewHeader
마켓플레이스 개요 페이지 헤더. MarketplaceOverviewHeader 가 제목과 Add New 메뉴 등 상단 영역을 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MarketplaceOverviewHeader.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/page-layout, ui-core:icons, ui:components/DataMarketplace/MarketplaceSearchInput, ui:components/common/HeaderBreadcrumb

## ui:components/governance/marketplace/MarketplaceOverviewPage
마켓플레이스 개요 라우트 페이지. MarketplaceOverviewPage 가 개요 헤더와 도메인, 데이터 제품 요약을 구성한다.
- 파일 1개
- 이어진 모듈: ui:components/governance/marketplace, ui:components/governance/marketplace/MarketplaceOverviewHeader, ui:hooks, ui:pages/DataMarketplacePage

## ui:pages/CustomizableDataMarketplacePage
데이터 마켓플레이스 페이지의 위젯 배치를 사용자화하는 CustomizableDataMarketplacePage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomizableDataMarketplacePage.tsx); 이름은 그대로
- 이어진 모듈: ui:pages/CustomizablePage, ui:utils/DataMarketplace, schema:system/ui, ui-core:icons

## ui:pages/DataMarketplacePage
데이터 마켓플레이스 페이지. DataMarketplacePage.component.tsx 가 마켓플레이스 목록 화면을 구성한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataMarketplacePage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils/CustomizePage, ui:enums, schema:system/ui, ui:components/AppRouter
