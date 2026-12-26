# openmetadata-ui/src/main/resources/ui/src/components/DataProducts/InputOutputPortsTab/PortsLineageView

데이터 프로덕트 입출력 포트의 리니지 그래프 보기 PortsLineageView. DataProductNode 와 PortNode 로 데이터 프로덕트와 포트를 노드로 그린다.

## DataProductNode.component.tsx
- 이 파일을 씀 (1): ui:components/DataProducts/InputOutputPortsTab/PortsLineageView/ PortsLineageView.component.tsx
- 이 파일이 씀 (5): ui-core:components/foundations/ typography.tsx; ui-core:icons/ DataProduct.tsx; ui:components/DataProducts/InputOutputPortsTab/PortsLineageView/ PortsLineageView.types.ts; ui:components/Entity/EntityLineage/ CustomNode.utils.tsx; ui:utils/ EntityNameUtils.ts

## PortNode.component.tsx
- 설명: 데이터 제품 포트 lineage 의 React Flow 노드. port 에서 entityType 을 빼고 type 으로 바꿔 LineageNodeLabelV1 의 node 로 넘긴다. 입력 포트는 오른쪽 source Handle, 출력 포트는 왼쪽 target Handle 을 둔다. PortsLineageView 가 portNode 타입으로 렌더한다.
- 이 파일을 씀 (1): ui:components/DataProducts/InputOutputPortsTab/PortsLineageView/ PortsLineageView.component.tsx
- 이 파일이 씀 (3): ui:components/DataProducts/InputOutputPortsTab/PortsLineageView/ PortsLineageView.types.ts; ui:components/Entity/EntityLineage/ CustomNode.utils.tsx, LineageNodeLabelV1.tsx

## PortsLineageView.component.tsx
- 설명: 데이터 제품과 입력/출력 포트를 React Flow 로 배치하는 컴포넌트. buildNodesAndEdges 가 포트마다 portNode 노드와 smoothstep 엣지를 만들고 data.port 에 _source 를 넣는다. InputOutputPortsTab 이 ReactFlowProvider 안에서 렌더한다.
- 이 파일을 씀 (1): ui:components/DataProducts/InputOutputPortsTab/ InputOutputPortsTab.component.tsx
- 이 파일이 씀 (9): ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ Maximize01.tsx, Minimize01.tsx; ui:components/DataProducts/InputOutputPortsTab/PortsLineageView/ DataProductNode.component.tsx, PortNode.component.tsx, PortsLineageView.types.ts; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:utils/ EntityNameUtils.ts

## PortsLineageView.types.ts
- 이 파일을 씀 (3): ui:components/DataProducts/InputOutputPortsTab/PortsLineageView/ DataProductNode.component.tsx, PortNode.component.tsx, PortsLineageView.component.tsx
- 이 파일이 씀 (1): ui:components/SearchedData/ SearchedData.interface.ts
- 쓰는 스키마 (1): schema:entity/domains/ dataProduct.json
