# openmetadata-service/src/main/java/org/openmetadata/service/resources/charts

차트 엔티티 REST API. ChartResource 가 차트의 목록·조회·버전·일괄 생성과 갱신·오래된 항목 삭제를 처리하고 ChartMapper 가 생성 요청을 변환한다.

## ChartMapper.java
- 이 파일을 씀 (1): service:resources/charts/ ChartResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (3): schema:api/data/ createChart.json; schema:entity/data/ chart.json; schema:type/ entityReference.json

## ChartResource.java
- 이 파일을 씀 (1): service:jdbi3/ ChartRepository.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ChartRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/charts/ ChartMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/ voteRequest.json; schema:api/data/ createChart.json, restoreEntity.json; schema:entity/data/ chart.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (2): ui:rest/ chartAPI.ts, chartsAPI.ts
