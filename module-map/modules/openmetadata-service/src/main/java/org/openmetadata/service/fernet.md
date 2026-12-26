# openmetadata-service/src/main/java/org/openmetadata/service/fernet

Fernet 암호화. Fernet 이 문자열 비밀값을 암호화하고 복호화하며, KeyRing 이 설정된 키 목록에서 기본 키로 봉인하고 여러 키로 토큰을 열어 본다.

## Fernet.java
- 설명: Fernet 암호화 싱글톤. isTokenized 는 'fernet:' 접두사만 보고 암호화 여부를 판단하고, encryptIfApplies 는 접두사가 있으면 암호화를 건너뛰며, decrypt 는 접두사를 떼어 Token.fromString 으로 해석해 KeyRing 의 키로 복호화한다. SystemRepository, SecretsManager, SettingsSecrets 등 40여 곳이 isTokenized 를 쓴다.
- 이 파일을 씀 (31): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ OAuthTokenRepository.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java; service:/ OpenMetadataApplication.java; service:alerting/channel/ ConfigSecrets.java, DestinationSecretGuards.java, ProfileWebhookSecrets.java; service:config/source/ SettingsSecrets.java; service:fernet/ KeyRing.java; service:fernet/rotation/ Dialect.java, FernetKeyRotation.java, FernetTokens.java, RedisTokenStore.java; service:jdbi3/ SystemRepository.java; service:migration/utils/v208/ ConnectionSecretsEncryptionMigration.java; service:migration/utils/v210/ AuthenticationSecretsEncryptionMigration.java, WebhookSecretsMigration.java; service:resources/ontology/ OntologyResource.java; service:secrets/ OwnedSecrets.java, RowReferences.java, SecretPathMigrationRun.java, SecretsManager.java, StoredReferences.java, WorkflowSinkSecrets.java; service:secrets/masker/ ConnectionSecretsGuard.java, PasswordEntityMasker.java, WorkflowDefinitionMasker.java, WorkflowDefinitionSecretGuards.java; service:security/auth/ TestLoginPendingState.java; service:security/session/ SessionService.java; service:util/ ListCursors.java, OpenMetadataOperations.java
- 이 파일이 씀 (3): service:/ OpenMetadataApplicationConfig.java; service:exception/ CatalogExceptionMessage.java; service:fernet/ KeyRing.java
- 쓰는 스키마 (1): schema:configuration/ fernetConfiguration.json

## KeyRing.java
- 이 파일을 씀 (6): service:fernet/ Fernet.java; service:fernet/rotation/ FernetKeyRotation.java, FernetSweep.java, FernetTokens.java; service:security/session/ CurrentKeySessionStore.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (2): service:fernet/ Fernet.java, Opening.java

## Opening.java
- 이 파일을 씀 (2): service:fernet/ KeyRing.java; service:fernet/rotation/ FernetTokens.java
