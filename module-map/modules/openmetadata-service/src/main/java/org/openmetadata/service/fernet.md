# openmetadata-service/src/main/java/org/openmetadata/service/fernet

Fernet 대칭키로 비밀 값을 암호화하고 복호화하는 Fernet 클래스. encrypt, decrypt, encryptIfApplies 와 웹훅 비밀키 암호화를 제공한다.

## Fernet.java
- 이 파일을 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ OAuthTokenRepository.java; service:/ OpenMetadataApplication.java; service:apps/ AbstractNativeApplication.java; service:jdbi3/ EventSubscriptionRepository.java, SystemRepository.java; service:resources/events/subscription/ EventSubscriptionMapper.java; service:secrets/ SecretsManager.java; service:secrets/masker/ PasswordEntityMasker.java; service:security/session/ SessionService.java; service:util/ OAuth2TokenManager.java, OpenMetadataOperations.java, SubscriptionUtil.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ OpenMetadataApplicationConfig.java; service:exception/ CatalogExceptionMessage.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:configuration/ fernetConfiguration.json; schema:entity/events/ webhook.json; schema:entity/events/authentication/ webhookBearerAuth.json, webhookOAuth2Config.json; schema:events/ eventSubscription.json
