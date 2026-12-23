# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/drive

드라이브 서비스 REST API. DriveServiceResource 가 서비스의 목록·조회·생성·수정·복원·버전 조회와 테스트 연결 결과 추가를 처리하고 Mapper 가 변환한다.

## DriveServiceMapper.java
- 이 파일을 씀 (1): service:resources/services/drive/ DriveServiceResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/services/ createDriveService.json; schema:entity/services/ driveService.json

## DriveServiceResource.java
- 이 파일을 씀 (1): service:jdbi3/ DriveServiceRepository.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ DriveServiceRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/drive/ DriveServiceMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (10): schema:api/data/ restoreEntity.json; schema:api/services/ createDriveService.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ driveService.json, serviceType.json; schema:entity/services/connections/ testConnectionResult.json; schema:type/ changeEvent.json, csvImportResult.json, entityHistory.json, include.json
