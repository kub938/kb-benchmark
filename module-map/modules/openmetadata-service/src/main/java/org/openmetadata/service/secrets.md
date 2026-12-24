# openmetadata-service/src/main/java/org/openmetadata/service/secrets

시크릿 매니저. SecretsManager 와 AWS·Azure·GCP·Kubernetes·DB·InMemory 구현체가 서비스 연결 비밀번호를 암호화·복호화하고, OwnedSecrets 가 소유자별 키로 저장한다.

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

## EntityCacheEviction.java
- 이 파일을 씀 (2): service:secrets/ SecretPathMigration.java, SecretPathMigrationRun.java
- 이 파일이 씀 (7): service:cache/ CacheConfig.java, CacheKeys.java, CacheProvider.java, CachedEntityDao.java, CachedReadBundle.java, RedisCacheProvider.java; service:secrets/ SecretPathMigration.java

## ExternalSecretsManager.java
- 이 파일을 씀 (10): service:resources/teams/ UserResource.java; service:secrets/ AWSBasedSecretsManager.java, AzureKVSecretsManager.java, GCPSecretsManager.java, InMemorySecretsManager.java, KubernetesSecretsManager.java, SecretPathMigration.java, SecretsManager.java, AWSSSMSecretsManager.java, AWSSecretsManager.java
- 이 파일이 씀 (4): service:exception/ SecretsManagerException.java; service:secrets/ SecretNameReservedException.java, SecretsManager.java, SecretsManagerRateLimiter.java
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
- 이 파일이 씀 (5): service:exception/ SecretsManagerException.java, SecretsManagerUpdateException.java; service:secrets/ ExternalSecretsManager.java, SecretNamespace.java, SecretsManager.java
- 쓰는 스키마 (1): schema:security/secrets/ secretsManagerProvider.json

## MoveNamespaces.java
- 이 파일을 씀 (2): service:secrets/ RowReferences.java, SecretPathMigrationRun.java

## MovedSecrets.java
- 이 파일을 씀 (2): service:secrets/ SecretPathMigration.java, SecretPathMigrationRun.java
- 이 파일이 씀 (3): service:jdbi3/ CoreRelationshipDAOs.java; service:secrets/ SecretsManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## OwnedSecrets.java
- 이 파일을 씀 (1): service:secrets/ SecretsManager.java
- 이 파일이 씀 (7): service:exception/ SecretsManagerException.java; service:fernet/ Fernet.java; service:secrets/ PasswordFieldWalker.java, SecretKeyEncoding.java, SecretNameReservedException.java, SecretOwner.java, SecretsManager.java

## PasswordFieldWalker.java
- 이 파일을 씀 (1): service:secrets/ OwnedSecrets.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/annotations/ PasswordField.java; common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:secrets/ SecretsManager.java; service:util/ ReflectionUtil.java

## RepositorySecretHolder.java
- 이 파일을 씀 (1): service:secrets/ SecretHolders.java
- 이 파일이 씀 (6): service:jdbi3/ EntityRepository.java; service:secrets/ SecretHolder.java, SecretNamespace.java, SecretsManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ include.json

## RowReferences.java
- 이 파일을 씀 (1): service:secrets/ SecretPathMigrationRun.java
- 이 파일이 씀 (6): service:fernet/ Fernet.java; service:secrets/ MoveNamespaces.java, SecretHolder.java, SecretNamespace.java, SecretsManager.java, StoredReferences.java

## SecretHolder.java
- 이 파일을 씀 (5): service:secrets/ RepositorySecretHolder.java, RowReferences.java, SecretHolders.java, SecretPathMigration.java, SecretPathMigrationRun.java
- 이 파일이 씀 (3): service:secrets/ SecretNamespace.java, SecretsManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## SecretHolders.java
- 이 파일을 씀 (1): service:secrets/ SecretPathMigration.java
- 이 파일이 씀 (12): service:/ Entity.java; service:jdbi3/ EntityRepository.java, IngestionPipelineRepository.java, ServiceEntityRepository.java, UserRepository.java, WorkflowRepository.java; service:secrets/ RepositorySecretHolder.java, SecretHolder.java, SecretMapOwnership.java, SecretNamespace.java, SecretsManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java
- 쓰는 스키마 (4): schema:entity/automations/ workflow.json; schema:entity/services/ serviceType.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json

## SecretKeyEncoding.java
- 이 파일을 씀 (3): service:secrets/ OwnedSecrets.java, SecretOwner.java, SecretsManager.java

