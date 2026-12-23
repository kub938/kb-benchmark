# 영역: ui-rest

서버 REST API 를 호출하는 UI 의 요청 함수 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:rest
서버 REST API 클라이언트 모듈. KpiAPI, tasksAPI, activityAPI, glossaryAPI, tableAPI, lineageAPI, userAPI 등 엔티티별 호출 함수와 axios 인터셉터를 둔다.
- 파일 95개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(lineageAPI.ts, serviceAPI.ts); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:api/data, ui:interface

## ui:rest/queries
React Query 용 엔티티 조회 모듈. 테이블, 대시보드, 도메인, 태그, 용어집 용어 등을 FQN 으로 가져오는 queryKey, queryFn, prefetch 함수와 기본 fields 상수를 정의한다.
- 파일 26개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(glossaryTermQuery.ts); 이름은 그대로
- 이어진 모듈: ui:rest, ui:enums, schema:entity/data, schema:type
