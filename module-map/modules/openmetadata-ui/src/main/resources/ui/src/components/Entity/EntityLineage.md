# openmetadata-ui/src/main/resources/ui/src/components/Entity/EntityLineage

엔티티 리니지 캔버스. CustomNodeV1 이 노드를, CanvasEdgeRenderer 가 엣지를, CustomControls 가 조작 버튼을 그리며 LineageConfigModal 과 LineageTimeFilter 가 깊이와 시간 범위 설정을 받는다.

## CanvasButtonPopover.component.tsx
- 이 파일을 씀 (1): ui:components/Entity/EntityLineage/ CanvasEdgeRenderer.component.tsx
- 이 파일이 씀 (7): ui-core:components/application/hover-card/ hover-card.tsx; ui-core:components/base/badges/ badges.tsx; ui:components/common/PopOverCard/ EntityPopOverCard.tsx; ui:constants/ Lineage.constants.ts; ui:utils/ CanvasButtonUtils.ts, PipelineStatusUtils.ts, ViewportUtils.ts

## CanvasEdgeRenderer.component.tsx
- 이 파일을 씀 (1): ui:components/Lineage/Edges/CanvasLayerWrapper/ CanvasLayerWrapper.tsx
- 이 파일이 씀 (14): ui:components/Entity/EntityLineage/ CanvasButtonPopover.component.tsx; ui:context/UntitledUIThemeProvider/ theme-provider.tsx; ui:hooks/ useCanvasEdgeRenderer.ts, useCanvasMouseEvents.ts, useLineageEdgeColors.ts, useLineageStore.ts; ui:hooks/lineage/ useArchitectureLayerBands.ts, useArchitectureLayers.ts; ui:utils/ CanvasButtonUtils.ts, EdgeMidpointUtils.ts, EdgeStyleUtils.ts, PlaywrightUtils.ts, ViewportUtils.ts; ui:utils/Lineage/ architectureLayer.utils.ts

## CustomControls.component.tsx
- 이 파일을 씀 (2): ui:components/Lineage/ Lineage.component.tsx; ui:components/LineageTable/ LineageTable.tsx
- 이 파일이 씀 (36): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronDown.tsx, Download01.tsx, Expand05.tsx, FilterLines.tsx, Minimize02.tsx, Settings01.tsx; ui:components/Entity/EntityLineage/ LineageConfigModal.tsx, LineageTimeFilter.component.tsx; ui:components/Entity/EntityLineage/LineageSearchSelect/ LineageSearchSelect.tsx; ui:components/Explore/ ExplorePage.interface.ts, ExploreQuickFilters.interface.ts, ExploreQuickFilters.tsx; ui:components/Lineage/Lineage/ LineageHandlersContext.tsx; ui:components/LineageTable/ LineageTable.interface.ts; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:constants/ AdvancedSearch.constants.ts, Export.constants.ts, constants.ts; ui:enums/ AdvancedSearch.enum.ts, entity.enum.ts, search.enum.ts; ui:hooks/ useDomainStore.ts, useFqn.ts, useLineageStore.ts; ui:hooks/lineage/ types.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:interface/ lineage.interface.ts; ui:rest/ lineageAPI.ts; ui:utils/ useRequiredParams.ts; ui:utils/Lineage/ LineageQuery.utils.ts, LineageUtils.tsx
- 쓰는 스키마 (1): schema:api/lineage/ searchLineageRequest.json

## CustomNode.constants.ts
- 이 파일을 씀 (4): ui:components/Entity/EntityLineage/ CustomNode.utils.tsx, CustomNodeV1.component.tsx, LineageNodeLabelV1.tsx; ui:components/Entity/EntityLineage/NodeChildren/ NodeChildren.component.tsx

## CustomNode.utils.tsx
- 이 파일을 씀 (4): ui:components/DataProducts/InputOutputPortsTab/PortsLineageView/ DataProductNode.component.tsx, PortNode.component.tsx; ui:components/Entity/EntityLineage/ CustomNodeV1.component.tsx; ui:components/Entity/EntityLineage/NodeChildren/ VirtualColumnList.component.tsx
- 이 파일이 씀 (17): ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Dataflow01.tsx, Minus.tsx, Plus.tsx; ui:components/Entity/EntityLineage/ CustomNode.constants.ts; ui:components/Entity/EntityLineage/TestSuiteSummaryWidget/ TestSuiteSummaryWidget.component.tsx; ui:components/Lineage/LineageColumnMenu/ LineageColumnMenu.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useLineageStore.ts; ui:interface/ lineage.interface.ts; ui:utils/ EntityNameUtils.ts, TableUtils.tsx; ui:utils/Lineage/handlers/ columnInteractions.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (3): schema:api/lineage/ lineageDirection.json; schema:entity/data/ table.json; schema:tests/ testCase.json

