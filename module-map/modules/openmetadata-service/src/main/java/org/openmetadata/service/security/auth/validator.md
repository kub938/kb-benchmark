# openmetadata-service/src/main/java/org/openmetadata/service/security/auth/validator

SSO 설정 검증기. Auth0, Azure, Cognito, Okta, Google, 사용자 지정 OIDC 의 클라이언트와 JWKS URL 을 확인하고 SamlValidator 가 SAML IdP 인증서와 로그인 응답을 점검한다.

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

## IdpErrorResponse.java
- 이 파일을 씀 (1): service:security/auth/validator/ SamlValidator.java
- 이 파일이 씀 (2): openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## OidcDiscoveryValidator.java
- 이 파일을 씀 (7): service:jdbi3/ SystemRepository.java; service:security/auth/validator/ Auth0Validator.java, AzureAuthValidator.java, CognitoAuthValidator.java, CustomOidcValidator.java, GoogleAuthValidator.java, OktaAuthValidator.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:util/ ValidationErrorBuilder.java, ValidationHttpUtil.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:security/client/ oidcClientConfig.json; schema:system/ securityValidationResponse.json

## OktaAuthValidator.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/auth/validator/ OidcDiscoveryValidator.java; service:util/ ValidationErrorBuilder.java, ValidationHttpUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:security/client/ oidcClientConfig.json; schema:system/ securityValidationResponse.json

## SamlIdpCertificateGate.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/auth/validator/ SamlValidator.java
- 쓰는 스키마 (4): schema:configuration/ authenticationConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:security/client/ samlSSOClientConfig.json; schema:system/ securityValidationResponse.json

## SamlValidator.java
- 이 파일을 씀 (2): service:jdbi3/ SystemRepository.java; service:security/auth/validator/ SamlIdpCertificateGate.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/auth/validator/ IdpErrorResponse.java; service:security/saml/ SamlCertificates.java, SamlSettingsHolder.java; service:util/ ValidationErrorBuilder.java, ValidationHttpUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:security/client/ samlSSOClientConfig.json; schema:system/ securityValidationResponse.json
