# 영역: ui-pages

라우트에 연결되는 페이지 컴포넌트 모음 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:pages/AddCustomMetricPage
테이블이나 컬럼에 사용자 정의 프로파일러 지표(커스텀 메트릭)를 추가하는 AddCustomMetricPage.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/common/TitleBreadcrumb, ui:enums, ui:rest

## ui:pages/AddGlossary
용어집(Glossary)을 새로 만드는 AddGlossaryPage 화면과 폼.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddGlossaryPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:api/data, schema:entity/policies, ui:components/AppRouter/GlossaryRouter

## ui:pages/AddNotificationPage
알림(Notification Alert)을 새로 만들거나 수정하는 AddNotificationPage 와 로딩 상태 인터페이스.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AddNotificationPage.interface.ts, AddNotificationPage.tsx); 없어진 이름: AddAlertPageLoadingState
- 이어진 모듈: ui:utils, ui:constants, schema:events, ui:context/PermissionProvider

## ui:pages/ColumnBulkOperations
여러 테이블에 걸친 컬럼을 한꺼번에 조회하고 태그나 용어집을 일괄 수정하는 ColumnBulkOperations 화면.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ColumnBulkOperations.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/AppRouter, ui:components/common/HeaderBreadcrumb, ui-core:components/application/page-layout, ui:components/PageLayoutV1

## ui:pages/ColumnBulkOperations/ColumnGrid
컬럼 일괄 편집 그리드 ColumnGrid. 필터, 행 데이터, 페이지 상태를 정의하는 ColumnGridProps, ColumnGridRowData 타입을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ColumnGrid.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:api/data, schema:type

## ui:pages/ColumnBulkOperations/ColumnGrid/components
컬럼 일괄 작업 그리드의 행 컴포넌트 ColumnGridRow 와 ColumnGridTableRow. 컬럼 ID 별 셀 슬롯을 표로 배치한다.
- 파일 2개
- 이어진 모듈: ui:pages/ColumnBulkOperations/ColumnGrid, ui-core:, ui:components/common/Loader

## ui:pages/ColumnBulkOperations/ColumnGrid/constants
컬럼 그리드의 상수와 필터 정의. COLUMN_GRID_FILTERS, 재조회 제한값, 필터 값을 드롭다운 옵션으로 바꾸는 convertFilterValuesToOptions.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ColumnGrid.constants.ts); 이름은 그대로
- 이어진 모듈: ui:pages/ColumnBulkOperations/ColumnGrid/hooks, ui:components/Explore, ui:components/SearchDropdown, ui:enums

## ui:pages/ColumnBulkOperations/ColumnGrid/hooks
컬럼 그리드의 필터 상태(useColumnGridFilters)와 목록 데이터 조회, 커서 페이징(useColumnGridListingData)을 맡는 훅.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(useColumnGridFilters.tsx, useColumnGridListingData.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:utils, ui:pages/ColumnBulkOperations/ColumnGrid, ui:components/Explore

## ui:pages/OntologyExplorerPage
온톨로지 탐색 페이지 OntologyExplorerPage. 용어집 선택, 권한, 모드 탭, 하위 모드 구성을 utils 함수로 처리한다.
- 파일 3개
- 이어진 모듈: ui:components/OntologyExplorer, schema:entity/data, ui:components/OntologyExplorer/hooks, ui:enums

## ui:pages/TourPage
제품 둘러보기 투어 화면 TourPage.component. 샘플 데이터로 안내 단계를 보여 주며 탐색 화면을 안내한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TourPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:enums, ui:utils, ui:components/AppRouter
