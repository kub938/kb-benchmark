# 영역: data-marketplace

데이터 마켓플레이스의 개요, 검색, 도메인과 데이터 프로덕트 목록 위젯을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/DataMarketplace/AnnouncementsWidgetV2
데이터 마켓플레이스의 공지 위젯 AnnouncementsWidgetV2 와 공지 한 건을 그리는 AnnouncementItemV2.
- 파일 2개
- 이어진 모듈: ui:utils, ui:rest, ui-core:components/foundations, ui:components/MyData/Widgets/AnnouncementsWidgetV1/AnnouncementCardV1

## ui:components/DataMarketplace/MarketplaceDataProductsWidget
데이터 마켓플레이스에서 데이터 프로덕트 목록을 보여 주는 MarketplaceDataProductsWidget.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/Domain/AddDomainForm, ui:enums, ui:rest

## ui:components/DataMarketplace/MarketplaceDomainsWidget
데이터 마켓플레이스에서 도메인 목록을 보여 주는 MarketplaceDomainsWidget.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/Domain/AddDomainForm, ui:enums, ui:rest

## ui:components/DataMarketplace/MarketplaceGreetingBanner
데이터 마켓플레이스 첫 화면의 인사말 배너 MarketplaceGreetingBanner.
- 파일 1개
- 이어진 모듈: ui-core:components/foundations, ui:hooks, ui:pages/CustomizableDataMarketplacePage, ui:pages/DataMarketplacePage

## ui:components/DataMarketplace/MarketplaceItemCard
데이터 마켓플레이스에서 도메인이나 데이터 프로덕트 항목을 카드로 그리는 MarketplaceItemCard.
- 파일 1개
- 이어진 모듈: ui-core:components/base/card, ui-core:components/foundations, ui:components/DataMarketplace/MarketplaceDataProductsWidget, ui:components/DataMarketplace/MarketplaceDomainsWidget

## ui:components/DataMarketplace/MarketplaceSearchBar
데이터 마켓플레이스의 검색 입력창 MarketplaceSearchBar.
- 파일 1개
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/domains, ui-core:components/base/input

## ui:pages/CustomizableDataMarketplacePage
데이터 마켓플레이스 페이지의 위젯 배치를 사용자화하는 CustomizableDataMarketplacePage.
- 파일 1개
- 이어진 모듈: ui:pages/CustomizablePage, ui:utils/DataMarketplace, schema:system/ui, ui:components/DataMarketplace/MarketplaceGreetingBanner

## ui:pages/DataMarketplacePage
데이터 마켓플레이스 페이지. DataMarketplacePage.component.tsx 가 마켓플레이스 목록 화면을 구성한다.
- 파일 1개
- 이어진 모듈: ui:enums, ui:utils/CustomizePage, schema:system/ui, ui:components/AppRouter
