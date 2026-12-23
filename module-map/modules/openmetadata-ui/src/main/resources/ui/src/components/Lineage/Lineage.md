# openmetadata-ui/src/main/resources/ui/src/components/Lineage/Lineage

리니지 화면의 메인 컴포넌트 Lineage 와, 리니지 편집 핸들러를 하위로 전달하는 LineageHandlersContext, useLineageHandlers 훅을 둔다.

## Lineage.tsx
- 설명: 리니지 화면 본체. onNodeClick 이 LOAD_MORE 노드를 selectLoadMoreNode 로 보내 getLoadMoreRequest 로 다음 페이지를 받고, lineageData 에 합쳐 parseLineageData 후 updateLineageData 로 다시 그린다. redrawLineage 가 computeLineageNodesAndEdges(createNodes)와 positionNodesUsingElk 로 위치를 정한다.
- 이 파일을 씀 (2): ui:components/Lineage/EntityLineageTab/ EntityLineageTab.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx
- 이 파일이 씀 (34): ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Entity/EntityLineage/ EntityLineage.interface.ts; ui:components/Lineage/Lineage/ LineageHandlersContext.tsx; ui:components/Lineage/LineageMap/ LineageMapEdit.utils.ts; ui:components/Lineage/LineageOverlays/ LineageOverlays.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:constants/ Export.constants.ts, Lineage.constants.ts, constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts, useDomainStore.ts, useLineageStore.ts, useMapBasedNodesEdges.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts; ui:hooks/lineage/ types.ts, useFullScreenBounds.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:interface/ lineage.interface.ts; ui:interface/entity/ csv.interface.ts; ui:rest/ lineageAPI.ts; ui:utils/ CanvasUtils.ts, EntityLineageEdgeUtils.ts, EntityLineageLayoutUtils.ts, EntityLineageNodeUtils.ts, EntityLineagePureUtils.ts, EntityPureUtils.ts, EntityReferenceUtils.ts, TableClassBase.ts, ToastUtils.ts; ui:utils/Lineage/ LineageQuery.utils.ts, LineageUtils.tsx, edgeDetailsUpdate.utils.ts; ui:utils/Lineage/Layout/ ElkLayoutUtils.ts
- 쓰는 스키마 (7): schema:api/lineage/ addLineage.json, lineageDirection.json, lineageScene.json; schema:configuration/ lineageSettings.json; schema:entity/data/ table.json; schema:settings/ settings.json; schema:type/ entityLineage.json

## LineageHandlersContext.tsx
- 이 파일을 씀 (7): ui:components/Entity/EntityLineage/ CustomControls.component.tsx, CustomNodeV1.component.tsx; ui:components/Entity/EntityLineage/LineageSearchSelect/ LineageSearchSelect.tsx; ui:components/Lineage/EntityLineageCanvas/ EntityLineageCanvas.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:components/LineageTable/ LineageTable.tsx
- 이 파일이 씀 (5): ui:components/SearchedData/ SearchedData.interface.ts; ui:constants/ Export.constants.ts; ui:enums/ entity.enum.ts; ui:interface/ lineage.interface.ts; ui:interface/entity/ csv.interface.ts
- 쓰는 스키마 (2): schema:api/lineage/ addLineage.json, lineageDirection.json
