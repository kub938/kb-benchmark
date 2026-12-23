# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/security

보안 서비스(SecurityService)를 관리하는 REST API. SecurityServiceResource 가 서비스 유형을 추출하고 nullifyConnection 으로 연결 정보를 가리며 SecurityServiceMapper 가 엔티티로 바꾼다.

## SecurityServiceMapper.java
- 이 파일을 씀 (1): service:resources/services/security/ SecurityServiceResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/services/ createSecurityService.json; schema:entity/services/ securityService.json

## SecurityServiceResource.java
- 이 파일을 씀 (1): service:jdbi3/ SecurityServiceRepository.java
- 이 파일이 씀 (12): service:/ Entity.java; service:jdbi3/ SecurityServiceRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/security/ SecurityServiceMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; service:util/ CSVExportResponse.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (10): schema:api/data/ restoreEntity.json; schema:api/services/ createSecurityService.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ securityService.json, serviceType.json; schema:entity/services/connections/ testConnectionResult.json; schema:type/ changeEvent.json, csvImportResult.json, entityHistory.json, include.json