## CustomNodeV1.component.tsx
- 이 파일을 씀 (2): ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:utils/ EntityLineageUtils.tsx
- 이 파일이 씀 (17): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ ZoomIn.tsx; ui:components/Entity/EntityLineage/ CustomNode.constants.ts, CustomNode.utils.tsx, EntityLineage.interface.ts, LineageNodeLabelV1.tsx; ui:components/Entity/EntityLineage/ArchitectureLayerTag/ ArchitectureLayerTag.component.tsx; ui:components/Entity/EntityLineage/NodeChildren/ NodeChildren.component.tsx; ui:components/Lineage/Lineage/ LineageHandlersContext.tsx; ui:components/Lineage/LineageMap/ LineageMap.utils.ts; ui:components/Lineage/LineageNodeMenu/ LineageNodeMenu.tsx; ui:constants/ Lineage.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useLineageStore.ts; ui:hooks/lineage/ useArchitectureLayers.ts; ui:utils/Lineage/ architectureLayer.utils.ts
- 쓰는 스키마 (2): schema:api/lineage/ lineageDirection.json, lineageScene.json

## EntityLineage.interface.ts
- 이 파일을 씀 (7): ui:components/Entity/EntityLineage/ CustomNodeV1.component.tsx, LineageConfigModal.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:constants/ Lineage.constants.ts; ui:utils/ EntityLineageEdgeUtils.ts, EntityLineageLayoutUtils.ts, EntityLineagePureUtils.ts
- 이 파일이 씀 (1): ui:interface/ lineage.interface.ts
- 쓰는 스키마 (2): schema:api/lineage/ lineageDirection.json; schema:entity/ type.json

## LineageConfigModal.tsx
- 이 파일을 씀 (2): ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx
- 이 파일이 씀 (9): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/toggle/ toggle.tsx; ui:components/Entity/EntityLineage/ EntityLineage.interface.ts; ui:constants/ Lineage.constants.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts; ui:utils/ EntityLineagePureUtils.ts

## LineageNodeLabelV1.tsx
- 설명: 일반 lineage 와 포트 lineage 가 함께 쓰는 노드 라벨. EntityLabel 이 node.entityType 으로 getEntityBreadcrumbs, dbt 아이콘(showDbtIcon), getServiceIcon 을 정하고 EntityFooter 가 getEntityChildrenAndLabel 로 컬럼 수를 보인다. CustomNodeV1 과 PortNode 가 호출한다.
- 이 파일을 씀 (2): ui:components/DataProducts/InputOutputPortsTab/PortsLineageView/ PortNode.component.tsx; ui:components/Entity/EntityLineage/ CustomNodeV1.component.tsx
- 이 파일이 씀 (22): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Dataflow01.tsx, DbtModel.tsx, Table.tsx, Trash01.tsx; ui:components/Entity/EntityLineage/ CustomNode.constants.ts; ui:components/Entity/EntityLineage/TestSuiteSummaryWidget/ TestSuiteSummaryWidget.component.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useLineageStore.ts; ui:interface/ lineage.interface.ts; ui:rest/ testAPI.ts; ui:utils/ EntityBreadcrumbPureUtils.ts, EntityIconUtils.tsx, EntityLineageNodeUtils.ts, EntityNameUtils.ts, EntityServiceIconUtils.tsx; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:tests/ testCase.json

## LineageTimeFilter.component.tsx
- 이 파일을 씀 (1): ui:components/Entity/EntityLineage/ CustomControls.component.tsx
- 이 파일이 씀 (10): ui-core:components/application/date-picker/ date-picker.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Calendar.tsx, ChevronDown.tsx; ui:components/Entity/EntityLineage/ LineageTimeFilter.interface.ts; ui:components/common/DateRangeFilter/ DateRangeFilter.tsx; ui:utils/date-time/ DateTimeUtils.ts, calendarDate.utils.ts

## LineageTimeFilter.interface.ts
- 이 파일을 씀 (1): ui:components/Entity/EntityLineage/ LineageTimeFilter.component.tsx
- 이 파일이 씀 (1): ui:hooks/lineage/ types.ts
