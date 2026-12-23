# 영역: ui-rest

서버 REST API 를 부르는 UI 클라이언트 함수와, FQN 으로 엔티티를 조회하는 react-query 키·함수 모음.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:rest
서버 REST API 를 호출하는 클라이언트 함수 모음. 엔티티별 조회·수정(getKPIByName, getDomainByName 등)과 etagInterceptor 를 담는다.
- 파일 82개
- 이어진 모듈: ui:utils, schema:type, ui:interface, schema:entity/data

## ui:rest/queries
엔티티를 FQN 으로 한 건 조회하는 react-query 키와 함수 모음. tableQueryFn, prefetchTableByFqn 처럼 엔티티별 prefetch 를 제공한다.
- 파일 22개
- 이어진 모듈: ui:rest, ui:enums, schema:entity/data, schema:type
