# openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/airflow

Airflow REST API 로 수집 파이프라인을 배포, 실행, 삭제, 토글하고 로그와 상태를 가져오는 AirflowRESTClient. SSL 설정과 API 버전 감지도 한다.

## AirflowRESTClient.java
- 이 파일이 씀 (9): service:exception/ IngestionPipelineDeploymentException.java; service:util/ SSLUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java, RunOptions.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ IngestionRunnerUnavailableException.java, PipelineServiceClientException.java; openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline/ PipelineServiceClient.java
- 쓰는 스키마 (6): schema:configuration/ pipelineServiceClientConfiguration.json; schema:entity/applications/ app.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json; schema:entity/automations/ workflow.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json, pipelineServiceClientResponse.json
