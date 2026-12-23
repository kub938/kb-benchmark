# 영역: ontology-rdf

온톨로지 탐색기 OntologyExplorer 의 G6 그래프, 훅, 그래프 변환 유틸을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/OntologyExplorer
온톨로지 탐색기·스튜디오 화면. 용어 관계 그래프(OntologyGraphG6), AI 도우미, 일괄 작성, 가져오기·내보내기, 용어 편집, 쿼리 콘솔, 라이브러리를 둔다.
- 파일 66개
- 이어진 모듈: ui-core:icons, ui-core:components/base/buttons, ui:utils, schema:entity/data

## ui:components/OntologyExplorer/hooks
온톨로지 탐색기용 훅 모음. useOntologyExplorer, useOntologyGraph(G6 레이아웃), useGraphData, useOntologyEditLease, useOntologyBulkJobs 등이 있다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(useGraphData.ts, useOntologyAiCapability.ts, useOntologyGraph.ts); 새 이름: canEndRelationship
- 이어진 모듈: ui:components/OntologyExplorer, ui:components/OntologyExplorer/utils, schema:entity/data, ui:rest

## ui:components/OntologyExplorer/utils
온톨로지 탐색기의 그래프 유틸리티. graphBuilders 가 노드와 엣지를 만들고 레이아웃, 스타일, 검색 강조, 관계 유형 색, 내보내기 병합(mergeOntologyExports)을 맡는다.
- 파일 15개
- 이어진 모듈: ui:components/OntologyExplorer, ui:components/OntologyExplorer/hooks, schema:entity/data, schema:type

## ui:components/SparqlQueryConsole
SPARQL 질의 콘솔. SparqlQueryConsole 이 편집기, 형식과 추론 옵션, 결과 표, 샘플과 저장된 질의를 제공하고 기본 접두어를 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SparqlQueryConsole.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:icons, ui:hooks, ui:utils

## ui:components/discovery/knowledge-graph
지식 그래프 화면. KnowledgeGraph 캔버스와 도구 모음, 범례, 푸터, 상세 목록, 그룹 인스펙터, 보기 컨트롤, 빈 상태와 관계 상세 패널을 구성한다.
- 파일 16개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 12개 바뀜(KnowledgeGraph.tsx, KnowledgeGraphBands.tsx, KnowledgeGraphDetailButtons.tsx, KnowledgeGraphDetails.tsx, KnowledgeGraphGroupInspector.tsx, KnowledgeGraphInspectorParts.tsx 외 6개); 새 이름: InspectorIdentityCard, InspectorKeyValue, InspectorGapNote, InspectorRelationshipRow; 없어진 이름: InspectorRow
- 이어진 모듈: ui:utils/discovery/knowledge-graph, ui-core:icons, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/discovery/knowledge-graph/GraphElements
지식 그래프 노드 렌더링. CustomNode 와 getNodeIcon, getNodeTypeLabel, NODE_ICONS 가 엔티티 유형별 아이콘과 이름을 정한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomNode.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/discovery/knowledge-graph, ui-core:components/base/box, ui-core:components/base/buttons

## ui:pages/SparqlPlayground
SPARQL 쿼리 플레이그라운드 페이지. SparqlPlayground.component 가 쿼리를 입력해 RDF 저장소에 실행하고 추론 수준을 골라 결과를 보여 준다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/badges, ui-core:components/base/card, ui-core:components/foundations, ui-core:icons
