# 영역: types-custom-properties

Entity types and custom properties.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 1개 (폴더 전체 142개): TypeRepository.java
- 이어진 모듈: service:util, schema:type, service:, service:resources/types

## service:resources/types
엔티티 타입과 사용자 정의 속성(Type)을 관리하는 REST API. TypeResource 가 타입 목록, 조회, 생성, 설명 수정, 삭제를 처리하고 TypeMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- 이어진 모듈: service:, service:jdbi3, service:util, schema:type

## service:util
서버 공통 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, JsonPatchUtils, DescriptionSanitizer, 고아 데이터 정리, CSV 가져오기·내보내기 메시지 모델을 담는다.
- 이 영역의 파일 1개 (폴더 전체 85개): SchemaFieldExtractor.java
- 이어진 모듈: schema:type, service:jdbi3, service:resources/types, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception
