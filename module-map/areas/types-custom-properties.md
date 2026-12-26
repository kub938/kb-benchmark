# 영역: types-custom-properties

Entity types and custom properties.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, DataContractRepository 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡고 DataContractInheritedResultsCleanup 이 상속된 계약 결과를 정리한다.
- 이 영역의 파일 2개 (폴더 전체 224개): CustomPropertyReferences.java, TypeRepository.java
- 이어진 모듈: service:, service:util, schema:type, service:exception

## service:resources/types
엔티티 타입과 사용자 정의 속성(Type)을 관리하는 REST API. TypeResource 가 타입 목록, 조회, 생성, 설명 수정, 삭제를 처리하고 TypeMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TypeResource.java); 새 이름: getWorkflowTriggerFields, getApprovalEnforcedEntityTypes, getEntityLifecycleStages, lifecycleOf, getRequestableStages, authorizeTypeRead
- 이어진 모듈: service:jdbi3, service:, service:util, schema:type

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 ODCSConverter, ODPSConverter 같은 데이터 계약 형식 변환기와 엔티티 관계 정리, 파티션 관리, CSV 메시지 모델이 있다.
- 이 영역의 파일 1개 (폴더 전체 104개): SchemaFieldExtractor.java
- 이어진 모듈: service:jdbi3, schema:type, service:resources/types, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception
