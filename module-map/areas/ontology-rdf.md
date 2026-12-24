# 영역: ontology-rdf

온톨로지 탐색기 OntologyExplorer 의 G6 그래프, 훅, 그래프 변환 유틸을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/OntologyExplorer
온톨로지 탐색 화면 OntologyExplorer. G6 그래프(OntologyGraphG6), 필터 툴바, 그래프 설정과 내보내기 패널, 노드 관계 패널, 색과 관계 상수를 둔다.
- 파일 13개
- 이어진 모듈: ui:components/OntologyExplorer/utils, ui:components/OntologyExplorer/hooks, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/OntologyExplorer/hooks
온톨로지 탐색기 훅. useOntologyExplorer, useOntologyGraph(G6 레이아웃), useGraphDataBuilder(mergeEdges), useOntologyGraphDerived 를 둔다.
- 파일 4개
- 이어진 모듈: ui:components/OntologyExplorer/utils, ui:components/OntologyExplorer, ui:rest, ui:utils

## ui:components/OntologyExplorer/utils
온톨로지 그래프 유틸. graphBuilders 의 그래프 변환, hierarchyGraphBuilder, 레이아웃 계산, graphStyles, 검색 강조 computeGraphSearchHighlight, 텍스트 측정을 둔다.
- 파일 10개
- 이어진 모듈: ui:components/OntologyExplorer, ui:components/OntologyExplorer/hooks, schema:entity/data, schema:type
