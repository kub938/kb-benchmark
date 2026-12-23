# openmetadata-ui/src/main/resources/ui/src/components/Lineage/Lineage

리니지 화면의 메인 컴포넌트 Lineage 와, 리니지 편집 핸들러를 하위로 전달하는 LineageHandlersContext, useLineageHandlers 훅을 둔다.

## Lineage.tsx
- 이 파일을 씀 (2): ui:components/Lineage/EntityLineageTab/ EntityLineageTab.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx
- 이 파일이 씀 (38): ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Entity/EntityLineage/ EntityLineage.interface.ts, EntityLineageSidebar.component.tsx, NodeSuggestions.component.tsx; ui:components/Lineage/ LineageNodeRemoveButton.tsx; ui:components/Lineage/Lineage/ LineageHandlersContext.tsx; ui:components/Lineage/LineageMap/ LineageMapEdit.utils.ts; ui:components/Lineage/LineageOverlays/ LineageOverlays.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:constants/ Export.constants.ts, Lineage.constants.ts, constants.ts; ui:context/TourProvider/ TourProvider.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts, useDomainStore.ts, useLineageStore.ts, useMapBasedNodesEdges.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts; ui:hooks/lineage/ types.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:interface/ lineage.interface.ts, queryFilter.interface.ts; ui:interface/entity/ csv.interface.ts; ui:rest/ lineageAPI.ts; ui:utils/ CanvasUtils.ts, EntityLineageEdgeUtils.ts, EntityLineageLayoutUtils.ts, EntityLineageNodeUtils.ts, EntityLineagePureUtils.ts, EntityPureUtils.ts, EntityReferenceUtils.ts, ExplorePureUtils.ts, TableClassBase.ts, ToastUtils.ts; ui:utils/Lineage/ LineageUtils.tsx; ui:utils/Lineage/Layout/ ElkLayoutUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (7): schema:api/lineage/ addLineage.json, lineageDirection.json, lineageScene.json; schema:configuration/ lineageSettings.json; schema:entity/data/ table.json; schema:settings/ settings.json; schema:type/ entityLineage.json

## LineageHandlersContext.tsx
- 이 파일을 씀 (6): ui:components/Entity/EntityLineage/ CustomControls.component.tsx, CustomNodeV1.component.tsx; ui:components/Entity/EntityLineage/LineageSearchSelect/ LineageSearchSelect.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:components/LineageTable/ LineageTable.tsx
- 이 파일이 씀 (5): ui:components/SearchedData/ SearchedData.interface.ts; ui:constants/ Export.constants.ts; ui:enums/ entity.enum.ts; ui:interface/ lineage.interface.ts; ui:interface/entity/ csv.interface.ts
- 쓰는 스키마 (2): schema:api/lineage/ addLineage.json, lineageDirection.json
