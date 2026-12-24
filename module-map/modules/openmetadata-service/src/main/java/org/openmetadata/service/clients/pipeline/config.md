# openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/config

수집 워크플로 설정을 만든다. WorkflowConfigBuilder 가 source, sink, workflowConfig 를 조립하고 YAMLUtils 가 이를 YAML 문자열로 바꾼다.

## WorkflowConfigBuilder.java
- 이 파일을 씀 (9): service:clients/pipeline/config/types/ AutoClassificationWorkflowConfig.java, DBTWorkflowConfig.java, LineageWorkflowConfig.java, MetadataWorkflowConfig.java, PolicyAgentWorkflowConfig.java, ProfilerWorkflowConfig.java, TestSuiteWorkflowConfig.java, UsageWorkflowConfig.java; service:clients/pipeline/k8s/ K8sPipelineClient.java
- 이 파일이 씀 (14): service:clients/pipeline/config/ YAMLUtils.java; service:clients/pipeline/config/types/ ApplicationWorkflowConfig.java, AutoClassificationWorkflowConfig.java, DBTWorkflowConfig.java, LineageWorkflowConfig.java, MetadataWorkflowConfig.java, PolicyAgentWorkflowConfig.java, ProfilerWorkflowConfig.java, TestSuiteWorkflowConfig.java, UsageWorkflowConfig.java, WorkflowBuildException.java, WorkflowConfigTypeStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ application.json, workflow.json

## YAMLUtils.java
- 이 파일을 씀 (1): service:clients/pipeline/config/ WorkflowConfigBuilder.java
- 이 파일이 씀 (1): service:clients/pipeline/config/types/ WorkflowBuildException.java
- 쓰는 스키마 (3): schema:entity/automations/ workflow.json; schema:metadataIngestion/ application.json, workflow.json
