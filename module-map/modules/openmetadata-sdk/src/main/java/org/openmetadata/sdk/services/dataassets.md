# openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets

SDK 의 데이터 자산 서비스. TableService, PipelineService, DashboardService, TopicService, MetricService, QueryService 등이 자산별 REST 호출을 맡는다.

## ChartService.java
- 이 파일을 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Charts.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ ChartBuilder.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createChart.json; schema:entity/data/ chart.json

## DashboardDataModelService.java
- 이 파일을 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ DashboardDataModels.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ DashboardDataModelBuilder.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createDashboardDataModel.json; schema:entity/data/ dashboardDataModel.json

## DashboardService.java
- 이 파일을 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Dashboard.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createDashboard.json; schema:entity/data/ dashboard.json

## MetricService.java
- 이 파일을 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Metric.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Metrics.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ MetricBuilder.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createMetric.json; schema:entity/data/ metric.json

## MlModelService.java
- 이 파일을 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ MlModel.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createMlModel.json; schema:entity/data/ mlmodel.json

## PipelineService.java
- 이 파일을 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Pipeline.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Pipelines.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/wrappers/ FluentPipeline.java
- 이 파일이 씀 (8): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (2): schema:api/data/ createPipeline.json; schema:entity/data/ pipeline.json

## QueryService.java
- 이 파일을 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Query.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Queries.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ QueryBuilder.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/wrappers/ FluentQuery.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createQuery.json; schema:entity/data/ query.json

## ReportService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (1): schema:entity/data/ report.json

## SearchIndexService.java
- 이 파일을 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ SearchIndexes.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ SearchIndexBuilder.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createSearchIndex.json; schema:entity/data/ searchIndex.json

## TableService.java
- 이 파일을 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Table.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Tables.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ TableBuilder.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/wrappers/ FluentTable.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ TableColumnList.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (5): schema:api/data/ createTable.json, createTableProfile.json; schema:entity/data/ table.json; schema:tests/ customMetric.json; schema:type/ tableQuery.json

## TopicService.java
- 이 파일을 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Topic.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Topics.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ TopicBuilder.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createTopic.json; schema:entity/data/ topic.json
