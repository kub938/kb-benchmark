# 영역: ui-rest

서버 REST API 를 호출하는 UI 의 요청 함수 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:rest
백엔드 REST 호출 모듈 모음. 엔티티별 API(tableAPI, glossaryAPI, tagAPI 등), 검색, KPI, 인증, 계약, 알림, 페르소나 호출과 axiosClient 를 둔다.
- 파일 89개
- 이어진 모듈: ui:utils, schema:type, schema:api/data, ui:interface

## ui:rest/queries
엔티티를 FQN 으로 가져오는 React Query 공용 코드. 테이블, 대시보드, 용어집, 태그, 도메인 등의 queryKey, queryFn, prefetch 함수가 있다.
- 파일 23개
- 이어진 모듈: ui:rest, ui:enums, schema:entity/data, schema:type
