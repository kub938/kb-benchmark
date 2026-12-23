# 영역: databases

Databases, schemas, tables, stored procedures.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티 저장소 계층. EntityRepository 와 엔티티별 Repository, CollectionDAO 와 DAO 인터페이스가 DB 조회와 저장을 맡고, 태그 적용과 컬럼, 활동 스트림, 리니지, 컨텍스트 메모리를 처리한다.
- 이 영역의 파일 6개 (폴더 전체 211개): DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, StoredProcedureRepository.java, TableMetadataLoader.java, TableRepository.java
- 이어진 모듈: schema:type, service:util, openmetadata-service/src/main/java/org/openmetadata/csv, schema:entity/data

## service:resources/databases
데이터베이스, 스키마, 테이블, 저장 프로시저 REST API. TableResource 가 테이블·컬럼·프로파일을 다루고, DatabaseUtil 이 컬럼 제약과 데이터 타입을 검증한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(DatabaseResource.java, DatabaseSchemaResource.java, DatabaseUtil.java, StoredProcedureResource.java, TableMapper.java, TableResource.java); 새 이름: viewFilteredReferenceFields, viewFilteredReferenceFields, validateTableSharding, parseShardDate, authorizeEntityRelationshipRoot, readableColumnFields, readableColumnSearchFields
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, service:

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 이 영역의 파일 1개 (폴더 전체 102개): TableUtil.java
- 이어진 모듈: schema:entity/data
