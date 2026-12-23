# 영역: lineage

Lineage, column lineage, OpenLineage.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 1개 (폴더 전체 142개): LineageRepository.java
- 이어진 모듈: schema:entity/data, schema:type, schema:api/lineage, service:search

## service:lineage
리니지 노드 ID 를 전체 엔티티 객체로 한꺼번에 채우는 LineageHydrator. 엔티티 유형별로 묶어 조회하고 hydrateAndAuthorize 에서 VIEW_BASIC 권한이 있는 것만 남긴다.
- 파일 1개
- 이어진 모듈: schema:api/lineage, schema:entity/policies/accessControl, schema:type, common/src/main/java/org/openmetadata/common/utils

## service:openlineage
OpenLineage 이벤트를 리니지로 바꾸는 모듈. OpenLineageMapper 가 실행 이벤트를 매핑하고, EntityResolver 가 테이블·파이프라인을 찾고, DatasetNameNormalizer 가 데이터셋 이름을 정규화한다.
- 파일 3개
- 이어진 모듈: schema:api/lineage/openlineage, schema:type, common/src/main/java/org/openmetadata/common/utils, schema:entity/data

## service:resources/lineage
리니지 REST API. LineageResource 가 리니지 조회·검색·품질 리니지·내보내기를 처리하고 OpenLineageResource 가 OpenLineage 이벤트를 받아 리니지로 변환한다.
- 파일 2개
- 이어진 모듈: schema:api/lineage, service:security/policyevaluator, schema:type, service:csv

## service:search
검색 계층의 공통 모듈. SearchRepository 와 SearchClient 인터페이스, 인덱스 재생성(DefaultRecreateHandler), 재색인 재시도 큐, 필터 파서, 랭킹 도우미, 컬럼 집계를 담는다.
- 이 영역의 파일 1개 (폴더 전체 51개): LineagePathPreserver.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(EntityBuilderConstant.java, SearchSourceBuilderFactory.java); 이름은 그대로
- 이어진 모듈: schema:api/lineage, service:search/elasticsearch, service:search/lineage, service:search/opensearch

## service:search/lineage
검색 기반 계보 그래프 계산. AbstractLineageGraphBuilder 와 그래프 크기별 전략(Small, Medium, Large, Streaming), Guava 캐시, 도메인 가지치기(LineageDomainFilter)를 담는다.
- 파일 18개
- 이어진 모듈: schema:api/lineage, service:search/elasticsearch, service:search/opensearch, service:search

## service:util
서버 공통 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, JsonPatchUtils, DescriptionSanitizer, 고아 데이터 정리, CSV 가져오기·내보내기 메시지 모델을 담는다.
- 이 영역의 파일 2개 (폴더 전체 85개): LineageGraphExplorer.java, LineageUtil.java
- 이어진 모듈: schema:type, service:jdbi3, service:, schema:api/lineage

## ui:components/Entity/EntityLineage
엔티티 리니지 그래프 화면의 핵심 부품. CustomNodeV1 노드, 캔버스 엣지 렌더러, 컨트롤, 시간 필터, 설정 모달, 노드 검색 제안을 가진다.
- 파일 13개
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, ui:context/LineageProvider

## ui:components/Entity/EntityLineage/AppPipelineModel
리니지 엣지에 파이프라인을 연결하는 모달. AddPipeLineModal 이 엣지에 붙일 파이프라인을 선택해 추가한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, schema:entity, ui:components/common/ErrorWithPlaceholder

## ui:components/Entity/EntityLineage/EntitySuggestionOption
리니지 노드 검색 결과의 한 항목 표시. EntitySuggestionOption 이 EntitySuggestionOptionProps 로 엔티티 제안 옵션을 그린다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity, ui:components/SearchedData, ui:constants

## ui:components/Entity/EntityLineage/LineageControlButtons
리니지 화면의 줌과 보기 제어 버튼 모음. LineageControlButtons 컴포넌트가 담당한다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/button-group, ui-core:components/base/dropdown, ui-core:components/base/tooltip, ui:components/Lineage

## ui:components/Entity/EntityLineage/LineageLayers
리니지 화면의 레이어 선택 컨트롤. LineageLayers 가 LineageLayersProps 로 컬럼 레벨, 도메인 등 표시 레이어 전환을 제공한다.
- 파일 2개
- 이어진 모듈: ui:enums, schema:entity/data, schema:settings, ui-core:components/application/popover

## ui:components/Entity/EntityLineage/LineageSearchSelect
리니지 그래프 안에서 노드를 검색해 선택하는 컴포넌트. LineageSearchSelect 가 담당한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:context/LineageProvider, schema:entity/data, ui:components/Entity/EntityLineage

## ui:components/Entity/EntityLineage/LoadMoreNode
리니지 그래프에서 숨겨진 노드를 더 불러오는 LoadMoreNode 컴포넌트. 노드 목록 끝에 '더 보기' 형태로 표시된다.
- 파일 1개
- 이어진 모듈: ui:utils

## ui:components/Entity/EntityLineage/NodeChildren
리니지 노드 안의 컬럼 목록을 보여주는 NodeChildren 과 VirtualColumnList. 컬럼을 가상 스크롤로 그리고 EntityChildren 타입을 정의한다.
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Entity/EntityLineage, ui:constants

## ui:components/Entity/EntityLineage/TestSuiteSummaryWidget
리니지 노드에서 테스트 스위트의 데이터 품질 테스트 결과를 요약해 보여주는 TestSuiteSummaryWidget 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Entity/EntityLineage, schema:tests

## ui:components/Lineage
리니지 그래프를 React Flow 로 그리는 Lineage 컴포넌트. 리니지 응답과 노드·엣지 타입(Lineage.interface), 로딩용 LineageSkeleton, 노드 제거 버튼을 포함한다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/data, ui:context/LineageProvider, ui:components/Entity/EntityLineage

## ui:components/Lineage/Edges/CanvasLayerWrapper
리니지 엣지를 캔버스 레이어에 그리는 CanvasLayerWrapper 컴포넌트를 담는다.
- 파일 1개
- 이어진 모듈: ui:components/Entity/EntityLineage, ui:components/Lineage

## ui:components/Lineage/EntityLineageTab
엔티티 상세 페이지의 리니지 탭을 구성하는 EntityLineageTab 컴포넌트를 담는다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/DriveService/Directory, ui:components/DriveService/File, ui:components/DriveService/Spreadsheet

## ui:components/LineageTable
리니지를 표 형태로 보여 주는 LineageTable. useLineageTableState 로 영향 수준(EImpactLevel), 페이징, 노드 데이터 상태를 관리한다.
- 파일 3개
- 이어진 모듈: ui:utils, schema:api/lineage, ui:components/Lineage, ui:constants

## ui:pages/LineageConfigPage
리니지 설정 페이지. LineageConfigPage.tsx 가 리니지 조회 깊이 같은 리니지 설정을 보여주고 저장한다.
- 파일 1개
- 이어진 모듈: ui:constants, ui:components/common/TitleBreadcrumb, ui:utils, schema:configuration

## ui:pages/PlatformLineage
플랫폼 리니지 페이지. PlatformLineage.tsx 가 서비스 단위 전체 리니지 그래프를 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:components/Entity/EntityLineage, ui:context/LineageProvider

## ui:utils
UI 전반에서 쓰는 공용 유틸 모음. 고급 검색(AdvancedSearchUtils), 엔티티 상세·리니지·피드·거버넌스, 에이전트 진행률, 인증(AuthProvider.util), 블록 에디터, 도메인, 글로서리 도우미 함수와 ClassBase 를 담는다.
- 이 영역의 파일 1개 (폴더 전체 310개): EntityLineageUtils.tsx
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(ClassificationUtils.tsx, DataProductUtils.tsx, DomainUtils.tsx, IconUtils.tsx, StringUtils.ts); 없어진 이름: renderIcon
- 이어진 모듈: ui:constants, ui:components/Entity/EntityLineage, ui:components/Entity/EntityLineage/LoadMoreNode, ui:components/Lineage
