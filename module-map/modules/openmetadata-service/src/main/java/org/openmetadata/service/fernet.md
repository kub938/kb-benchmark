# openmetadata-service/src/main/java/org/openmetadata/service/fernet

Fernet 대칭키로 비밀 값을 암호화하고 복호화하는 Fernet 클래스. encrypt, decrypt, encryptIfApplies, 기본 키로 복호화하는 decryptWithPrimaryKey 를 제공한다.

## Fernet.java
- 이 파일을 씀 (19): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ OAuthTokenRepository.java; service:/ OpenMetadataApplication.java; service:alerting/channel/webhook/ SecretWebhookConfigRules.java, WebhookRequests.java; service:apps/ AbstractNativeApplication.java; service:config/source/ SettingsSecrets.java; service:jdbi3/ SystemRepository.java; service:migration/utils/v210/ AuthenticationSecretsEncryptionMigration.java; service:resources/ontology/ OntologyResource.java; service:secrets/ SecretsManager.java, WorkflowSinkSecrets.java; service:secrets/masker/ ConnectionSecretsGuard.java, PasswordEntityMasker.java, WorkflowDefinitionMasker.java, WorkflowDefinitionSecretGuards.java; service:security/auth/ TestLoginPendingState.java; service:security/session/ SessionService.java; service:util/ OAuth2TokenManager.java, OpenMetadataOperations.java
- 이 파일이 씀 (2): service:/ OpenMetadataApplicationConfig.java; service:exception/ CatalogExceptionMessage.java
- 쓰는 스키마 (1): schema:configuration/ fernetConfiguration.json
