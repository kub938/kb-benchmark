# 영역: lineage

Lineage, column lineage, OpenLineage.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, Metric, ContextMemory 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡는다.
- 이 영역의 파일 2개 (폴더 전체 224개): LineageRepository.java, LineageWriteTransaction.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:util, schema:type, schema:api/lineage, service:search

## service:lineage
리니지 장면(Lineage Scene) 구성. LineageSceneResolver 와 Loader, Query, Mapper 가 검색 인덱스로 노드와 엣지를 모으고, LineageHydrator 가 권한에 맞게 걸러 낸다.
- 파일 18개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(LineageHydrator.java, LineageSceneLoader.java, LineageSceneRequest.java, LineageSceneResolver.java); 이름은 그대로
- 이어진 모듈: schema:api/lineage, common/src/main/java/org/openmetadata/common/utils, schema:type, service:search

## service:openlineage
OpenLineage 이벤트 수집. OpenLineageMapper 가 이벤트를 계보 간선으로 바꾸고 OpenLineageEntityResolver 가 데이터셋을 테이블·토픽에 연결하며 EntityCreator 가 없는 테이블을 만든다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(OpenLineageColumnMapper.java, OpenLineageEntityCreator.java, OpenLineageEntityResolver.java, OpenLineageMapper.java); 새 이름: toStoredName, fqnsByFieldPath, addFqnsByFieldPath, storedColumns, DatasetColumns, parseEventTimeMillis, indexInputsByName, readColumns, columnFunction, describeTransformation; 없어진 이름: buildInputFqnMap
- 이어진 모듈: schema:api/lineage/openlineage, schema:type, common/src/main/java/org/openmetadata/common/utils, service:jdbi3

## service:resources/lineage
리니지 REST API. LineageResource 가 리니지 조회, 장면, 엣지 추가를 제공하고, LineageEdgeAccess 가 엣지 양끝 권한을 확인하며, OpenLineageResource 가 OpenLineage 이벤트를 받는다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(LineageEdgeAccess.java, LineageResource.java, OpenLineageResource.java); 새 이름: authorizeEdge, authorizeReference, pipelineCheck, edgeBetween, indexedLineageRoot, authorizeLineageParent, searchLineageGraph, processSingleEvent, failureResponse; 없어진 이름: authorizeNewlyLinkedEdgePipeline, namedLineageRoot, filterGraph
- 이어진 모듈: schema:api/lineage, service:security/policyevaluator, schema:type, service:security

## service:search
검색 계층 공통 코드. SearchRepository, SearchGateway, ReadPolicyFactory 가 읽기 정책을 만들고, ColumnAggregator 와 QueryFilterParser, 인덱스 재생성과 매핑 버전 추적을 맡는다.
- 이 영역의 파일 2개 (폴더 전체 88개): ColumnLineageReconciler.java, LineagePathPreserver.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:search/elasticsearch, service:search/opensearch, schema:api/lineage, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:search/lineage
검색 기반 리니지 그래프 생성. Small, Medium, Large, Streaming 전략과 LineageGraphCache, LineageDomainFilter, SearchLineagePermissionFilter 로 크기와 권한에 맞게 만든다.
- 파일 25개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:api/lineage, service:search, service:search/elasticsearch, service:search/opensearch

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 이 영역의 파일 6개 (폴더 전체 104개): DomainLineageRecovery.java, LineageDomainCoordinator.java, LineageDomainInheritors.java, LineageDomainRollups.java, LineageGraphExplorer.java, LineageUtil.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:jdbi3, schema:type, service:, common/src/main/java/org/openmetadata/common/utils

