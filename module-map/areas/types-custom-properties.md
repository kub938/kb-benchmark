# 영역: types-custom-properties

Entity types and custom properties.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 1개 (폴더 전체 175개): TypeRepository.java
- 이어진 모듈: service:util, schema:type, service:, service:jobs

## service:resources/types
엔티티 타입과 사용자 정의 속성(Type)을 관리하는 REST API. TypeResource 가 타입 목록, 조회, 생성, 설명 수정, 삭제를 처리하고 TypeMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- 이어진 모듈: service:, service:jdbi3, service:util, schema:type

## service:util
서버 공용 유틸리티 모음. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, 고아 관계 정리, CSV 가져오기·내보내기 메시지, 외부 URL 정책 등이 있다.
- 이 영역의 파일 1개 (폴더 전체 90개): SchemaFieldExtractor.java
- 이어진 모듈: service:jdbi3, schema:type, service:resources/types, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception
