# openmetadata-service/src/main/java/org/openmetadata/service/resources/kpi

KPI REST API. KpiResource 가 KPI 의 목록·조회·생성·수정·삭제와 KPI 결과 조회를 처리하고 KpiMapper 가 생성 요청을 Kpi 엔티티로 변환한다.

## KpiMapper.java
- 이 파일을 씀 (1): service:resources/kpi/ KpiResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/dataInsight/kpi/ createKpiRequest.json; schema:dataInsight/kpi/ kpi.json

## KpiResource.java
- 이 파일을 씀 (1): service:jdbi3/ KpiRepository.java
- 이 파일이 씀 (13): service:/ Entity.java; service:jdbi3/ EntityTimeSeriesDAO.java, KpiRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/kpi/ KpiMapper.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/listaccess/ AccessScope.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (8): schema:api/data/ restoreEntity.json; schema:api/dataInsight/kpi/ createKpiRequest.json; schema:dataInsight/custom/ dataInsightCustomChartResultList.json; schema:dataInsight/kpi/ basic.json, kpi.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ KpiAPI.ts
