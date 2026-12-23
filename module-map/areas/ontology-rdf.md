# 영역: ontology-rdf

온톨로지 탐색기 OntologyExplorer 의 G6 그래프, 훅, 그래프 변환 유틸을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/OntologyExplorer
온톨로지 스튜디오(OntologyExplorer). 용어 관계 그래프, 편집 인스펙터, AI 어시스턴트, 대량 작성, 라이브러리, SPARQL 질의 화면과 관련 유틸을 모은다.
- 파일 64개
- 이어진 모듈: ui-core:components/base/buttons, schema:entity/data, schema:api/data, ui:utils

## ui:components/OntologyExplorer/hooks
온톨로지 탐색기용 훅 모음. useOntologyExplorer, useOntologyGraph(G6 레이아웃), useGraphData, useOntologyEditLease, useOntologyBulkJobs 등이 있다.
- 파일 9개
- 이어진 모듈: ui:components/OntologyExplorer, ui:components/OntologyExplorer/utils, schema:entity/data, ui:rest

## ui:components/OntologyExplorer/utils
온톨로지 그래프 유틸. graphBuilders, 계층 그래프(hierarchyGraphBuilder), 레이아웃, 스타일, 관계 유형 색상, ontologyExportMerge 와 텍스트 측정이 있다.
- 파일 15개
- 이어진 모듈: ui:components/OntologyExplorer, ui:components/OntologyExplorer/hooks, schema:entity/data, schema:type

## ui:components/SparqlQueryConsole
SPARQL 질의 콘솔. SparqlQueryConsole 이 편집기, 형식과 추론 옵션, 결과 표, 샘플과 저장된 질의를 제공하고 기본 접두어를 정의한다.
- 파일 2개
- 이어진 모듈: ui-core:components/base/buttons, ui:hooks, ui:pages/SparqlPlayground, ui:utils

## ui:components/discovery/knowledge-graph
지식 그래프 화면. KnowledgeGraph 캔버스와 도구 모음, 범례, 푸터, 상세 목록, 그룹 인스펙터, 보기 컨트롤, 빈 상태와 관계 상세 패널을 구성한다.
- 파일 16개
- 이어진 모듈: ui:utils/discovery/knowledge-graph, ui-core:components/foundations, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/discovery/knowledge-graph/GraphElements
지식 그래프 노드 렌더링. CustomNode 와 getNodeIcon, getNodeTypeLabel, NODE_ICONS 가 엔티티 유형별 아이콘과 이름을 정한다.
- 파일 1개
- 이어진 모듈: ui:components/discovery/knowledge-graph, ui-core:components/base/box, ui-core:components/base/buttons, ui:interface/discovery

## ui:pages/SparqlPlayground
RDF 지식 그래프에 SPARQL 질의를 실행해 보는 SparqlPlayground 페이지 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:components/SparqlQueryConsole, ui-core:components/base/badges, ui-core:components/base/card, ui-core:components/foundations
