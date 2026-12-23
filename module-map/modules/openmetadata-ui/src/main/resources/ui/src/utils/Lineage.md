# openmetadata-ui/src/main/resources/ui/src/utils/Lineage

리니지 전용 유틸. 캔버스 엣지 클릭 판정(findClosestCanvasEdge), 컬럼 단위 노드 구성, 영향·의존 옵션, 컬럼 변환 파싱, 저장된 엣지 상세 갱신을 다룬다.

## CanvasHitTest.utils.ts
- 이 파일을 씀 (1): ui:hooks/ useCanvasEdgeRenderer.ts

## LineagePureUtils.ts
- 이 파일을 씀 (2): ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/LineageTable/ LineageTable.tsx
- 이 파일이 씀 (4): ui:components/Lineage/ Lineage.interface.ts; ui:interface/ lineage.interface.ts, search.interface.ts; ui:pages/ExplorePage/ ExplorePage.interface.ts
- 쓰는 스키마 (3): schema:api/lineage/ lineageDirection.json; schema:entity/data/ table.json; schema:type/ tagLabel.json

## LineageUtils.tsx
- 이 파일을 씀 (3): ui:components/Explore/EntitySummaryPanel/LineageTab/ LineageTabContent.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/LineageTable/ LineageTable.tsx
- 이 파일이 씀 (9): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:icons/ ArrowLeft.tsx, ArrowRight.tsx, Column.tsx, Table.tsx; ui:components/LineageTable/ LineageTable.interface.ts; ui:enums/ entity.enum.ts; ui:interface/ lineage.interface.ts; ui:utils/i18next/ LocalUtil.tsx

## columnTransformation.utils.ts
- 이 파일을 씀 (1): ui:utils/ EntityLineageEdgeUtils.ts
- 쓰는 스키마 (1): schema:type/ entityLineage.json

## edgeDetailsUpdate.utils.ts
- 이 파일을 씀 (1): ui:components/Lineage/Lineage/ Lineage.tsx
- 이 파일이 씀 (1): ui:interface/ lineage.interface.ts
- 쓰는 스키마 (1): schema:api/lineage/ addLineage.json
