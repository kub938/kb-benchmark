# openmetadata-ui/src/main/resources/ui/src/utils/Lineage/Layout

리니지 그래프 ELK 자동 배치 모듈. getELKLayoutedElements, positionNodesUsingElk 로 노드 위치를 계산하며 ELK 엔진을 지연 로딩한다.

## ElkLayoutUtils.ts
- 설명: React Flow 노드와 엣지를 ELK 입력으로 바꾸고 계산된 x, y 를 노드에 되돌린다. ELK 에는 id, 너비, 높이만 넘기고 순서 힌트는 없다. Lineage.tsx 의 redrawLineage 가 positionNodesUsingElk 로 호출한다.
- 이 파일을 씀 (1): ui:components/Lineage/Lineage/ Lineage.tsx
- 이 파일이 씀 (4): ui:constants/ Lineage.constants.ts; ui:hooks/ useLineageStore.ts; ui:utils/ CanvasUtils.ts; ui:utils/Lineage/Layout/ELKUtil/ ELKUtil.ts
