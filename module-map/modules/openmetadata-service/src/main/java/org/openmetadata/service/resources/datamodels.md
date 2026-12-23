# openmetadata-service/src/main/java/org/openmetadata/service/resources/datamodels

(설명 없음)

## DashboardDataModelMapper.java
- 이 파일을 씀 (1): service:resources/datamodels/ DashboardDataModelResource.java
- 이 파일이 씀 (4): service:/ Entity.java; service:mapper/ EntityMapper.java; service:resources/databases/ DatabaseUtil.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createDashboardDataModel.json; schema:entity/data/ dashboardDataModel.json

## DashboardDataModelResource.java
- 이 파일을 씀 (1): service:jdbi3/ DashboardDataModelRepository.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ DashboardDataModelRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/datamodels/ DashboardDataModelMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (10): schema:api/ voteRequest.json; schema:api/data/ createDashboardDataModel.json, restoreEntity.json; schema:entity/data/ dashboardDataModel.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (2): ui:rest/ dashboardAPI.ts, dataModelsAPI.ts
