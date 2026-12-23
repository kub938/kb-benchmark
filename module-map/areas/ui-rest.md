# 영역: ui-rest

서버 REST API 를 호출하는 UI 의 요청 함수 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:rest
UI 의 REST API 클라이언트 모음. KpiAPI, DataInsightAPI, 알림, 계약, 도메인, 데이터 제품, 테이블, 용어집, 온톨로지, 작업 등 엔드포인트별 호출 함수와 axios 설정을 가진다.
- 파일 92개
- 이어진 모듈: ui:utils, schema:type, schema:api/data, ui:interface

## ui:rest/queries
React Query 용 엔티티 조회 쿼리 정의. 테이블, 대시보드, 토픽, 도메인, 용어집 용어 등의 queryKey, queryFn 과 prefetch 함수를 FQN 기준으로 제공한다.
- 파일 24개
- 이어진 모듈: ui:rest, ui:enums, schema:entity/data, schema:type
