# 영역: databases

Databases, schemas, tables, stored procedures.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 5개 (폴더 전체 142개): DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, StoredProcedureRepository.java, TableRepository.java
- 이어진 모듈: schema:type, openmetadata-service/src/main/java/org/openmetadata/csv, service:util, schema:entity/data

## service:resources/databases
데이터베이스, 스키마, 테이블, 저장 프로시저 REST API. TableResource 가 테이블·컬럼·프로파일을 다루고, DatabaseUtil 이 컬럼 제약과 데이터 타입을 검증한다.
- 파일 10개
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, service:

## service:util
서버 공통 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, JsonPatchUtils, DescriptionSanitizer, 고아 데이터 정리, CSV 가져오기·내보내기 메시지 모델을 담는다.
- 이 영역의 파일 1개 (폴더 전체 85개): TableUtil.java
- 이어진 모듈: schema:entity/data