## ui:components/Entity/EntityLineage
엔티티 리니지 캔버스. CustomNodeV1 이 노드를, CanvasEdgeRenderer 가 엣지를, CustomControls 가 조작 버튼을 그리며 LineageConfigModal 과 LineageTimeFilter 가 깊이와 시간 범위 설정을 받는다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(CanvasButtonPopover.component.tsx, CanvasEdgeRenderer.component.tsx, CustomControls.component.tsx, CustomNode.utils.tsx, CustomNodeV1.component.tsx, LineageNodeLabelV1.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:hooks, ui-core:components/base/buttons

## ui:components/Entity/EntityLineage/AppPipelineModel
리니지 엣지에 파이프라인을 연결하는 모달. AddPipeLineModal 이 엣지에 붙일 파이프라인을 선택해 추가한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddPipeLineModal.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/EmptyPlaceholder, ui:enums, schema:entity

## ui:components/Entity/EntityLineage/ArchitectureLayerLegend
(설명 없음)
- 파일 1개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/toggle, ui-core:components/foundations

## ui:components/Entity/EntityLineage/ArchitectureLayerTag
리니지 노드가 속한 아키텍처 레이어를 레이어 색상의 태그로 보여주는 ArchitectureLayerTag 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/foundations, ui:components/Entity/EntityLineage, ui:components/Entity/EntityLineage/ArchitectureLayerLegend

## ui:components/Entity/EntityLineage/LineageControlButtons
리니지 화면의 줌과 보기 제어 버튼 모음. LineageControlButtons 컴포넌트가 담당한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LineageControlButtons.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/card

## ui:components/Entity/EntityLineage/LineageLayers
리니지 화면의 레이어 선택 컨트롤. LineageLayers 가 LineageLayersProps 로 컬럼 레벨, 도메인 등 표시 레이어 전환을 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(LineageLayers.interface.ts, LineageLayers.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:api/lineage, ui:enums, ui:hooks/lineage

## ui:components/Entity/EntityLineage/LineageSearchSelect
리니지 화면의 노드 검색 선택 컴포넌트. LineageSearchSelect 가 입력어에 맞는 옵션을 고르고 getVisibleOptions 가 보일 옵션을 정한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(LineageSearchSelect.tsx, LineageSearchSelect.utils.ts); 새 이름: getNodeOptionSubtitle
- 이어진 모듈: ui:utils, ui:constants, ui:hooks, ui:interface

## ui:components/Entity/EntityLineage/LoadMoreNode
리니지 그래프에서 숨겨진 노드를 더 불러오는 LoadMoreNode 컴포넌트. 노드 목록 끝에 '더 보기' 형태로 표시된다.
- 파일 1개
- 이어진 모듈: ui:utils

## ui:components/Entity/EntityLineage/NodeChildren
리니지 노드 안의 컬럼 목록을 보여주는 NodeChildren 과 VirtualColumnList. 컬럼을 가상 스크롤로 그리고 EntityChildren 타입을 정의한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(NodeChildren.component.tsx, NodeChildren.interface.ts, VirtualColumnList.component.tsx); 없어진 이름: EntityChildrenItem, EntityChildren, Flatten
- 이어진 모듈: ui:utils, ui-core:icons, ui:components/Entity/EntityLineage, ui:interface

## ui:components/Entity/EntityLineage/TestSuiteSummaryWidget
리니지 노드에서 테스트 스위트의 데이터 품질 테스트 결과를 요약해 보여주는 TestSuiteSummaryWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestSuiteSummaryWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Entity/EntityLineage, schema:tests, ui-core:components/base/skeleton

## ui:components/Lineage
리니지 화면의 기본 컴포넌트. Lineage.component 가 리니지 그래프를 그리고, LineageSkeleton 이 로딩 자리표시자를 보여 준다. 노드와 컬럼 단위 리니지 타입을 정의한다.
- 파일 3개
- 이어진 모듈: ui:components/Lineage/LineageMap, ui:components/LineageTable, ui:utils, ui:components/Lineage/EntityLineageCanvas

## ui:components/Lineage/AddLineagePopover
리니지에서 엣지를 추가하거나 컬럼 연결을 편집하는 팝오버. AddLineagePopover 와 getCanvasColumnAssets 가 연결할 수 있는 노드를 정한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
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
- 파일 3개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui:utils, schema:api/lineage, ui:utils/Lineage, ui:constants

## ui:components/Lineage/LineageColumnMenu
리니지 컬럼 우클릭 메뉴(LineageColumnMenu). 컬럼에서 쓸 수 있는 리니지 동작을 보여 준다.
- 파일 2개
- 이어진 모듈: schema:api/lineage, ui-core:icons, ui-core:components/base/dropdown, ui:components/Entity/EntityLineage

## ui:components/Lineage/LineageExportButton
리니지 맵을 PNG 이미지로 내보내는 LineageExportButton.
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui-core:icons, ui:components/Entity/EntityExportModalProvider, ui:constants

## ui:components/Lineage/LineageMap
리니지 맵(LineageMap) 화면. 장면 캐시 키, 경로 강조(buildLineagePathHighlightIndex), 편집용 엣지 변환(toFlowEdge, buildConnectPayload), LineageSceneCache 를 다룬다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(LineageMap.component.tsx, LineageMap.utils.ts, LineageMapEdit.utils.ts, LineageSceneCache.utils.ts); 새 이름: PROGRAMMATIC_ZOOM_SUPPRESSION_MS, getLensChangeRequest, getLensLabelKey, getDrilledRootBreadcrumb, getSceneCountLabel, isContainerSceneNode, getSceneNodeTypeSubtitle, getSceneNodeCount, LINEAGE_MAP_RAIL_STOPS, LineageMapEmptyState, isSceneEmpty, getLineageMapEmptyState 외 18개; 없어진 이름: getSceneNodeCountSubtitle, hasSceneEntityConnection, isRemovableSceneNode, buildConnectPayload
- 이어진 모듈: schema:api/lineage, ui-core:icons, ui:interface, ui:components/Lineage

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
- 이어진 모듈: ui:interface, ui:utils, schema:api/lineage, schema:type

## ui:components/Lineage/UncontrolledDragFlow
UncontrolledDragFlow 는 노드 드래그를 놓을 때까지 React Flow 안에서만 처리하는 ReactFlow 래퍼다.
- 파일 1개
- 이어진 모듈: ui:components/Lineage/EntityLineageCanvas, ui:hooks/lineage

## ui:components/LineageTable
리니지를 표 형태로 보여 주는 LineageTable 화면. 영향 수준(EImpactLevel)별 행과 설명 셀, useLineageTableState 상태 훅을 가진다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LineageTable.tsx); 이름은 그대로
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
플랫폼 전체 리니지 페이지. PlatformLineage 가 화면을 그리고, 상수 파일이 리니지 검색 인덱스, 레이어별 검색 설정, 엔티티 로드 오류 메시지를 정의한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui-core:icons, ui:components/common/EmptyPlaceholder, ui:enums

## ui:utils
UI 공용 유틸리티. 엔티티·리니지·검색·피드·용어집·데이터 인사이트·인증 헬퍼와 각 페이지의 ClassBase 클래스를 둔다.
- 이 영역의 파일 1개 (폴더 전체 344개): EntityLineageUtils.tsx
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui:components/Entity/EntityLineage, ui:components/Entity/EntityLineage/LoadMoreNode, ui:components/Lineage/EntityLineageCanvas
