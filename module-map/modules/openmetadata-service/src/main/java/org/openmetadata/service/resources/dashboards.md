# openmetadata-service/src/main/java/org/openmetadata/service/resources/dashboards

대시보드 엔티티 REST API. DashboardResource 가 대시보드의 목록·조회·버전·일괄 생성과 갱신·오래된 항목 삭제를 처리하고 DashboardMapper 가 변환한다.

## DashboardMapper.java
- 이 파일을 씀 (1): service:resources/dashboards/ DashboardResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createDashboard.json; schema:entity/data/ dashboard.json

## DashboardResource.java
- 이 파일을 씀 (1): service:jdbi3/ DashboardRepository.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ DashboardRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/dashboards/ DashboardMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/ voteRequest.json; schema:api/data/ createDashboard.json, restoreEntity.json; schema:entity/data/ dashboard.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (1): ui:rest/ dashboardAPI.ts
