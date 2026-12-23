# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/insights/workflows/webAnalytics/processors

웹 분석 처리기. WebAnalyticsEntityViewProcessor 는 URL 별 엔티티 조회를, 사용자 활동 Processor 와 Aggregator 는 사용자별 활동을 집계한다.

## WebAnalyticsEntityViewProcessor.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/webAnalytics/ WebAnalyticsWorkflow.java
- 이 파일이 씀 (9): service:/ Entity.java; service:apps/bundles/insights/workflows/webAnalytics/ WebAnalyticsWorkflow.java; service:exception/ EntityNotFoundException.java, SearchIndexException.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (7): schema:analytics/ webAnalyticEventData.json; schema:analytics/reportDataType/ webAnalyticEntityViewReportData.json; schema:system/ eventPublisherJob.json, indexingError.json; schema:type/ entityReference.json, include.json, tagLabel.json

## WebAnalyticsUserActivityAggregator.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/webAnalytics/ WebAnalyticsWorkflow.java
- 이 파일이 씀 (5): service:apps/bundles/insights/workflows/webAnalytics/ WebAnalyticsWorkflow.java; service:exception/ SearchIndexException.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:analytics/reportDataType/ webAnalyticUserActivityReportData.json; schema:system/ eventPublisherJob.json, indexingError.json

## WebAnalyticsUserActivityProcessor.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/webAnalytics/ WebAnalyticsWorkflow.java
- 이 파일이 씀 (10): service:/ Entity.java; service:apps/bundles/insights/workflows/webAnalytics/ WebAnalyticsWorkflow.java; service:exception/ EntityNotFoundException.java, SearchIndexException.java; service:jdbi3/ EntityRepository.java; service:util/ EntityUtil.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (5): schema:analytics/ webAnalyticEventData.json; schema:entity/teams/ user.json; schema:system/ eventPublisherJob.json, indexingError.json; schema:type/ include.json
