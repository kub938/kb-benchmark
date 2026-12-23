# 영역: lineage

Lineage, column lineage, OpenLineage.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
jdbi3 저장소 계층. EntityRepository 와 테이블·대시보드·용어집·태그·KPI 등 엔티티별 Repository, CollectionDAO, ListFilter 가 DB 저장과 조회, 필드 채우기를 맡는다.
- 이 영역의 파일 1개 (폴더 전체 201개): LineageRepository.java
- 이어진 모듈: schema:type, schema:api/lineage, service:util, service:search

## service:lineage
리니지 장면(scene) 조회와 권한 처리. LineageSceneResolver 가 검색 인덱스에서 자산·필드·엣지를 모아 그래프를 만들고 LineagePermissionFilter 가 볼 수 없는 노드를 제거한다.
- 파일 16개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(LineageHydrator.java, LineagePermissionFilter.java, LineageSceneHierarchy.java); 없어진 이름: visibleIds, addVisibleFromBucket, tagHydrator, repositoryOrNull, loadForAuthorization, authorizeQuietly, lazyContext, bucketByType
- 이어진 모듈: schema:api/lineage, common/src/main/java/org/openmetadata/common/utils, service:search, schema:type

## service:openlineage
OpenLineage 이벤트 수집. OpenLineageMapper 가 이벤트를 계보 간선으로 바꾸고 OpenLineageEntityResolver 가 데이터셋을 테이블·토픽에 연결하며 EntityCreator 가 없는 테이블을 만든다.
- 파일 10개
- 이어진 모듈: schema:api/lineage/openlineage, schema:type, common/src/main/java/org/openmetadata/common/utils, service:jdbi3

## service:resources/lineage
리니지 REST API. LineageResource 가 리니지 조회·검색·품질 리니지·내보내기를 처리하고 OpenLineageResource 가 OpenLineage 이벤트를 받아 리니지로 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(LineageResource.java, OpenLineageResource.java); 새 이름: authorizeLineageSceneFocus, authorizeLineageRoot, namedLineageRoot, authorizeLineageRootView, getLineageScene, authorizeCreate, addLineageEdges, httpStatus
- 이어진 모듈: schema:api/lineage, service:security/policyevaluator, service:openlineage, schema:type

## service:search
검색 계층의 공통 인터페이스와 유틸. SearchRepository, SearchClient, 컬럼 집계(ColumnAggregator), 쿼리 필터 파서, 색인 재생성(DefaultRecreateHandler), 매핑 버전 추적, 재시도 큐를 둔다.
- 이 영역의 파일 2개 (폴더 전체 64개): ColumnLineageReconciler.java, LineagePathPreserver.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(EntityManagementClient.java, IndexMappingVersionTracker.java, SearchClient.java, SearchEntityTypeCounts.java, SearchRankingHelper.java, SearchRepository.java); 새 이름: updateReferenceCopies, forEachNestedTagList, renameNestedTagsScript, relabelReferenceCopies, putOrRemove, referenceCopyTargets, globalAliasAndIndexesOutsideIt
- 이어진 모듈: service:search/elasticsearch, service:search/opensearch, schema:api/lineage, service:search/lineage

## service:search/lineage
검색 기반 계보 그래프 빌더. LineageStrategySelector 가 그래프 크기별 Small·Medium·Large·StreamingGraphStrategy 를 고르고 LineageDomainFilter 와 Guava 캐시가 결과를 다듬는다.
- 파일 19개
- 이어진 모듈: schema:api/lineage, service:search/elasticsearch, service:search/opensearch, service:search

## service:util
서버 공용 유틸. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, DescriptionSanitizer, ChildFieldResolver, FlowableCleanup, OutboundUrlPolicy, ODCSConverter 등이 있다.
- 이 영역의 파일 2개 (폴더 전체 93개): LineageGraphExplorer.java, LineageUtil.java
- 이어진 모듈: schema:type, service:jdbi3, service:, service:search/elasticsearch

## ui:components/Entity/EntityLineage
엔티티 리니지 캔버스 화면. CustomNodeV1 노드, CanvasEdgeRenderer 엣지, LineageConfigModal 깊이 설정, LineageTimeFilter 시간 필터, NodeSuggestions 와 컨트롤을 담당한다.
- 파일 12개
- 이어진 모듈: ui:utils, ui-core:icons, ui:constants, ui:hooks