## SecretMapOwnership.java
- 이 파일을 씀 (5): service:jdbi3/ IngestionPipelineRepository.java, ServiceEntityRepository.java, WorkflowRepository.java; service:secrets/ SecretHolders.java, SecretsManager.java
- 이 파일이 씀 (8): service:/ Entity.java; service:jdbi3/ CollectionDAO.java, CoreRelationshipDAOs.java; service:secrets/ SecretsManager.java, SharedSecretReferences.java; service:util/ PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## SecretNameReservedException.java
- 이 파일을 씀 (3): service:secrets/ ExternalSecretsManager.java, OwnedSecrets.java, SecretsManager.java
- 이 파일이 씀 (1): service:exception/ SecretsManagerException.java

## SecretNamespace.java
- 이 파일을 씀 (10): service:secrets/ KubernetesSecretsManager.java, RepositorySecretHolder.java, RowReferences.java, SecretHolder.java, SecretHolders.java, SecretPathMigration.java, SecretPathMigrationRun.java, SecretsManager.java, SecretsManagerUpdateExtension.java; service:util/ OpenMetadataOperations.java

## SecretOwner.java
- 이 파일을 씀 (1): service:secrets/ OwnedSecrets.java
- 이 파일이 씀 (1): service:secrets/ SecretKeyEncoding.java

## SecretPathMigration.java
- 이 파일을 씀 (3): service:secrets/ EntityCacheEviction.java, SecretPathMigrationRun.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:secrets/ EntityCacheEviction.java, ExternalSecretsManager.java, MovedSecrets.java, SecretHolder.java, SecretHolders.java, SecretNamespace.java, SecretPathMigrationReport.java, SecretPathMigrationRun.java, SecretsManager.java, SecretsManagerFactory.java, SecretsManagerUpdateExtension.java; service:util/ OpenMetadataConnectionBuilder.java
- 쓰는 스키마 (1): schema:entity/services/connections/metadata/ openMetadataConnection.json

## SecretPathMigrationReport.java
- 이 파일을 씀 (3): service:secrets/ SecretPathMigration.java, SecretPathMigrationRun.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (1): service:secrets/ SecretsManagerUpdateExtension.java

## SecretPathMigrationRun.java
- 이 파일을 씀 (1): service:secrets/ SecretPathMigration.java
- 이 파일이 씀 (14): service:exception/ SecretsManagerException.java; service:fernet/ Fernet.java; service:secrets/ EntityCacheEviction.java, MoveNamespaces.java, MovedSecrets.java, RowReferences.java, SecretHolder.java, SecretNamespace.java, SecretPathMigration.java, SecretPathMigrationReport.java, SecretsManager.java, SecretsManagerUpdateExtension.java, StoredReferences.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## SecretsManager.java
- 이 파일을 씀 (41): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java; service:clients/pipeline/k8s/ K8sPipelineClient.java; service:jdbi3/ IngestionPipelineRepository.java, ServiceEntityRepository.java, UserRepository.java, WorkflowRepository.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineSecrets.java; service:resources/teams/ UserResource.java; service:secrets/ AWSSSMSecretsManager.java, AWSSecretsManager.java, AzureKVSecretsManager.java, DBSecretsManager.java, ExternalSecretsManager.java, KubernetesSecretsManager.java, MovedSecrets.java, OwnedSecrets.java, PasswordFieldWalker.java, RepositorySecretHolder.java, RowReferences.java, SecretHolder.java, SecretHolders.java, SecretMapOwnership.java, SecretPathMigration.java, SecretPathMigrationRun.java, SecretsManagerFactory.java, SecretsManagerUpdateService.java, SharedSecretReferences.java, StoredReferences.java, AWSBasedSecretsManager.java, GCPSecretsManager.java; service:secrets/masker/ ConnectionSecretsGuard.java, WorkflowDefinitionMasker.java; service:security/auth/ BotTokenCache.java; service:security/credentials/ CredentialVerifier.java, JdbiCredentialSource.java; service:security/jwt/ BotTokenRegenerator.java; service:util/ OpenMetadataConnectionBuilder.java, OpenMetadataOperations.java
- 이 파일이 씀 (24): common/src/main/java/org/openmetadata/annotations/ PasswordField.java; common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ InvalidServiceConnectionException.java, SecretsManagerException.java; service:fernet/ Fernet.java; service:secrets/ ExternalSecretsManager.java, OwnedSecrets.java, SecretKeyEncoding.java, SecretMapOwnership.java, SecretNameReservedException.java, SecretNamespace.java, SecretsUtil.java; service:secrets/converter/ ClassConverterFactory.java, UnmatchedOptions.java, ClassConverter.java; service:util/ AuthenticationMechanismBuilder.java, IngestionPipelineBuilder.java, ReflectionUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java, EntityInterface.java, EnumInterface.java, ServiceConnectionEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (10): schema:auth/ basicAuth.json, jwtAuth.json; schema:entity/automations/ workflow.json; schema:entity/services/ serviceType.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json; schema:security/client/ openMetadataJWTClientConfig.json; schema:security/secrets/ secretsManagerConfiguration.json, secretsManagerProvider.json

## SecretsManagerFactory.java
- 이 파일을 씀 (17): service:/ OpenMetadataApplication.java; service:jdbi3/ DataContractRepository.java, IngestionPipelineRepository.java, ServiceEntityRepository.java, UserRepository.java, WorkflowRepository.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineSecrets.java; service:resources/teams/ UserResource.java; service:secrets/ SecretPathMigration.java, SecretsManagerUpdateService.java; service:security/ BotTokenCheck.java; service:security/auth/ BotTokenCache.java; service:util/ OpenMetadataConnectionBuilder.java, OpenMetadataOperations.java
- 이 파일이 씀 (8): service:secrets/ AWSSSMSecretsManager.java, AWSSecretsManager.java, AzureKVSecretsManager.java, DBSecretsManager.java, GCPSecretsManager.java, InMemorySecretsManager.java, KubernetesSecretsManager.java, SecretsManager.java
- 쓰는 스키마 (2): schema:security/secrets/ secretsManagerConfiguration.json, secretsManagerProvider.json

## SecretsManagerRateLimiter.java
- 이 파일을 씀 (2): service:secrets/ ExternalSecretsManager.java, InMemorySecretsManager.java

## SecretsManagerUpdateExtension.java
- 이 파일을 씀 (4): service:secrets/ SecretPathMigration.java, SecretPathMigrationReport.java, SecretPathMigrationRun.java, SecretsManagerUpdateService.java
- 이 파일이 씀 (1): service:secrets/ SecretNamespace.java

## SecretsManagerUpdateService.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (21): service:/ Entity.java; service:exception/ EntityNotFoundException.java, SecretsManagerUpdateException.java, UnhandledServerException.java; service:jdbi3/ EntityRepository.java, IngestionPipelineRepository.java, ListFilter.java, ServiceEntityRepository.java, UserRepository.java, WorkflowRepository.java; service:secrets/ SecretsManager.java, SecretsManagerFactory.java, SecretsManagerUpdateExtension.java; service:secrets/converter/ UnmatchedOptions.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, ServiceConnectionEntityInterface.java, ServiceEntityInterface.java, EnumInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (4): schema:entity/automations/ workflow.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json; schema:type/ include.json

## SecretsUtil.java
- 이 파일을 씀 (5): service:jdbi3/ ServiceEntityRepository.java; service:resources/services/ ServiceEntityResource.java; service:secrets/ SecretsManager.java; service:secrets/masker/ ConnectionSecretsGuard.java, PasswordEntityMasker.java
- 이 파일이 씀 (6): service:exception/ InvalidServiceConnectionException.java; service:secrets/converter/ ClassConverterFactory.java, UnmatchedOptions.java, ClassConverter.java; service:util/ ReflectionUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/ serviceType.json; schema:security/ssl/ validateSSLClientConfig.json

## SharedSecretReferences.java
- 이 파일을 씀 (1): service:secrets/ SecretMapOwnership.java
- 이 파일이 씀 (7): service:/ Entity.java; service:jdbi3/ CoreRelationshipDAOs.java, EntityRepository.java; service:secrets/ SecretsManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/automations/ workflow.json; schema:entity/services/ serviceType.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## StoredReferences.java
- 이 파일을 씀 (2): service:secrets/ RowReferences.java, SecretPathMigrationRun.java
- 이 파일이 씀 (2): service:fernet/ Fernet.java; service:secrets/ SecretsManager.java

## WorkflowSinkSecrets.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (3): service:fernet/ Fernet.java; service:secrets/masker/ PasswordEntityMasker.java, WorkflowDefinitionMasker.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowDefinition.json
