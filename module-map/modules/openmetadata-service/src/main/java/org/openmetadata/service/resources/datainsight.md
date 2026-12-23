# openmetadata-service/src/main/java/org/openmetadata/service/resources/datainsight

데이터 인사이트 차트 REST API. DataInsightChartResource 가 차트 정의의 목록·생성·수정·삭제와 결과 조회를 처리하고 DataInsightChartMapper 가 변환한다.

## DataInsightChartMapper.java
- 이 파일을 씀 (1): service:resources/datainsight/ DataInsightChartResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/dataInsight/ createDataInsightChart.json; schema:dataInsight/ dataInsightChart.json

## DataInsightChartResource.java
- 이 파일을 씀 (1): service:jdbi3/ DataInsightChartRepository.java
- 이 파일이 씀 (15): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ DataInsightChartRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/datainsight/ DataInsightChartMapper.java; service:search/ SearchRepository.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/listaccess/ AccessScope.java; service:security/policyevaluator/ OperationContext.java; service:seeding/ SeedDataGate.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (7): schema:api/data/ restoreEntity.json; schema:api/dataInsight/ createDataInsightChart.json; schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ DataInsightAPI.ts
