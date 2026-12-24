# openmetadata-ui/src/main/resources/ui/src/utils/Lineage/handlers

리니지 캔버스 이벤트 처리기. 컬럼 마우스 진입, 간선 클릭과 삭제, 파이프라인 추가, 빈 영역 클릭, exportLineageData 내보내기를 다룬다.

## columnInteractions.ts
- 이 파일을 씀 (1): ui:components/Entity/EntityLineage/ CustomNode.utils.tsx
- 이 파일이 씀 (2): ui:hooks/ useLineageStore.ts; ui:utils/ EntityLineageEdgeUtils.ts
- 쓰는 스키마 (1): schema:api/lineage/ lineageScene.json

## edgeMutations.ts
- 이 파일을 씀 (2): ui:components/Lineage/EntityLineageCanvas/ EntityLineageCanvas.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx
- 이 파일이 씀 (5): ui:components/Lineage/LineageMap/ LineageMapEdit.utils.ts; ui:hooks/ useLineageStore.ts; ui:interface/ lineage.interface.ts; ui:rest/ lineageAPI.ts; ui:utils/ EntityLineagePureUtils.ts

## exportHandler.ts
- 이 파일이 씀 (3): ui:hooks/ useLineageStore.ts; ui:interface/entity/ csv.interface.ts; ui:rest/ lineageAPI.ts

## nodeMutations.ts
- 이 파일을 씀 (2): ui:components/Lineage/EntityLineageCanvas/ EntityLineageCanvas.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx
- 이 파일이 씀 (1): ui:hooks/ useLineageStore.ts
