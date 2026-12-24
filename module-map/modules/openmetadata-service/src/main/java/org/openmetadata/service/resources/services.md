# openmetadata-service/src/main/java/org/openmetadata/service/resources/services

서비스 리소스 공통 기반. ServiceEntityResource 가 연결 설정의 복호화와 마스킹 해제를 맡고 ServicesOverviewResource 가 서비스 유형 전반의 개요를 조회한다.

## ServiceEntityResource.java
- 이 파일을 씀 (13): service:resources/services/apiservices/ APIServiceResource.java; service:resources/services/dashboard/ DashboardServiceResource.java; service:resources/services/database/ DatabaseServiceResource.java; service:resources/services/drive/ DriveServiceResource.java; service:resources/services/llm/ LLMServiceResource.java; service:resources/services/mcp/ McpServiceResource.java; service:resources/services/messaging/ MessagingServiceResource.java; service:resources/services/metadata/ MetadataServiceResource.java; service:resources/services/mlmodel/ MlModelServiceResource.java; service:resources/services/pipeline/ PipelineServiceResource.java; service:resources/services/searchIndexes/ SearchServiceResource.java; service:resources/services/security/ SecurityServiceResource.java; service:resources/services/storage/ StorageServiceResource.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ InvalidServiceConnectionException.java; service:jdbi3/ ListFilter.java, ServiceEntityRepository.java; service:limits/ Limits.java; service:resources/ EntityResource.java; service:secrets/ SecretsManager.java, SecretsManagerFactory.java, SecretsUtil.java; service:secrets/masker/ EntityMaskerFactory.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceConnectionEntityInterface.java, ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (3): schema:entity/services/ serviceType.json; schema:type/ entityReference.json, include.json

## ServicesOverviewResource.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ServiceHealthProvider.java, ServicesOverviewRepository.java, ServicesOverviewRequest.java; service:resources/ Collection.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (5): schema:api/services/ servicesOverview.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ basic.json, entityReference.json, include.json
- API (1): ui:rest/ serviceAPI.ts
