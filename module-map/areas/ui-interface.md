# 영역: ui-interface

UI 에서 쓰는 TypeScript 인터페이스 정의 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:interface
UI 전반에서 쓰는 TypeScript 인터페이스 모음. 검색 소스 타입(search.interface), 리니지, 쿼리 필터, 워크플로우 빌더, 지식 센터, 데이터 인사이트, 서비스, 스토어 타입을 정의한다.
- 파일 28개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(WorkflowTypes.interface.ts, app-plugin.interface.ts, knowledge-center.interface.ts, lineage.interface.ts, queryFilter.interface.ts, search.interface.ts 외 3개); 새 이름: EsRegexp, EsMatchPhrase, SearchIndexValue, SearchSourceFields
- 이어진 모듈: ui:utils, ui:rest, schema:entity/data, schema:entity/services

## ui:interface/common
페이지 단위 목록 응답을 나타내는 PagingResponse 인터페이스.
- 파일 1개
- 이어진 모듈: schema:type, ui:rest

## ui:interface/data-contract
데이터 계약 결과 조회에 쓰는 ContractAllResult, ContractResultFilter 인터페이스.
- 파일 1개
- 이어진 모듈: schema:entity/datacontract, schema:type, ui:rest

## ui:interface/discovery
지식 그래프와 탐색 화면의 타입. 노드, 간선, 표현 방식 타입과 RDF 관계를 여섯 분류로 접는 classifyRelation, getRelationStyle 함수가 있다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(knowledge-graph-relations.interface.ts, knowledge-graph.interface.ts); 새 이름: RELATION_LABEL_KEYS, getRelationLabelKey
- 이어진 모듈: ui:hooks/discovery/knowledge-graph, ui:components/discovery/knowledge-graph, ui:utils, ui:components/discovery/knowledge-graph/GraphElements

## ui:interface/entity
엔티티 관련 응답 타입. 비동기 삭제(AsyncDeleteResponse), CSV 내보내기/가져오기 응답, 차트 타입, 투표(QueryVote) 인터페이스가 있다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(csv.interface.ts); 새 이름: CSVImportAsyncWebsocketResponse, CSVImportAsyncJob, CSVImportJobType
- 이어진 모듈: ui:rest, ui:components/ContextCenter/ArticleDetailHeader, ui:components/DataAssets/DataAssetsHeader, ui:components/DataProducts/DataProductsDetailsPage

## ui:interface/governance
용어집 용어 이동 웹소켓 응답을 나타내는 MoveGlossaryTermWebsocketResponse 인터페이스.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(glossary.interface.ts); 새 이름: MoveGlossaryTermResponse
- 이어진 모듈: ui:components/Modals/ChangeParentHierarchy, ui:rest

## ui:interface/governance/ontology
온톨로지 개념 바인딩의 타입 정의. BindingSnapshot, ReplaceAsset, RemoveAsset, BindingRead, BindingWriteOutcome 등 자산 바인딩 읽기·쓰기 결과 인터페이스다.
- 파일 1개
- 이어진 모듈: schema:type, schema:api/data, ui:components/OntologyExplorer, ui:rest

## ui:interface/observability
옵저버빌리티 관련 인터페이스 정의. 알림 폼 훅의 옵션과 반환 타입(UseAlertFormDataReturn 등), 데이터 품질 대시보드 차트 필터 DataQualityDashboardChartFilters 를 담는다.
- 파일 2개
- 이어진 모듈: ui:enums, ui:hooks/observability/alerts, ui:utils, schema:entity/events

## ui:interface/platform
플랫폼 공통 타입. 데이터 인사이트 최근 실행, 사용량 제한(LimitConfig), 규칙 적용(EntityRule), 서비스 페이지 데이터 인터페이스.
- 파일 4개
- 이어진 모듈: schema:entity/data, ui:rest, ui:components/integration/ConnectionServiceDetailsPage, ui:pages/ServiceVersionPage
