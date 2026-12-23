# 영역: ui-constants

UI 전반에서 쓰는 상수 값과 설정 목록을 정의한 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:constants
UI 전체에서 쓰는 상수 모음. 검색 필터, 알림, 데이터 인사이트, 데이터 품질, 용어집, 라우터 경로(router.constants), 설정 메뉴, 서비스 상수와 더미 데이터를 담는다.
- 파일 101개
- 이어진 모듈: ui:utils, ui:enums, ui:rest, schema:entity/data

## ui:constants/discovery
지식 그래프 화면의 상수. 확대/축소 범위, 노드 크기, 패널 너비, 내보내기 형식과 RDF 노드 URI에서 엔티티 ID를 뽑는 정규식이 있다.
- 파일 1개
- 이어진 모듈: ui:components/discovery/knowledge-graph, ui:components/OntologyExplorer, ui:hooks/discovery/knowledge-graph, ui:rest