## ui:components/Entity/EntityLineage/AppPipelineModel
리니지 엣지에 파이프라인을 연결하는 모달. AddPipeLineModal 이 엣지에 붙일 파이프라인을 선택해 추가한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddPipeLineModal.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/EmptyPlaceholder, ui:enums, schema:entity

## ui:components/Entity/EntityLineage/LineageControlButtons
리니지 화면의 줌과 보기 제어 버튼 모음. LineageControlButtons 컴포넌트가 담당한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LineageControlButtons.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/card, ui-core:components/base/divider

## ui:components/Entity/EntityLineage/LineageLayers
리니지 화면의 레이어 선택 컨트롤. LineageLayers 가 LineageLayersProps 로 컬럼 레벨, 도메인 등 표시 레이어 전환을 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(LineageLayers.interface.ts, LineageLayers.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:api/lineage, ui:enums, schema:entity/data

## ui:components/Entity/EntityLineage/LineageSearchSelect
리니지 화면의 노드 검색 선택 컴포넌트. LineageSearchSelect 가 입력어에 맞는 옵션을 고르고 getVisibleOptions 가 보일 옵션을 정한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, ui-core:, ui-core:components/base/box

## ui:components/Entity/EntityLineage/LoadMoreNode
리니지 그래프에서 숨겨진 노드를 더 불러오는 LoadMoreNode 컴포넌트. 노드 목록 끝에 '더 보기' 형태로 표시된다.
- 파일 1개
- 이어진 모듈: ui:utils

## ui:components/Entity/EntityLineage/NodeChildren
리니지 노드 안의 컬럼 목록을 보여주는 NodeChildren 과 VirtualColumnList. 컬럼을 가상 스크롤로 그리고 EntityChildren 타입을 정의한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(NodeChildren.component.tsx, NodeChildren.interface.ts, VirtualColumnList.component.tsx); 없어진 이름: EntityChildrenItem, EntityChildren, Flatten
- 이어진 모듈: ui-core:icons, ui:components/Entity/EntityLineage, ui:interface, ui:utils

## ui:components/Entity/EntityLineage/TestSuiteSummaryWidget
리니지 노드에서 테스트 스위트의 데이터 품질 테스트 결과를 요약해 보여주는 TestSuiteSummaryWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestSuiteSummaryWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Entity/EntityLineage, schema:tests, ui-core:components/base/skeleton

## ui:components/Lineage
리니지 그래프를 React Flow 로 그리는 Lineage 컴포넌트. 리니지 응답과 노드·엣지 타입(Lineage.interface), 로딩용 LineageSkeleton, 노드 제거 버튼을 포함한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(Lineage.component.tsx, Lineage.interface.ts, LineageNodeRemoveButton.tsx, LineageSkeleton.component.tsx); 없어진 이름: EntityLineageResponse, EdgeFromToData, EdgeDetails, NodeData, LineageData, LineageNodeType
- 이어진 모듈: ui:components/Lineage/LineageMap, ui:components/LineageTable, ui:utils, ui:components/Lineage/EntityLineageCanvas

## ui:components/Lineage/AddLineagePopover
리니지에서 엣지를 추가하거나 컬럼 연결을 편집하는 팝오버. AddLineagePopover 와 getCanvasColumnAssets 가 연결할 수 있는 노드를 정한다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:enums, ui:interface, schema:api/lineage

## ui:components/Lineage/Edges/CanvasLayerWrapper
리니지 엣지를 캔버스 레이어에 그리는 CanvasLayerWrapper 컴포넌트를 담는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CanvasLayerWrapper.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Entity/EntityLineage, ui:components/Lineage/EntityLineageCanvas, ui:components/Lineage/LineageMap

## ui:components/Lineage/EntityLineageCanvas
자산 리니지 탭(EntityLineageCanvas). Lineage 프로바이더가 getLineageDataByFQN 으로 읽은 리니지 그래프를 캔버스 엣지 레이어로 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityLineageCanvas.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Lineage, ui:components/Lineage/AddLineagePopover, ui:constants

## ui:components/Lineage/EntityLineageTab
엔티티 상세 페이지의 리니지 탭을 구성하는 EntityLineageTab 컴포넌트를 담는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityLineageTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/DriveService/Directory, ui:components/DriveService/File, ui:components/DriveService/Spreadsheet

## ui:components/Lineage/Lineage
리니지 화면의 메인 컴포넌트 Lineage 와, 리니지 편집 핸들러를 하위로 전달하는 LineageHandlersContext, useLineageHandlers 훅을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(Lineage.tsx, LineageHandlersContext.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:api/lineage, ui:constants, ui:hooks

## ui:components/Lineage/LineageColumnMenu
리니지 컬럼 우클릭 메뉴(LineageColumnMenu). 컬럼에서 쓸 수 있는 리니지 동작을 보여 준다.
- 파일 2개
- 이어진 모듈: schema:api/lineage, ui-core:icons, ui-core:components/base/dropdown, ui:components/Entity/EntityLineage

## ui:components/Lineage/LineageMap
리니지 맵(LineageMap) 화면. 장면 캐시 키, 경로 강조(buildLineagePathHighlightIndex), 편집용 엣지 변환(toFlowEdge, buildConnectPayload), LineageSceneCache 를 다룬다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(LineageMap.component.tsx, LineageMap.utils.ts, LineageMapEdit.utils.ts); 새 이름: getDrilledRootBreadcrumb, isContainerSceneNode, getSceneNodeTypeSubtitle, getSceneNodeCount, LINEAGE_MAP_RAIL_STOPS, LineageMapEmptyState, getLineageMapEmptyState, getRailStop, getRailStopLabelKey, isSceneNodeDrillable, isSceneNodeDrillableWithChildren, getRailDrillFallbackNode 외 12개; 없어진 이름: getSceneNodeCountSubtitle, hasSceneEntityConnection, isRemovableSceneNode, buildConnectPayload
- 이어진 모듈: schema:api/lineage, ui-core:icons, ui:components/Lineage, ui:interface

## ui:components/Lineage/LineageNodeDeleteModal
리니지 노드 삭제 확인 모달(LineageNodeDeleteModal).
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LineageNodeDeleteModal.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/base/buttons, ui-core:components/foundations, ui-core:components/foundations/featured-icon

## ui:components/Lineage/LineageNodeMenu
리니지 노드 메뉴(LineageNodeMenu). 노드에서 쓸 수 있는 리니지 동작을 보여 준다.
- 파일 2개
- 이어진 모듈: ui-core:icons, schema:api/lineage, ui-core:components/base/dropdown, ui:components/Entity/EntityLineage

## ui:components/Lineage/LineageOverlays
리니지 위에 겹쳐 보이는 오버레이 UI. LineageOverlays 가 선택된 엣지 정보(SelectedEdgeInfo)와 관련 핸들러를 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LineageOverlays.tsx); 이름은 그대로
- 이어진 모듈: ui:interface, schema:api/lineage, schema:type, ui-core:components/application/modals

## ui:components/LineageTable
리니지를 표 형태로 보여 주는 LineageTable 화면. 영향 수준(EImpactLevel)별 행과 설명 셀, useLineageTableState 상태 훅을 가진다.
- 파일 4개
- 이어진 모듈: ui:utils, ui:interface, schema:api/lineage, ui:components/Lineage

## ui:components/discovery/lineage
AI 사이드바에서 메인 Lineage 페이지로 들어가는 lineageModule.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(lineage.module.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/platform/ai-shell, ui:constants, ui:utils

## ui:pages/LineageConfigPage
리니지 설정 페이지. LineageConfigPage.tsx 가 리니지 조회 깊이 같은 리니지 설정을 보여주고 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LineageConfigPage.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/TitleBreadcrumb, ui:constants, ui:utils, schema:configuration

## ui:pages/PlatformLineage
플랫폼 리니지 페이지. PlatformLineage.tsx 가 서비스 단위 전체 리니지 그래프를 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PlatformLineage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:constants, ui:enums

## ui:utils
UI 유틸리티 함수 모음. 고급 검색, 엔티티 표시와 FQN, 리니지, 블록 에디터, 인증 공급자, 알림, 에이전트 진행률, 글로서리, 데이터 인사이트 등 기능별 헬퍼가 있다.
- 이 영역의 파일 1개 (폴더 전체 336개): EntityLineageUtils.tsx
- 이어진 모듈: ui:constants, ui-core:components/foundations, ui-core:icons, ui:components/Entity/EntityLineage
