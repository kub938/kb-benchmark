# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/database

데이터베이스 서비스 REST API. DatabaseServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 Mapper 가 변환한다.

## DatabaseServiceMapper.java
- 이 파일을 씀 (1): service:resources/services/database/ DatabaseServiceResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/services/ createDatabaseService.json; schema:entity/services/ databaseService.json

## DatabaseServiceResource.java
- 이 파일을 씀 (1): service:jdbi3/ DatabaseServiceRepository.java
- 이 파일이 씀 (12): service:/ Entity.java; service:jdbi3/ DatabaseServiceRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/database/ DatabaseServiceMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; service:util/ CSVExportResponse.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (10): schema:api/data/ restoreEntity.json; schema:api/services/ createDatabaseService.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ databaseService.json, serviceType.json; schema:entity/services/connections/ testConnectionResult.json; schema:type/ changeEvent.json, csvImportResult.json, entityHistory.json, include.json
- API (1): ui:rest/ serviceAPI.ts
