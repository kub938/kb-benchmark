# openmetadata-service/src/main/java/org/openmetadata/service/security/auth/validator

인증 설정 검증기. Auth0, Azure, Cognito, Google, Okta, 사용자 정의 OIDC, SAML 설정의 클라이언트 ID, 비밀, 디스커버리 엔드포인트, 인증서를 점검한다.

## Auth0Validator.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/auth/validator/ OidcDiscoveryValidator.java; service:util/ ValidationErrorBuilder.java, ValidationHttpUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:security/client/ oidcClientConfig.json; schema:system/ securityValidationResponse.json

## AzureAuthValidator.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/auth/validator/ OidcDiscoveryValidator.java; service:util/ ValidationErrorBuilder.java, ValidationHttpUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:security/client/ oidcClientConfig.json; schema:system/ securityValidationResponse.json

## CognitoAuthValidator.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/auth/validator/ OidcDiscoveryValidator.java; service:util/ ValidationErrorBuilder.java, ValidationHttpUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:security/client/ oidcClientConfig.json; schema:system/ securityValidationResponse.json

## CustomOidcValidator.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/auth/validator/ OidcDiscoveryValidator.java; service:util/ ValidationErrorBuilder.java, ValidationHttpUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:security/client/ oidcClientConfig.json; schema:system/ securityValidationResponse.json

## GoogleAuthValidator.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/auth/validator/ OidcDiscoveryValidator.java; service:util/ ValidationErrorBuilder.java, ValidationHttpUtil.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:security/client/ oidcClientConfig.json; schema:system/ securityValidationResponse.json

## OidcDiscoveryValidator.java
- 이 파일을 씀 (7): service:jdbi3/ SystemRepository.java; service:security/auth/validator/ Auth0Validator.java, AzureAuthValidator.java, CognitoAuthValidator.java, CustomOidcValidator.java, GoogleAuthValidator.java, OktaAuthValidator.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:util/ ValidationErrorBuilder.java, ValidationHttpUtil.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:security/client/ oidcClientConfig.json; schema:system/ securityValidationResponse.json

## OktaAuthValidator.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/auth/validator/ OidcDiscoveryValidator.java; service:util/ ValidationErrorBuilder.java, ValidationHttpUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:security/client/ oidcClientConfig.json; schema:system/ securityValidationResponse.json

## SamlValidator.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:util/ ValidationErrorBuilder.java, ValidationHttpUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:security/client/ samlSSOClientConfig.json; schema:system/ securityValidationResponse.json
