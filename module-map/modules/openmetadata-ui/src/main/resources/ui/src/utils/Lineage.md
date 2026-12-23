# openmetadata-ui/src/main/resources/ui/src/utils/Lineage

리니지 유틸. 서버 쿼리 필터·검색(LineageQuery.utils), 아키텍처 레이어 매칭, 컬럼 변환 파싱, 캔버스 엣지 히트 테스트와 엣지 상세 갱신.

## CanvasHitTest.utils.ts
- 이 파일을 씀 (1): ui:hooks/ useCanvasEdgeRenderer.ts

## LineagePureUtils.ts
- 이 파일을 씀 (1): ui:components/LineageTable/ LineageTable.tsx
- 이 파일이 씀 (4): ui:components/Lineage/ Lineage.interface.ts; ui:interface/ lineage.interface.ts, search.interface.ts; ui:pages/ExplorePage/ ExplorePage.interface.ts
- 쓰는 스키마 (3): schema:api/lineage/ lineageDirection.json; schema:entity/data/ table.json; schema:type/ tagLabel.json

## LineageQuery.utils.ts
- 이 파일을 씀 (4): ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/Entity/EntityLineage/LineageSearchSelect/ LineageSearchSelect.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:rest/ lineageAPI.ts
- 이 파일이 씀 (5): ui:components/Explore/ ExplorePage.interface.ts; ui:interface/ lineage.interface.ts, queryFilter.interface.ts, search.interface.ts; ui:utils/ ExplorePureUtils.ts
- 쓰는 스키마 (1): schema:api/lineage/ lineageDirection.json

## LineageUtils.tsx
- 이 파일을 씀 (5): ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/Entity/EntityLineage/LineageSearchSelect/ LineageSearchSelect.tsx; ui:components/Explore/EntitySummaryPanel/LineageTab/ LineageTabContent.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/LineageTable/ LineageTable.tsx
- 이 파일이 씀 (10): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:icons/ ArrowLeft.tsx, ArrowRight.tsx, Column.tsx, Table.tsx; ui:components/LineageTable/ LineageTable.interface.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:interface/ lineage.interface.ts; ui:utils/i18next/ LocalUtil.tsx

## architectureLayer.utils.ts
- 이 파일을 씀 (4): ui:components/Entity/EntityLineage/ CanvasEdgeRenderer.component.tsx, CustomNodeV1.component.tsx; ui:components/Entity/EntityLineage/ArchitectureLayerTag/ ArchitectureLayerTag.component.tsx; ui:hooks/lineage/ useArchitectureLayers.ts
- 쓰는 스키마 (1): schema:configuration/ lineageSettings.json

## columnTransformation.utils.ts
- 이 파일을 씀 (1): ui:utils/ EntityLineageEdgeUtils.ts
- 쓰는 스키마 (1): schema:type/ entityLineage.json

## edgeDetailsUpdate.utils.ts
- 이 파일을 씀 (1): ui:components/Lineage/Lineage/ Lineage.tsx
- 이 파일이 씀 (1): ui:interface/ lineage.interface.ts
- 쓰는 스키마 (1): schema:api/lineage/ addLineage.json
