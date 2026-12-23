# 영역: ui-rest

서버 REST API 를 호출하는 UI 의 요청 함수 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:rest
서버 REST API 호출 함수 모음. axiosClient 와 interceptor, 엔티티별 API(tableAPI, userAPI, glossaryAPI, KpiAPI, alertsAPI, dataProductAPI, domainAPI, tasksAPI 등)를 담는다.
- 파일 91개
- 이어진 모듈: ui:utils, schema:type, schema:api/data, ui:interface

## ui:rest/queries
React Query 용 엔티티 조회 쿼리 정의. 테이블, 대시보드, 토픽, 도메인, 용어집 용어 등의 queryKey, queryFn 과 prefetch 함수를 FQN 기준으로 제공한다.
- 파일 24개
- 이어진 모듈: ui:rest, ui:enums, schema:entity/data, schema:type
