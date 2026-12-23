# openmetadata-ui/src/main/resources/ui/src/utils/Lineage/Layout

리니지 그래프 ELK 자동 배치 모듈. getELKLayoutedElements, positionNodesUsingElk 로 노드 위치를 계산하며 ELK 엔진을 지연 로딩한다.

## ElkLayoutUtils.ts
- 설명: React Flow 노드와 엣지를 ELK 입력으로 바꿔 ELKUtil.layoutGraph 를 부르고 결과 좌표를 노드 position 에 되돌린다. positionNodesUsingElk 가 Lineage.tsx 에서 쓰이며 노드 입력 순서를 그대로 children 으로 넘긴다.
- 이 파일을 씀 (1): ui:components/Lineage/Lineage/ Lineage.tsx
- 이 파일이 씀 (4): ui:constants/ Lineage.constants.ts; ui:hooks/ useLineageStore.ts; ui:utils/ CanvasUtils.ts; ui:utils/Lineage/Layout/ELKUtil/ ELKUtil.ts
