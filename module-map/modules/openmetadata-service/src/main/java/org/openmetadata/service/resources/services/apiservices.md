# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/apiservices

API 서비스 REST API. APIServiceResource 가 API 서비스의 목록·조회·생성·수정·삭제와 테스트 연결 결과 추가를 처리하고 APIServiceMapper 가 변환한다.

## APIServiceMapper.java
- 이 파일을 씀 (1): service:resources/services/apiservices/ APIServiceResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/services/ createApiService.json; schema:entity/services/ apiService.json

## APIServiceResource.java
- 이 파일을 씀 (1): service:jdbi3/ APIServiceRepository.java
- 이 파일이 씀 (12): service:/ Entity.java; service:jdbi3/ APIServiceRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/apiservices/ APIServiceMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java, ResultList.java
- 쓰는 스키마 (9): schema:api/data/ restoreEntity.json; schema:api/services/ createApiService.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ apiService.json, serviceType.json; schema:entity/services/connections/ testConnectionResult.json; schema:type/ changeEvent.json, entityHistory.json, include.json
