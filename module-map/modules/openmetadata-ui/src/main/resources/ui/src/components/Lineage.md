# openmetadata-ui/src/main/resources/ui/src/components/Lineage

리니지 그래프를 React Flow 로 그리는 Lineage 컴포넌트. 리니지 응답과 노드·엣지 타입(Lineage.interface), 로딩용 LineageSkeleton, 노드 제거 버튼을 포함한다.

## Lineage.component.tsx
- 이 파일을 씀 (2): ui:components/Lineage/EntityLineageTab/ EntityLineageTab.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx
- 이 파일이 씀 (13): ui-core:components/base/card/ card.tsx; ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/Entity/EntityLineage/LineageControlButtons/ LineageControlButtons.tsx; ui:components/Entity/EntityLineage/LineageLayers/ LineageLayers.tsx; ui:components/Lineage/ Lineage.interface.ts, LineageSkeleton.component.tsx; ui:components/Lineage/Edges/CanvasLayerWrapper/ CanvasLayerWrapper.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:constants/ Lineage.constants.ts; ui:context/LineageProvider/ LineageProvider.tsx; ui:hooks/ useLineageStore.ts; ui:utils/ EntityLineagePureUtils.ts, EntityLineageUtils.tsx

## Lineage.interface.ts
- 이 파일을 씀 (18): ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx; ui:components/Entity/EntityLineage/ LineageNodeLabelV1.tsx; ui:components/Entity/EntityLineage/NodeChildren/ NodeChildren.interface.ts; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Explore/EntitySummaryPanel/LineageTab/ LineageTabContent.interface.ts; ui:components/Lineage/ Lineage.component.tsx; ui:components/LineageTable/ LineageTable.interface.ts, LineageTable.tsx, useLineageTableState.ts; ui:context/LineageProvider/ LineageProvider.interface.tsx, LineageProvider.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCase.store.ts; ui:rest/ lineageAPI.ts; ui:utils/ EntityLineageEdgeUtils.ts, EntityLineageNodeUtils.ts, EntityLineagePureUtils.ts; ui:utils/Lineage/ LineagePureUtils.ts, LineageUtils.tsx
- 이 파일이 씀 (5): ui:components/Entity/EntityLineage/NodeChildren/ NodeChildren.interface.ts; ui:components/SearchedData/ SearchedData.interface.ts; ui:enums/ entity.enum.ts; ui:interface/ search.interface.ts; ui:utils/ EntityUtils.interface.ts
- 쓰는 스키마 (11): schema:api/data/ createContainer.json; schema:api/lineage/ esLineageData.json, lineageDirection.json; schema:entity/ type.json; schema:entity/data/ chart.json, mlmodel.json, searchIndex.json, topic.json; schema:tests/ testCase.json; schema:type/ apiSchema.json, entityLineage.json

## LineageNodeRemoveButton.tsx
- 이 파일을 씀 (2): ui:components/Entity/EntityLineage/ CustomNodeV1.component.tsx; ui:context/LineageProvider/ LineageProvider.tsx

## LineageSkeleton.component.tsx
- 이 파일을 씀 (1): ui:components/Lineage/ Lineage.component.tsx
