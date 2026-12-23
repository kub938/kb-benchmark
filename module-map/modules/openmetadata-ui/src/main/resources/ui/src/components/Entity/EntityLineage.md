# openmetadata-ui/src/main/resources/ui/src/components/Entity/EntityLineage

엔티티 리니지 그래프 화면의 핵심 부품. CustomNodeV1 노드, 캔버스 엣지 렌더러, 컨트롤, 시간 필터, 설정 모달, 노드 검색 제안을 가진다.

## CanvasButtonPopover.component.tsx
- 이 파일을 씀 (1): ui:components/Entity/EntityLineage/ CanvasEdgeRenderer.component.tsx
- 이 파일이 씀 (4): ui:components/common/PopOverCard/ EntityPopOverCard.tsx; ui:utils/ CanvasButtonUtils.ts, PipelineStatusUtils.ts, ViewportUtils.ts

## CanvasEdgeRenderer.component.tsx
- 이 파일을 씀 (1): ui:components/Lineage/Edges/CanvasLayerWrapper/ CanvasLayerWrapper.tsx
- 이 파일이 씀 (11): ui:components/Entity/EntityLineage/ CanvasButtonPopover.component.tsx; ui:context/UntitledUIThemeProvider/ theme-provider.tsx; ui:hooks/ useCanvasEdgeRenderer.ts, useCanvasMouseEvents.ts, useLineageEdgeColors.ts, useLineageStore.ts; ui:utils/ CanvasButtonUtils.ts, EdgeMidpointUtils.ts, EdgeStyleUtils.ts, PlaywrightUtils.ts, ViewportUtils.ts

## CustomControls.component.tsx
- 이 파일을 씀 (2): ui:components/Lineage/ Lineage.component.tsx; ui:components/LineageTable/ LineageTable.tsx
- 이 파일이 씀 (32): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionModal.interface.ts; ui:components/Entity/EntityLineage/ LineageConfigModal.tsx, LineageTimeFilter.component.tsx; ui:components/Entity/EntityLineage/LineageSearchSelect/ LineageSearchSelect.tsx; ui:components/Explore/ ExplorePage.interface.ts, ExploreQuickFilters.tsx; ui:components/Lineage/Lineage/ LineageHandlersContext.tsx; ui:components/LineageTable/ LineageTable.interface.ts; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:constants/ AdvancedSearch.constants.ts, Export.constants.ts, Services.constant.ts, constants.ts; ui:enums/ AdvancedSearch.enum.ts, entity.enum.ts, search.enum.ts; ui:hooks/ useFqn.ts, useLineageStore.ts; ui:hooks/lineage/ types.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:interface/ lineage.interface.ts, queryFilter.interface.ts; ui:rest/ lineageAPI.ts; ui:utils/ ExplorePureUtils.ts, useRequiredParams.ts; ui:utils/Lineage/ LineagePureUtils.ts
- 쓰는 스키마 (2): schema:api/lineage/ entityCountLineageRequest.json, lineageScene.json

## CustomNode.utils.tsx
- 이 파일을 씀 (4): ui:components/DataProducts/InputOutputPortsTab/PortsLineageView/ DataProductNode.component.tsx, PortNode.component.tsx; ui:components/Entity/EntityLineage/ CustomNodeV1.component.tsx; ui:components/Entity/EntityLineage/NodeChildren/ VirtualColumnList.component.tsx
- 이 파일이 씀 (9): ui-core:components/base/buttons/ button.tsx; ui:components/Entity/EntityLineage/TestSuiteSummaryWidget/ TestSuiteSummaryWidget.component.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useLineageStore.ts; ui:interface/ lineage.interface.ts; ui:utils/ EntityNameUtils.ts, TableUtils.tsx; ui:utils/Lineage/handlers/ columnInteractions.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (3): schema:api/lineage/ lineageDirection.json; schema:entity/data/ table.json; schema:tests/ testCase.json

