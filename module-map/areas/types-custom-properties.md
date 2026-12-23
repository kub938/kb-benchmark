# 영역: types-custom-properties

Entity types and custom properties.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 2개 (폴더 전체 187개): CustomPropertyReferences.java, TypeRepository.java
- 이어진 모듈: service:, service:util, schema:type, service:exception

## service:resources/types
엔티티 타입과 사용자 정의 속성(Type)을 관리하는 REST API. TypeResource 가 타입 목록, 조회, 생성, 설명 수정, 삭제를 처리하고 TypeMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TypeResource.java); 새 이름: getWorkflowTriggerFields, getApprovalEnforcedEntityTypes, getEntityLifecycleStages, lifecycleOf
- 이어진 모듈: service:jdbi3, service:, service:util, schema:type

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, ChildFieldResolver, 정리 작업(EntityRelationshipCleanup), CSV·삭제·이동 메시지, URL 검증과 설명 새니타이저를 둔다.
- 이 영역의 파일 1개 (폴더 전체 92개): SchemaFieldExtractor.java
- 이어진 모듈: service:jdbi3, schema:type, service:resources/types, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception
