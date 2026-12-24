# openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

SDK 예외 클래스 모음. WebServiceException을 바탕으로 검색, CSV 내보내기, 파이프라인 서비스, 사용자 생성, 엔티티 업데이트 등 영역별 오류를 정의한다.

## AssetServiceException.java
- 이 파일을 씀 (2): service:attachments/ AzureAssetService.java; service:resources/attachments/ AttachmentResource.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## AttachmentException.java
- 이 파일을 씀 (1): service:resources/attachments/ AttachmentResource.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## CSVExportException.java
- 이 파일을 씀 (1): service:jdbi3/ LineageRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## EntitySpecViolationException.java
- 이 파일을 씀 (1): service:jdbi3/ TableRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## EntityUpdateException.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## IngestionRunnerUnavailableException.java
- 이 파일을 씀 (3): service:clients/pipeline/airflow/ AirflowRESTClient.java; service:clients/pipeline/k8s/ K8sPipelineClient.java; service:jdbi3/ IngestionPipelineRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ PipelineServiceClientException.java

## PipelineServiceClientException.java
- 이 파일을 씀 (10): service:clients/pipeline/ MeteredPipelineServiceClient.java, PipelineServiceClientFactory.java; service:clients/pipeline/airflow/ AirflowRESTClient.java; service:clients/pipeline/k8s/ K8sPipelineClient.java, K8sPipelineClientConfig.java; service:clients/pipeline/noop/ NoopClient.java; service:jdbi3/ IngestionPipelineRepository.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ IngestionRunnerUnavailableException.java; openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline/ PipelineServiceClient.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## PipelineServiceVersionException.java
- 이 파일을 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline/ PipelineServiceClient.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## SchemaProcessingException.java
- 이 파일을 씀 (1): service:util/ SchemaFieldExtractor.java

## SearchException.java
- 이 파일을 씀 (15): service:dataInsight/ DataInsightReportAccess.java; service:search/ QueryFilterShape.java, ReadPolicyFactory.java, SearchEngineErrors.java, SearchGateway.java, SearchPolicyRenderer.java, SearchShardFailures.java; service:search/elasticsearch/ ElasticSearchEntityManager.java, ElasticSearchSearchManager.java, EsUtils.java; service:search/lineage/ MissingLineageEntityException.java; service:search/opensearch/ OpenSearchEntityManager.java, OpenSearchSearchManager.java, OsUtils.java; service:util/ LineageUtil.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## SearchIndexNotFoundException.java
- 이 파일을 씀 (1): service:search/ SearchEngineErrors.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## SuggestionException.java
- 이 파일을 씀 (1): service:resources/feeds/ SuggestionMapper.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## UserCreationException.java
- 이 파일을 씀 (1): service:util/ UserUtil.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## WebServiceException.java
- 이 파일을 씀 (42): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java; service:apps/ AppException.java; service:apps/scheduler/ AppAlreadyRunningException.java; service:clients/pipeline/ MeteredPipelineServiceClient.java; service:exception/ AppException.java, BadRequestException.java, BulkLimitException.java, CatalogGenericExceptionMapper.java, CustomExceptionMessage.java, DataContractValidationException.java, EntityLockedException.java, EntityMaskException.java, EntityNotFoundException.java, IncidentManagerException.java, IngestionPipelineDeploymentException.java, InvalidServiceConnectionException.java, LimitsException.java, ReflectionException.java, SecretsManagerException.java, SettingsManagedByEnvironmentException.java, SystemSettingsException.java, TaskStateConflictException.java, UnhandledServerException.java, WorkflowInstanceConflictException.java; service:migration/ MigrationValidationClientException.java; service:ontology/ OntologyBindingChanges.java, OntologyChangeApplicationService.java; service:secrets/ SecretPathMigrationRun.java, SecretsManager.java; service:security/ SecurityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ AssetServiceException.java, AttachmentException.java, CSVExportException.java, EntitySpecViolationException.java, EntityUpdateException.java, PipelineServiceClientException.java, PipelineServiceVersionException.java, SearchException.java, SearchIndexNotFoundException.java, SuggestionException.java, UserCreationException.java
