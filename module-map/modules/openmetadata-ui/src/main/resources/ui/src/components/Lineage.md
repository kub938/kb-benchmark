# openmetadata-ui/src/main/resources/ui/src/components/Lineage

리니지 화면의 기본 컴포넌트. Lineage.component 가 리니지 그래프를 그리고, LineageSkeleton 이 로딩 자리표시자를 보여 준다. 노드와 컬럼 단위 리니지 타입을 정의한다.

## Lineage.component.tsx
- 이 파일을 씀 (2): ui:components/Lineage/EntityLineageTab/ EntityLineageTab.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx
- 이 파일이 씀 (5): ui-core:components/base/card/ card.tsx; ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/Lineage/ Lineage.interface.ts; ui:components/Lineage/EntityLineageCanvas/ EntityLineageCanvas.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx

## Lineage.interface.ts
- 이 파일을 씀 (8): ui:components/Lineage/ Lineage.component.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:components/LineageTable/ LineageTable.interface.ts, LineageTable.tsx, useLineageTableState.ts; ui:utils/ EntityLineageNodeUtils.ts, EntityLineagePureUtils.ts; ui:utils/Lineage/ LineagePureUtils.ts
- 이 파일이 씀 (5): ui:components/SearchedData/ SearchedData.interface.ts; ui:enums/ entity.enum.ts; ui:interface/ lineage.interface.ts, search.interface.ts; ui:utils/ EntityUtils.interface.ts
- 쓰는 스키마 (3): schema:api/lineage/ lineageDirection.json; schema:entity/ type.json; schema:tests/ testCase.json

## LineageSkeleton.component.tsx
- 이 파일을 씀 (2): ui:components/Lineage/EntityLineageCanvas/ EntityLineageCanvas.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx
