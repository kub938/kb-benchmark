# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/storage

스토리지 서비스(StorageService)를 관리하는 REST API. StorageServiceResource 가 목록, 버전, 팔로워, 연결 테스트 결과를 처리하고 StorageServiceMapper 가 요청을 엔티티로 바꾼다.

## StorageServiceMapper.java
- 이 파일을 씀 (1): service:resources/services/storage/ StorageServiceResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/services/ createStorageService.json; schema:entity/services/ storageService.json

## StorageServiceResource.java
- 이 파일을 씀 (1): service:jdbi3/ StorageServiceRepository.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ StorageServiceRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/storage/ StorageServiceMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (10): schema:api/data/ restoreEntity.json; schema:api/services/ createStorageService.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ databaseService.json, serviceType.json, storageService.json; schema:entity/services/connections/ testConnectionResult.json; schema:type/ changeEvent.json, entityHistory.json, include.json
