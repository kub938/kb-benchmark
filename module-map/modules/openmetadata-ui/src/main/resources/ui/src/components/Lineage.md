# openmetadata-ui/src/main/resources/ui/src/components/Lineage

리니지 그래프를 React Flow 로 그리는 Lineage 컴포넌트. 리니지 응답과 노드·엣지 타입(Lineage.interface), 로딩용 LineageSkeleton, 노드 제거 버튼을 포함한다.

## Lineage.component.tsx
- 이 파일을 씀 (2): ui:components/Lineage/EntityLineageTab/ EntityLineageTab.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx
- 이 파일이 씀 (5): ui-core:components/base/card/ card.tsx; ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/Lineage/ Lineage.interface.ts; ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:hooks/ useLineageStore.ts

## Lineage.interface.ts
- 이 파일을 씀 (8): ui:components/Lineage/ Lineage.component.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:components/LineageTable/ LineageTable.interface.ts, LineageTable.tsx, useLineageTableState.ts; ui:utils/ EntityLineageNodeUtils.ts, EntityLineagePureUtils.ts; ui:utils/Lineage/ LineagePureUtils.ts
- 이 파일이 씀 (5): ui:components/SearchedData/ SearchedData.interface.ts; ui:enums/ entity.enum.ts; ui:interface/ lineage.interface.ts, search.interface.ts; ui:utils/ EntityUtils.interface.ts
- 쓰는 스키마 (3): schema:api/lineage/ lineageDirection.json; schema:entity/ type.json; schema:tests/ testCase.json

## LineageNodeRemoveButton.tsx
- 이 파일을 씀 (3): ui:components/Entity/EntityLineage/ CustomNodeV1.component.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx
- 이 파일이 씀 (1): ui-core:components/base/buttons/ button.tsx

## LineageSkeleton.component.tsx
- 이 파일을 씀 (1): ui:components/Lineage/LineageMap/ LineageMap.component.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx
