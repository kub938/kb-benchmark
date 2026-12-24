# openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/config/types

파이프라인 종류별 워크플로 설정 빌더. Metadata, Lineage, Usage, Profiler, DBT, TestSuite, AutoClassification, Application 용 buildOMWorkflowConfig 가 있다.

## ApplicationWorkflowConfig.java
- 이 파일을 씀 (1): service:clients/pipeline/config/ WorkflowConfigBuilder.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ application.json, applicationPipeline.json

## AutoClassificationWorkflowConfig.java
- 이 파일을 씀 (1): service:clients/pipeline/config/ WorkflowConfigBuilder.java
- 이 파일이 씀 (3): service:clients/pipeline/config/ WorkflowConfigBuilder.java; service:clients/pipeline/config/types/ WorkflowConfigTypeStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ workflow.json

## DBTWorkflowConfig.java
- 이 파일을 씀 (1): service:clients/pipeline/config/ WorkflowConfigBuilder.java
- 이 파일이 씀 (3): service:clients/pipeline/config/ WorkflowConfigBuilder.java; service:clients/pipeline/config/types/ WorkflowConfigTypeStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ workflow.json

## LineageWorkflowConfig.java
- 이 파일을 씀 (1): service:clients/pipeline/config/ WorkflowConfigBuilder.java
- 이 파일이 씀 (3): service:clients/pipeline/config/ WorkflowConfigBuilder.java; service:clients/pipeline/config/types/ WorkflowConfigTypeStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ workflow.json

## MetadataWorkflowConfig.java
- 이 파일을 씀 (1): service:clients/pipeline/config/ WorkflowConfigBuilder.java
- 이 파일이 씀 (3): service:clients/pipeline/config/ WorkflowConfigBuilder.java; service:clients/pipeline/config/types/ WorkflowConfigTypeStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ workflow.json

## PolicyAgentWorkflowConfig.java
- 이 파일을 씀 (1): service:clients/pipeline/config/ WorkflowConfigBuilder.java
- 이 파일이 씀 (3): service:clients/pipeline/config/ WorkflowConfigBuilder.java; service:clients/pipeline/config/types/ WorkflowConfigTypeStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ workflow.json

## ProfilerWorkflowConfig.java
- 이 파일을 씀 (1): service:clients/pipeline/config/ WorkflowConfigBuilder.java
- 이 파일이 씀 (4): service:clients/pipeline/config/ WorkflowConfigBuilder.java; service:clients/pipeline/config/types/ WorkflowConfigTypeStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:configuration/ profilerConfiguration.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ databaseServiceProfilerPipeline.json, workflow.json

## TestSuiteWorkflowConfig.java
- 이 파일을 씀 (1): service:clients/pipeline/config/ WorkflowConfigBuilder.java
- 이 파일이 씀 (3): service:clients/pipeline/config/ WorkflowConfigBuilder.java; service:clients/pipeline/config/types/ WorkflowConfigTypeStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ workflow.json

## UsageWorkflowConfig.java
- 이 파일을 씀 (1): service:clients/pipeline/config/ WorkflowConfigBuilder.java
- 이 파일이 씀 (4): service:clients/pipeline/config/ WorkflowConfigBuilder.java; service:clients/pipeline/config/types/ WorkflowConfigTypeStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ databaseServiceQueryUsagePipeline.json, workflow.json

## WorkflowBuildException.java
- 이 파일을 씀 (2): service:clients/pipeline/config/ WorkflowConfigBuilder.java, YAMLUtils.java

## WorkflowConfigTypeStrategy.java
- 이 파일을 씀 (9): service:clients/pipeline/config/ WorkflowConfigBuilder.java; service:clients/pipeline/config/types/ AutoClassificationWorkflowConfig.java, DBTWorkflowConfig.java, LineageWorkflowConfig.java, MetadataWorkflowConfig.java, PolicyAgentWorkflowConfig.java, ProfilerWorkflowConfig.java, TestSuiteWorkflowConfig.java, UsageWorkflowConfig.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ workflow.json
