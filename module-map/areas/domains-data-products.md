# 영역: domains-data-products

도메인과 하위 도메인, 데이터 프로덕트의 목록, 상세, 생성 폼과 입출력 포트 화면을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/DataProduct
데이터 프로덕트 목록 페이지 DataProductListPage. DataProductListPageProps 로 목록 화면을 구성한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataProductListPage.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/atoms/navigation, ui:components/common/atoms/domain/ui, ui:utils, ui:components/DataProduct/hooks

## ui:components/DataProduct/hooks
데이터 프로덕트 생성 서랍 useDataProductCreateDrawer 훅(커버 이미지 업로드 포함)과 목록 데이터를 불러오는 useDataProductListingData 훅.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useDataProductCreateDrawer.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/DataProduct, ui:components/Domain/AddDomainForm, ui:constants

## ui:components/DataProducts/DataProductDomainWidget
데이터 프로덕트 상세에서 도메인을 보여 주고 바꾸는 DataProductDomainWidget.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataProductDomainWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/DomainLabel, ui:utils, schema:entity, schema:entity/domains

## ui:components/DataProducts/DataProductMetadataModal
데이터 프로덕트의 메타데이터를 수정하는 DataProductMetadataModal.
- 파일 3개
- 이어진 모듈: schema:entity/domains, ui-core:, ui-core:components/application/modals, ui-core:components/base/buttons

## ui:components/DataProducts/DataProductsContainer
엔티티에 연결된 데이터 프로덕트를 보여 주고 수정하는 DataProductsContainer.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataProductsContainer.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity, schema:entity/domains, ui-core:components/base/buttons

## ui:components/DataProducts/DataProductsDetailsPage
데이터 프로덕트 상세 화면. DataProductsDetailsPage 가 탭(DataProductTabs)별로 개요, 입출력 포트 등 데이터 프로덕트 정보를 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DataProductsDetailsPage.component.tsx, DataProductsDetailsPage.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:hooks, ui:enums

## ui:components/DataProducts/DataProductsPage
데이터 프로덕트 목록 페이지. DataProductsPage 컴포넌트가 데이터 프로덕트를 조회해 목록으로 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataProductsPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:enums, schema:entity/domains

## ui:components/DataProducts/DataProductsSelectList
데이터 프로덕트를 고르는 선택 목록 컴포넌트. DataProductsSelectList 와 V1 버전이 선택 옵션(DataProductSelectOption)과 ref 를 다룬다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataProductsSelectList.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/domains, schema:type, ui:components/common/EntitySelectableList

