# openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline

파이프라인 서비스 클라이언트 추상 클래스 PipelineServiceClient. 서비스 URL 검증, 서버·클라이언트 버전 비교, 상태 확인 응답과 기본 인증 헤더를 만든다.

## PipelineServiceClient.java
- 이 파일을 씀 (4): service:clients/pipeline/ PipelineServiceClientFactory.java; service:clients/pipeline/airflow/ AirflowRESTClient.java; service:clients/pipeline/k8s/ K8sPipelineClient.java; service:clients/pipeline/noop/ NoopClient.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ PipelineServiceClientException.java, PipelineServiceVersionException.java
- 쓰는 스키마 (4): schema:configuration/ pipelineServiceClientConfiguration.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json, pipelineServiceClientPlatform.json, pipelineServiceClientResponse.json
