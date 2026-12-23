# openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets

데이터 자산 SDK 서비스. Table, Topic, Pipeline, Chart, Dashboard, MlModel, Query, Metric, SearchIndex 서비스가 컬럼, 샘플 데이터, 프로파일, 파이프라인 상태 API 를 담는다.

## ChartService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createChart.json; schema:entity/data/ chart.json

## DashboardDataModelService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createDashboardDataModel.json; schema:entity/data/ dashboardDataModel.json

## DashboardService.java
- 이 파일을 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Dashboard.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createDashboard.json; schema:entity/data/ dashboard.json

## MetricService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createMetric.json; schema:entity/data/ metric.json

## MlModelService.java
- 이 파일을 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ MlModel.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createMlModel.json; schema:entity/data/ mlmodel.json

## PipelineService.java
- 이 파일을 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Pipeline.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (2): schema:api/data/ createPipeline.json; schema:entity/data/ pipeline.json

## QueryService.java
- 이 파일을 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Query.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createQuery.json; schema:entity/data/ query.json

## ReportService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (1): schema:entity/data/ report.json

## SearchIndexService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createSearchIndex.json; schema:entity/data/ searchIndex.json

## TableService.java
- 이 파일을 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Table.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ TableColumnList.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (5): schema:api/data/ createTable.json, createTableProfile.json; schema:entity/data/ table.json; schema:tests/ customMetric.json; schema:type/ tableQuery.json

## TopicService.java
- 이 파일을 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Topic.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createTopic.json; schema:entity/data/ topic.json
