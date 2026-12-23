# 영역: databases

Databases, schemas, tables, stored procedures.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
jdbi3 저장소 계층. EntityRepository 와 테이블·대시보드·용어집·태그·KPI 등 엔티티별 Repository, CollectionDAO, ListFilter 가 DB 저장과 조회, 필드 채우기를 맡는다.
- 이 영역의 파일 6개 (폴더 전체 201개): DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, StoredProcedureRepository.java, TableMetadataLoader.java, TableRepository.java
- 이어진 모듈: schema:type, openmetadata-service/src/main/java/org/openmetadata/csv, service:util, schema:entity/data

## service:resources/databases
데이터베이스, 스키마, 테이블, 저장 프로시저 REST API. TableResource 가 테이블·컬럼·프로파일을 다루고, DatabaseUtil 이 컬럼 제약과 데이터 타입을 검증한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(DatabaseResource.java, DatabaseSchemaResource.java, StoredProcedureResource.java, TableMapper.java, TableResource.java); 새 이름: authorizeEntityRelationshipRoot
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, service:

## service:util
서버 공용 유틸. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, DescriptionSanitizer, ChildFieldResolver, FlowableCleanup, OutboundUrlPolicy, ODCSConverter 등이 있다.
- 이 영역의 파일 1개 (폴더 전체 93개): TableUtil.java
- 이어진 모듈: schema:entity/data
