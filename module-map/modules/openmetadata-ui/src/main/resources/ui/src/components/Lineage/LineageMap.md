# openmetadata-ui/src/main/resources/ui/src/components/Lineage/LineageMap

리니지 맵(LineageMap) 화면. 장면 캐시(LineageSceneCache)와 경로 강조, 렌즈 전환(getLensChangeRequest)과 드릴다운 경로 표시(getDrilledRootBreadcrumb), 빈 장면 안내(getLineageMapEmptyState), 노드 개수 표시를 다룬다.

## LineageMap.component.tsx
- 이 파일을 씀 (1): ui:components/Lineage/ Lineage.component.tsx
- 이 파일이 씀 (43): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/application/modals/ modal.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowsUp.tsx, Home02.tsx, InfoCircle.tsx, LayersThree01.tsx, PlatformLineage.tsx; ui:components/Entity/EntityLineage/ CustomNodeV1.component.tsx; ui:components/Entity/EntityLineage/LineageControlButtons/ LineageControlButtons.tsx; ui:components/Entity/EntityLineage/LineageLayers/ LineageLayers.tsx; ui:components/Lineage/ Lineage.interface.ts, LineageSkeleton.component.tsx; ui:components/Lineage/AddLineagePopover/ AddLineagePopover.interface.ts; ui:components/Lineage/Edges/CanvasLayerWrapper/ CanvasLayerWrapper.tsx; ui:components/Lineage/Lineage/ LineageHandlersContext.tsx; ui:components/Lineage/LineageMap/ LineageMap.utils.ts, LineageMapEdit.utils.ts, LineageSceneCache.utils.ts; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ Lineage.constants.ts, constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useDomainStore.ts, useLineageStore.ts; ui:hooks/lineage/ useUncontrolledNodeDrag.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:interface/ lineage.interface.ts, queryFilter.interface.ts, quickFilter.interface.ts; ui:rest/ lineageAPI.ts; ui:utils/ ExplorePureUtils.ts, ToastUtils.ts; ui:utils/Lineage/Layout/ELKUtil/ ELKUtil.ts; ui:utils/Lineage/handlers/ edgeMutations.ts, nodeMutations.ts
- 쓰는 스키마 (3): schema:api/lineage/ lineageScene.json; schema:configuration/ lineageSettings.json; schema:settings/ settings.json

## LineageMap.utils.ts
- 이 파일을 씀 (4): ui:components/Entity/EntityLineage/ CustomNodeV1.component.tsx; ui:components/Lineage/EntityLineageCanvas/ EntityLineageCanvas.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ lineageAPI.ts
- 쓰는 스키마 (1): schema:api/lineage/ lineageScene.json

## LineageMapEdit.utils.ts
- 이 파일을 씀 (3): ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:utils/Lineage/handlers/ edgeMutations.ts
- 이 파일이 씀 (3): ui:enums/ entity.enum.ts; ui:interface/ lineage.interface.ts; ui:utils/ EntityLineageEdgeUtils.ts
- 쓰는 스키마 (3): schema:api/lineage/ addLineage.json, lineageScene.json; schema:type/ entityLineage.json

## LineageSceneCache.utils.ts
- 이 파일을 씀 (1): ui:components/Lineage/LineageMap/ LineageMap.component.tsx
- 쓰는 스키마 (1): schema:api/lineage/ lineageScene.json
