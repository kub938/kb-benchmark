# 영역: ontology-rdf

온톨로지 탐색기 OntologyExplorer 의 G6 그래프, 훅, 그래프 변환 유틸을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/OntologyExplorer
온톨로지 탐색기 화면. OntologyExplorer 가 용어 관계 그래프(G6)를 그리고 관계 편집, 데이터 자산 연결, 설정·내보내기 패널, 관계 유형 선택(RelationshipTypePicker)을 제공한다.
- 파일 26개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(GraphSettingsPanel.tsx, OntologyAuthoringInspector.tsx, OntologyDataAssetPicker.tsx, OntologyEntityPanel.tsx, OntologyExplorer.constants.ts, OntologyExplorer.tsx 외 3개); 새 이름: ONTOLOGY_GRAPH_PAGE_SIZE
- 이어진 모듈: ui-core:icons, ui:components/OntologyExplorer/utils, ui-core:components/base/buttons, ui:utils

## ui:components/OntologyExplorer/hooks
온톨로지 탐색기의 훅. useOntologyExplorer, useGraphData, useOntologyGraph 가 그래프 데이터 구성, G6 렌더링, 편집(useOntologyGraphEdit), 용어 상세 조회를 맡는다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui:components/OntologyExplorer/utils, ui:components/OntologyExplorer, schema:entity/data, ui:rest

## ui:components/OntologyExplorer/utils
온톨로지 그래프 유틸리티. 그래프 구성(graphBuilders), 레이아웃과 라우팅, 스타일, 충돌 하이라이트(conflictHighlight), 검색 하이라이트, 관계 유형 색상·카디널리티 계산을 담는다.
- 파일 21개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui:components/OntologyExplorer, ui:components/OntologyExplorer/hooks, schema:entity/data, schema:type

## ui:components/SparqlQueryConsole
SPARQL 질의 콘솔. SparqlQueryConsole 이 편집기, 형식과 추론 옵션, 결과 표, 샘플과 저장된 질의를 제공하고 기본 접두어를 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SparqlQueryConsole.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:icons, ui:hooks, ui:utils

## ui:components/discovery/knowledge-graph
지식 그래프 화면 KnowledgeGraph. 그래프 밴드, 도구 모음, 범례, 푸터, 노드·그룹 인스펙터, 상세 표(KnowledgeGraphDetails), 관계 묶음 문장과 빈 상태를 담당한다.
- 파일 21개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(KnowledgeGraph.tsx, KnowledgeGraphDetailButtons.tsx, KnowledgeGraphDetails.tsx, KnowledgeGraphInspectorParts.tsx, KnowledgeGraphOverlays.tsx, KnowledgeGraphToolbar.tsx 외 1개); 이름은 그대로
- 이어진 모듈: ui:utils/discovery/knowledge-graph, ui-core:icons, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/discovery/knowledge-graph/GraphElements
지식 그래프의 노드 요소. CustomNode 가 엔티티 유형별 아이콘과 라벨을 정하고 MemberVisual 이 구성원 아이콘을 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomNode.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/discovery/knowledge-graph, ui-core:components/base/avatar, ui:interface/discovery

## ui:components/governance/ontology/OntologyIriInput
온톨로지 IRI 입력 컴포넌트의 타입과 유틸. 옵션의 보조 텍스트(optionSupportingText)와 가운데 줄임(truncateMiddle), 라벨 속성을 만든다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:components/OntologyExplorer

## ui:context/OntologyDraft
온톨로지 초안 작업의 React 컨텍스트 OntologyDraftContext.
- 파일 1개
- 이어진 모듈: ui:hooks/governance/ontology

## ui:pages/SparqlPlayground
SPARQL 쿼리 플레이그라운드 페이지. SparqlPlayground.component 가 쿼리를 입력해 RDF 저장소에 실행하고 추론 수준을 골라 결과를 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SparqlPlayground.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/card, ui-core:components/foundations, ui-core:icons, ui:components/AppRouter

## ui:pages/governance/ontology/OntologyExplorerPage
온톨로지 탐색기 페이지. OntologyExplorerPage 가 온톨로지 그래프를 탐색하는 화면과 용어집 개수 같은 통계 행을 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(OntologyExplorerPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/foundations, ui:components/common/HeaderBreadcrumb, ui-core:components/application/page-header, ui-core:components/base/box
