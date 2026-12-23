# 영역: ui-rest

서버 REST API 를 호출하는 UI 의 요청 함수 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:rest
백엔드 REST API 호출 함수 모음. 엔티티별 조회, 수정, 팔로우, 버전, CSV 가져오기, 데이터 인사이트, KPI, 용어집, 계약 API 와 etagInterceptor 를 둔다.
- 파일 82개
- 이어진 모듈: ui:utils, schema:type, ui:interface, schema:entity/data

## ui:rest/queries
엔티티를 FQN 으로 조회하는 react-query 키, 쿼리 함수, prefetch 모음. 테이블, 대시보드, 용어집, 도메인, 태그 등의 기본 조회 필드를 정한다.
- 파일 22개
- 이어진 모듈: ui:rest, ui:enums, schema:entity/data, schema:type
