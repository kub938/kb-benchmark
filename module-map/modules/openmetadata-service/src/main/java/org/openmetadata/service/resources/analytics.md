# openmetadata-service/src/main/java/org/openmetadata/service/resources/analytics

웹 분석 이벤트(WebAnalyticEventResource)와 리포트 데이터(ReportDataResource)를 저장하고 조회하는 REST API. 목록 조회, 생성, 이전 데이터 삭제를 제공한다.

## ReportDataResource.java
- 이 파일을 씀 (1): service:jdbi3/ ReportDataRepository.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ ReportDataRepository.java; service:resources/ Collection.java, EntityTimeSeriesResource.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ReportDataContext.java, ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (2): schema:analytics/ reportData.json; schema:entity/policies/accessControl/ resourceDescriptor.json

## WebAnalyticEventMapper.java
- 이 파일을 씀 (1): service:resources/analytics/ WebAnalyticEventResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:analytics/ webAnalyticEvent.json; schema:api/analytics/ createWebAnalyticEvent.json

## WebAnalyticEventResource.java
- 이 파일을 씀 (1): service:jdbi3/ WebAnalyticEventRepository.java
- 이 파일이 씀 (16): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ ListFilter.java, WebAnalyticEventRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/analytics/ WebAnalyticEventMapper.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, SubjectContext.java; service:seeding/ SeedDataGate.java; service:util/ JsonStorageUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (10): schema:analytics/ basic.json, webAnalyticEvent.json, webAnalyticEventData.json; schema:analytics/webAnalyticEventType/ customEvent.json, pageViewEvent.json; schema:api/analytics/ createWebAnalyticEvent.json; schema:api/data/ restoreEntity.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ WebAnalyticsAPI.ts