## ui:components/DataProducts/InputOutputPortsTab
데이터 프로덕트의 입력/출력 포트 탭. InputOutputPortsTab 이 포트 목록 보기와 계보(Lineage) 보기를 전환해 보여준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(InputOutputPortsTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, schema:entity/domains, ui:components/DataProducts/InputOutputPortsTab/PortsListView

## ui:components/DataProducts/InputOutputPortsTab/PortsLineageView
데이터 프로덕트 포트를 계보 그래프로 그리는 화면. PortsLineageView 와 DataProductNode, PortNode 노드 컴포넌트로 구성된다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DataProductNode.component.tsx, PortNode.component.tsx, PortsLineageView.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Entity/EntityLineage, ui-core:components/foundations, ui:components/SearchedData, ui:utils

## ui:components/DataProducts/InputOutputPortsTab/PortsListView
데이터 프로덕트의 입출력 포트를 목록으로 보여주는 PortsListView. PortsListViewRef 로 부모가 목록을 제어한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PortsListView.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/DataProducts/InputOutputPortsTab, ui:components/common/NextPrevious, schema:type

## ui:components/DataProducts/ODPSImportModal
ODPS 형식 데이터 프로덕트 정의를 가져오는 가져오기 모달. ODPSImportModal 이 파일을 받아 데이터 프로덕트를 만든다.
- 파일 3개
- 이어진 모듈: schema:entity/domains, ui-core:components/application/modals, ui-core:components/base/alert, ui-core:components/base/buttons

## ui:components/Domain
도메인 화면에서 쓰는 공통 타입. DomainTabs 는 도메인 상세 탭을, DomainFormType 은 도메인 폼 종류를 정의한다.
- 파일 1개
- 이어진 모듈: ui:components/Domain/AddDomainForm, ui:components/DataMarketplace/MarketplaceDataProductsWidget, ui:components/DataMarketplace/MarketplaceDomainsWidget, ui:components/DataProduct/hooks

## ui:components/Domain/AddDomainForm
도메인을 새로 만드는 폼. AddDomainForm 이 DOMAIN_FORM_DEFAULTS 와 transformDomainFormData 로 값을 만들고 확장 속성 입력 필드를 렌더링한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(AddDomainForm.component.tsx, AddDomainForm.interface.ts, AddDomainFormExtensionFields.tsx, AddDomainFormExtensionFields.utils.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/form-field, ui:constants, ui:enums

## ui:components/Domain/DomainDetailPage
도메인 상세 페이지의 진입 컴포넌트. DomainDetailPage 가 도메인 데이터를 불러와 DomainDetails 화면에 넘긴다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DomainDetailPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:enums, schema:entity/domains

## ui:components/Domain/DomainDetails
도메인 상세 화면 본체. DomainDetails 가 DomainDetailsProps 로 헤더, 탭, 소유자와 편집 동작을 구성한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DomainDetails.component.tsx, DomainDetails.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:rest

## ui:components/Domain/DomainExpertsWidget
도메인의 전문가(Experts)를 보여주고 수정하는 위젯. DomainExpertWidget 컴포넌트가 담당한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DomainExpertWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/domains, schema:tests, ui:components/AppRouter

## ui:components/Domain/DomainTabs/DataProductsTab
도메인 상세의 데이터 프로덕트 탭. DataProductsTab 이 도메인에 속한 데이터 프로덕트 목록을 보여주며 DataProductsTabRef 를 노출한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataProductsTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/NextPrevious, ui:constants

## ui:components/Domain/DomainTabs/DocumentationTab
도메인 또는 데이터 프로덕트 상세의 문서(Documentation) 탭. DocumentationTab 이 설명, 소유자, 전문가 등을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DocumentationTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/domains, ui:constants, ui:enums

## ui:components/Domain/DomainTypeSelectForm
도메인 유형을 선택하는 폼. DomainTypeSelectForm 이 DomainTypeSelectFormProps 로 유형을 골라 전달한다.
- 파일 2개
- 이어진 모듈: schema:api/domains, ui:components/Domain/DomainTypeWidget

## ui:components/Domain/DomainTypeWidget
도메인 유형(Domain Type)을 선택하거나 표시하는 폼 위젯. DomainTypeWidget 컴포넌트가 담당한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DomainTypeWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/domains, ui-core:components/base/box, ui:components/Customization/GenericProvider

## ui:components/Domain/DomainVersion
도메인의 버전 이력 비교 화면. DomainVersion 컴포넌트가 도메인 버전별 변경 내용을 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/domains, schema:type, ui:components/AppRouter

## ui:components/Domain/SubDomainsTable
도메인 아래 하위 도메인을 표로 보여주는 SubDomainsTable. SubDomainsTableProps 를 받아 목록을 표시한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SubDomainsTable.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/atoms/domain/ui, ui-core:components/application/pagination, ui-core:components/base/box, ui-core:components/base/card

## ui:components/Domain/SubDomainsTable/hooks
하위 도메인 목록 데이터를 불러오는 훅. useSubdomainListingData 가 하위 도메인 조회, 페이징, 검색 상태를 관리한다.
- 파일 1개
- 이어진 모듈: schema:entity/domains, ui:components/Domain/SubDomainsTable, ui:components/common/atoms/domain/compositions, ui:components/common/atoms/shared

## ui:components/DomainListing
도메인 목록 페이지. DomainListPage 가 도메인 목록을 보여주고 DomainListPageProps 로 설정을 받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DomainListPage.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/atoms/navigation, ui:components/common/atoms/domain/ui, ui:components/DomainListing/hooks, ui:constants

## ui:components/DomainListing/components
도메인 목록 화면의 부품. DomainTreeView 가 도메인 계층을 트리로 보여주고 DomainTypeChip 이 도메인 유형을 칩으로 표시한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DomainTreeView.tsx, DomainTypeChip.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui-core:components/base/badges, ui-core:components/foundations

## ui:components/DomainListing/hooks
도메인 목록의 훅 모음. useDomainListingData 가 목록을 조회하고 useDomainCreateDrawer 가 도메인 생성 드로어와 커버 이미지 업로드를 맡는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useDomainCreateDrawer.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Domain/AddDomainForm, ui:components/DomainListing, ui:hooks, ui:utils

## ui:pages/CustomizableDataProductPage
데이터 프로덕트 상세 페이지의 위젯 배치를 사용자화하는 CustomizableDataProductPage.
- 파일 1개
- 이어진 모듈: schema:system/ui, ui:pages/CustomizablePage, schema:entity/domains, ui:components/Customization/CustomizeTabWidget

## ui:pages/CustomizableDomainPage
도메인 상세 페이지의 위젯 배치를 사용자화하는 CustomizableDomainPage.
- 파일 1개
- 이어진 모듈: ui:utils, schema:system/ui, ui:constants, ui:pages/CustomizablePage
