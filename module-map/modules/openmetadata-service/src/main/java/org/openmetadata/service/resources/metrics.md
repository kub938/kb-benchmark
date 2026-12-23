# openmetadata-service/src/main/java/org/openmetadata/service/resources/metrics

지표(Metric) REST API. MetricResource 가 지표의 목록·조회·생성·일괄 갱신과 CSV 내보내기·가져오기를 처리하고 MetricMapper 가 변환한다.

## MetricMapper.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateMetricTool.java; service:resources/metrics/ MetricResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createMetric.json; schema:entity/data/ metric.json

## MetricResource.java
- 이 파일을 씀 (1): service:jdbi3/ MetricRepository.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ ListFilter.java, MetricRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/metrics/ MetricMapper.java; service:security/ Authorizer.java; service:util/ CSVExportResponse.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (9): schema:api/ voteRequest.json; schema:api/data/ createMetric.json, restoreEntity.json; schema:entity/data/ metric.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEvent.json, csvImportResult.json, entityHistory.json, include.json
- API (2): ui:rest/ csvAPI.ts, metricsAPI.ts