## CustomNodeV1.component.tsx
- 이 파일을 씀 (2): ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:utils/ EntityLineageUtils.tsx
- 이 파일이 씀 (11): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui:components/Entity/EntityLineage/ CustomNode.utils.tsx, EntityLineage.interface.ts, LineageNodeLabelV1.tsx; ui:components/Entity/EntityLineage/NodeChildren/ NodeChildren.component.tsx; ui:components/Lineage/ LineageNodeRemoveButton.tsx; ui:components/Lineage/Lineage/ LineageHandlersContext.tsx; ui:constants/ Lineage.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useLineageStore.ts
- 쓰는 스키마 (2): schema:api/lineage/ lineageDirection.json, lineageScene.json

## EdgeInteractionOverlay.component.tsx
- 이 파일을 씀 (1): ui:components/Lineage/Edges/CanvasLayerWrapper/ CanvasLayerWrapper.tsx
- 이 파일이 씀 (3): ui:hooks/ useLineageStore.ts; ui:utils/ CanvasUtils.ts, ViewportUtils.ts

## EntityLineage.interface.ts
- 이 파일을 씀 (7): ui:components/Entity/EntityLineage/ CustomNodeV1.component.tsx, LineageConfigModal.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:constants/ Lineage.constants.ts; ui:utils/ EntityLineageEdgeUtils.ts, EntityLineageLayoutUtils.ts, EntityLineagePureUtils.ts
- 이 파일이 씀 (1): ui:interface/ lineage.interface.ts
- 쓰는 스키마 (2): schema:api/lineage/ lineageDirection.json; schema:entity/ type.json

## EntityLineageSidebar.component.tsx
- 이 파일을 씀 (1): ui:components/Lineage/Lineage/ Lineage.tsx
- 이 파일이 씀 (3): ui:constants/ Lineage.constants.ts; ui:hooks/ useApplicationStore.ts; ui:utils/ SearchClassBase.ts

## LineageConfigModal.tsx
- 이 파일을 씀 (2): ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx
- 이 파일이 씀 (2): ui:components/Entity/EntityLineage/ EntityLineage.interface.ts; ui:constants/ constants.ts

## LineageNodeLabelV1.tsx
- 이 파일을 씀 (2): ui:components/DataProducts/InputOutputPortsTab/PortsLineageView/ PortNode.component.tsx; ui:components/Entity/EntityLineage/ CustomNodeV1.component.tsx
- 이 파일이 씀 (16): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Entity/EntityLineage/TestSuiteSummaryWidget/ TestSuiteSummaryWidget.component.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useLineageStore.ts; ui:interface/ lineage.interface.ts; ui:rest/ testAPI.ts; ui:utils/ EntityBreadcrumbPureUtils.ts, EntityIconUtils.tsx, EntityLineageNodeUtils.ts, EntityNameUtils.ts, EntityServiceIconUtils.tsx
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:tests/ testCase.json

## LineageTimeFilter.component.tsx
- 이 파일을 씀 (1): ui:components/Entity/EntityLineage/ CustomControls.component.tsx
- 이 파일이 씀 (6): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Entity/EntityLineage/ LineageTimeFilter.interface.ts; ui:components/common/DatePicker/ DatePicker.tsx; ui:utils/date-time/ DateTimeUtils.ts

## LineageTimeFilter.interface.ts
- 이 파일을 씀 (1): ui:components/Entity/EntityLineage/ LineageTimeFilter.component.tsx
- 이 파일이 씀 (1): ui:hooks/lineage/ types.ts

## NodeSuggestions.component.tsx
- 이 파일을 씀 (2): ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx
- 이 파일이 씀 (12): ui:components/SearchedData/ SearchedData.interface.ts; ui:constants/ char.constants.ts, constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:interface/discovery/ explore.interface.ts; ui:rest/ searchAPI.ts; ui:utils/ EntityNameUtils.ts, FqnUtils.ts, ServiceUtilClassBase.ts, TableUtils.tsx, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json
