# openmetadata-service/src/main/java/org/openmetadata/service/secrets

시크릿 매니저. SecretsManager 추상과 AWS, AWS SSM, Azure KV, GCP, Kubernetes, DB, 인메모리 구현이 서비스 연결 비밀을 암호화·저장·조회하고 SecretsManagerFactory가 선택한다.

## AWSBasedSecretsManager.java
- 이 파일을 씀 (2): service:secrets/ AWSSSMSecretsManager.java, AWSSecretsManager.java
- 이 파일이 씀 (2): service:secrets/ ExternalSecretsManager.java, SecretsManager.java
- 쓰는 스키마 (1): schema:security/secrets/ secretsManagerProvider.json

## AWSSSMSecretsManager.java
- 이 파일을 씀 (1): service:secrets/ SecretsManagerFactory.java
- 이 파일이 씀 (3): service:secrets/ AWSBasedSecretsManager.java, SecretsManager.java, ExternalSecretsManager.java
- 쓰는 스키마 (1): schema:security/secrets/ secretsManagerProvider.json

## AWSSecretsManager.java
- 이 파일을 씀 (1): service:secrets/ SecretsManagerFactory.java
- 이 파일이 씀 (3): service:secrets/ AWSBasedSecretsManager.java, SecretsManager.java, ExternalSecretsManager.java
- 쓰는 스키마 (1): schema:security/secrets/ secretsManagerProvider.json

## AzureKVSecretsManager.java
- 이 파일을 씀 (1): service:secrets/ SecretsManagerFactory.java
- 이 파일이 씀 (3): service:exception/ SecretsManagerException.java; service:secrets/ ExternalSecretsManager.java, SecretsManager.java
- 쓰는 스키마 (1): schema:security/secrets/ secretsManagerProvider.json

## DBSecretsManager.java
- 이 파일을 씀 (2): service:jdbi3/ IngestionPipelineRepository.java; service:secrets/ SecretsManagerFactory.java
- 이 파일이 씀 (1): service:secrets/ SecretsManager.java
- 쓰는 스키마 (1): schema:security/secrets/ secretsManagerProvider.json

## ExternalSecretsManager.java
- 이 파일을 씀 (8): service:resources/teams/ UserResource.java; service:secrets/ AWSBasedSecretsManager.java, AzureKVSecretsManager.java, GCPSecretsManager.java, InMemorySecretsManager.java, KubernetesSecretsManager.java, AWSSSMSecretsManager.java, AWSSecretsManager.java
- 이 파일이 씀 (3): service:exception/ SecretsManagerException.java; service:secrets/ SecretsManager.java, SecretsManagerRateLimiter.java
- 쓰는 스키마 (1): schema:security/secrets/ secretsManagerProvider.json

## GCPSecretsManager.java
- 이 파일을 씀 (1): service:secrets/ SecretsManagerFactory.java
- 이 파일이 씀 (4): service:exception/ SecretsManagerException.java, SecretsManagerUpdateException.java; service:secrets/ ExternalSecretsManager.java, SecretsManager.java
- 쓰는 스키마 (1): schema:security/secrets/ secretsManagerProvider.json

## InMemorySecretsManager.java
- 이 파일을 씀 (1): service:secrets/ SecretsManagerFactory.java
- 이 파일이 씀 (3): service:exception/ SecretsManagerException.java; service:secrets/ ExternalSecretsManager.java, SecretsManagerRateLimiter.java
- 쓰는 스키마 (1): schema:security/secrets/ secretsManagerProvider.json

## KubernetesSecretsManager.java
- 이 파일을 씀 (1): service:secrets/ SecretsManagerFactory.java
- 이 파일이 씀 (4): service:exception/ SecretsManagerException.java, SecretsManagerUpdateException.java; service:secrets/ ExternalSecretsManager.java, SecretsManager.java
- 쓰는 스키마 (1): schema:security/secrets/ secretsManagerProvider.json

## SecretsManager.java
- 이 파일을 씀 (27): service:clients/pipeline/k8s/ K8sPipelineClient.java; service:jdbi3/ IngestionPipelineRepository.java, ServiceEntityRepository.java, UserRepository.java, WorkflowRepository.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineSecrets.java; service:resources/teams/ UserResource.java; service:secrets/ AWSSSMSecretsManager.java, AWSSecretsManager.java, AzureKVSecretsManager.java, DBSecretsManager.java, ExternalSecretsManager.java, KubernetesSecretsManager.java, SecretsManagerFactory.java, SecretsManagerUpdateService.java, AWSBasedSecretsManager.java, GCPSecretsManager.java; service:secrets/masker/ ConnectionSecretsGuard.java, WorkflowDefinitionMasker.java; service:security/auth/ BotTokenCache.java; service:security/credentials/ CredentialVerifier.java, JdbiCredentialSource.java; service:util/ OpenMetadataConnectionBuilder.java, OpenMetadataOperations.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/annotations/ PasswordField.java; common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ InvalidServiceConnectionException.java, SecretsManagerException.java; service:fernet/ Fernet.java; service:secrets/ SecretsUtil.java; service:secrets/converter/ ClassConverterFactory.java, ClassConverter.java; service:util/ AuthenticationMechanismBuilder.java, IngestionPipelineBuilder.java, ReflectionUtil.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (10): schema:auth/ basicAuth.json, jwtAuth.json; schema:entity/automations/ workflow.json; schema:entity/services/ serviceType.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json; schema:security/client/ openMetadataJWTClientConfig.json; schema:security/secrets/ secretsManagerConfiguration.json, secretsManagerProvider.json

## SecretsManagerFactory.java
- 이 파일을 씀 (16): service:/ OpenMetadataApplication.java; service:jdbi3/ DataContractRepository.java, IngestionPipelineRepository.java, ServiceEntityRepository.java, UserRepository.java, WorkflowRepository.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineSecrets.java; service:resources/teams/ UserResource.java; service:secrets/ SecretsManagerUpdateService.java; service:security/ BotTokenCheck.java; service:security/auth/ BotTokenCache.java; service:util/ OpenMetadataConnectionBuilder.java, OpenMetadataOperations.java
- 이 파일이 씀 (8): service:secrets/ AWSSSMSecretsManager.java, AWSSecretsManager.java, AzureKVSecretsManager.java, DBSecretsManager.java, GCPSecretsManager.java, InMemorySecretsManager.java, KubernetesSecretsManager.java, SecretsManager.java
- 쓰는 스키마 (2): schema:security/secrets/ secretsManagerConfiguration.json, secretsManagerProvider.json

## SecretsManagerRateLimiter.java
- 이 파일을 씀 (2): service:secrets/ ExternalSecretsManager.java, InMemorySecretsManager.java

## SecretsManagerUpdateService.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (19): service:/ Entity.java; service:exception/ EntityNotFoundException.java, SecretsManagerUpdateException.java, UnhandledServerException.java; service:jdbi3/ EntityRepository.java, IngestionPipelineRepository.java, ListFilter.java, ServiceEntityRepository.java, UserRepository.java, WorkflowRepository.java; service:secrets/ SecretsManager.java, SecretsManagerFactory.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, ServiceConnectionEntityInterface.java, ServiceEntityInterface.java, EnumInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (3): schema:entity/automations/ workflow.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json

## SecretsUtil.java
- 이 파일을 씀 (4): service:resources/services/ ServiceEntityResource.java; service:secrets/ SecretsManager.java; service:secrets/masker/ ConnectionSecretsGuard.java, PasswordEntityMasker.java
- 이 파일이 씀 (4): service:exception/ InvalidServiceConnectionException.java; service:secrets/converter/ ClassConverterFactory.java, ClassConverter.java; service:util/ ReflectionUtil.java
- 쓰는 스키마 (1): schema:entity/services/ serviceType.json

## WorkflowSinkSecrets.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (3): service:fernet/ Fernet.java; service:secrets/masker/ PasswordEntityMasker.java, WorkflowDefinitionMasker.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowDefinition.json
