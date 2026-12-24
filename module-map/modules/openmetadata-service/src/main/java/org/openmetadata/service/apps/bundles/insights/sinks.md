# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/insights/sinks

ReportDataSink. 처리된 데이터 인사이트 결과를 리포트 데이터 레코드로 변환해 저장한다.

## ReportDataSink.java
- 이 파일을 씀 (2): service:apps/bundles/insights/workflows/costAnalysis/ CostAnalysisWorkflow.java; service:apps/bundles/insights/workflows/webAnalytics/ WebAnalyticsWorkflow.java
- 이 파일이 씀 (7): service:/ Entity.java; service:exception/ SearchIndexException.java; service:jdbi3/ ReportDataRepository.java, EntityTimeSeriesRepository.java; service:workflows/interfaces/ Sink.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:analytics/ reportData.json; schema:system/ eventPublisherJob.json, indexingError.json
