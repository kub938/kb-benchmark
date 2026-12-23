# 영역: databases

Databases, schemas, tables, stored procedures.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 6개 (폴더 전체 187개): DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, StoredProcedureRepository.java, TableMetadataLoader.java, TableRepository.java
- 이어진 모듈: schema:type, openmetadata-service/src/main/java/org/openmetadata/csv, service:util, schema:entity/data

## service:resources/databases
데이터베이스, 스키마, 테이블, 저장 프로시저 REST API. TableResource 가 테이블·컬럼·프로파일을 다루고, DatabaseUtil 이 컬럼 제약과 데이터 타입을 검증한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(DatabaseResource.java, DatabaseSchemaResource.java, StoredProcedureResource.java, TableMapper.java, TableResource.java); 새 이름: authorizeEntityRelationshipRoot
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, service:

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, ChildFieldResolver, 정리 작업(EntityRelationshipCleanup), CSV·삭제·이동 메시지, URL 검증과 설명 새니타이저를 둔다.
- 이 영역의 파일 1개 (폴더 전체 92개): TableUtil.java
- 이어진 모듈: schema:entity/data
