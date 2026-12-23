# 영역: ui-rest

서버 REST API 를 호출하는 UI 의 요청 함수 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:rest
서버 REST API 호출 모듈. 엔티티별 조회·수정·삭제·버전·팔로워·투표 함수와 알림, KPI, 페르소나, 계약, 감사 로그, 인증, 컨텍스트 메모리, 데이터 품질 등의 axios 클라이언트를 둔다.
- 파일 93개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(dataProductAPI.ts); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:api/data, ui:interface

## ui:rest/queries
React Query 용 엔티티 조회 모듈. 테이블, 대시보드, 도메인, 태그, 용어집 용어 등을 FQN 으로 가져오는 queryKey, queryFn, prefetch 함수와 기본 fields 상수를 정의한다.
- 파일 26개
- 이어진 모듈: ui:rest, ui:enums, schema:entity/data, schema:type
