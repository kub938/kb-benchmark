# openmetadata-service/src/main/java/org/openmetadata/service/resources/datamodels

대시보드 데이터 모델 REST API. DashboardDataModelResource 가 데이터 모델과 모델 컬럼의 목록·조회·버전·일괄 생성과 갱신을 처리하고 Mapper 가 변환한다.

## DashboardDataModelMapper.java
- 이 파일을 씀 (1): service:resources/datamodels/ DashboardDataModelResource.java
- 이 파일이 씀 (4): service:/ Entity.java; service:mapper/ EntityMapper.java; service:resources/databases/ DatabaseUtil.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createDashboardDataModel.json; schema:entity/data/ dashboardDataModel.json

## DashboardDataModelResource.java
- 이 파일을 씀 (1): service:jdbi3/ DashboardDataModelRepository.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ChildFieldPageReader.java, DashboardDataModelRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/datamodels/ DashboardDataModelMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (10): schema:api/ voteRequest.json; schema:api/data/ createDashboardDataModel.json, restoreEntity.json; schema:entity/data/ dashboardDataModel.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (2): ui:rest/ dashboardAPI.ts, dataModelsAPI.ts
