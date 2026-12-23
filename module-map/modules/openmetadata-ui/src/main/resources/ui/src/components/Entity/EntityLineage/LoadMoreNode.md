# openmetadata-ui/src/main/resources/ui/src/components/Entity/EntityLineage/LoadMoreNode

리니지 그래프에서 숨겨진 노드를 더 불러오는 LoadMoreNode 컴포넌트. 노드 목록 끝에 '더 보기' 형태로 표시된다.

## LoadMoreNode.tsx
- 설명: 'Load more' 노드를 그리는 React Flow 커스텀 노드. 좌우 핸들과 node.displayName 만 렌더하며 위치나 정렬은 정하지 않는다. EntityLineageUtils.tsx 의 nodeTypes 에 'load-more' 로 등록되어 있다.
- 이 파일을 씀 (1): ui:utils/ EntityLineageUtils.tsx
