# openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/k8s

Kubernetes 에서 수집 파이프라인을 Job, CronJob, OMJob 으로 배포하고 실행하는 K8sPipelineClient. 설정 파싱, 로그 조회, 리소스 모델도 있다.

## CronOMJob.java
- 이 파일을 씀 (1): service:clients/pipeline/k8s/ K8sPipelineClient.java
- 이 파일이 씀 (2): service:clients/pipeline/k8s/ K8sJobUtils.java, OMJob.java

## IngestionLogHandler.java
- 이 파일을 씀 (1): service:clients/pipeline/k8s/ K8sPipelineClient.java

## K8sJobUtils.java
- 이 파일을 씀 (2): service:clients/pipeline/k8s/ CronOMJob.java, OMJob.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:clients/pipeline/k8s/ OMJob.java

## K8sPipelineClient.java
- 설명: Kubernetes 에서 수집 파이프라인과 앱을 Job, CronJob, OMJob, CronOMJob 으로 배포한다. buildIngestionOMJobSpec 과 buildApplicationOMJob 이 mainPodSpec, exitHandlerSpec 을 만들며, main 에만 imagePullSecrets 를 넣고 exit handler 에는 넣지 않는다. K8sPipelineClientConfig 값을 읽고 OMJob, K8sJobUtils 를 쓴다.
- 이 파일을 씀 (1): service:clients/pipeline/k8s/ K8sPipelineClientConfig.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:clients/pipeline/config/ WorkflowConfigBuilder.java; service:clients/pipeline/k8s/ CronOMJob.java, IngestionLogHandler.java, K8sPipelineClientConfig.java, OMJob.java; service:exception/ IngestionPipelineDeploymentException.java; service:jdbi3/ EntityRepository.java, UserRepository.java; service:secrets/ SecretsManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ IngestionRunnerUnavailableException.java, PipelineServiceClientException.java; openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline/ PipelineServiceClient.java
- 쓰는 스키마 (8): schema:configuration/ pipelineServiceClientConfiguration.json; schema:entity/applications/ app.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json; schema:entity/automations/ workflow.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json, pipelineServiceClientResponse.json; schema:security/ssl/ validateSSLClientConfig.json, verifySSLConfig.json

## K8sPipelineClientConfig.java
- 이 파일을 씀 (1): service:clients/pipeline/k8s/ K8sPipelineClient.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:clients/pipeline/k8s/ K8sPipelineClient.java, K8sResources.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ PipelineServiceClientException.java

## K8sResources.java
- 이 파일을 씀 (1): service:clients/pipeline/k8s/ K8sPipelineClientConfig.java

## OMJob.java
- 이 파일을 씀 (3): service:clients/pipeline/k8s/ CronOMJob.java, K8sJobUtils.java, K8sPipelineClient.java
- 이 파일이 씀 (1): service:clients/pipeline/k8s/ K8sJobUtils.java
