# openmetadata-service/src/main/java/org/openmetadata/service/security/saml

SAML 로그인 서블릿. SamlLoginServlet, SamlAssertionConsumerServlet, SamlLogoutServlet, SamlMetadataServlet, SamlSettingsHolder, SamlResponseValidator 가 IdP 응답을 처리한다.

## JwtTokenCacheManager.java
- 이 파일을 씀 (2): service:resources/teams/ UserResource.java; service:security/ JwtFilter.java
- 이 파일이 씀 (1): service:security/jwt/ JWTTokenGenerator.java
- 쓰는 스키마 (1): schema:auth/ logoutRequest.json

## OMMicrometerHttpFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## SamlAssertionConsumerServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (6): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java, TestLoginCallbackPage.java; service:security/auth/ SamlAuthServletHandler.java, TestLoginRoundTrip.java, TestLoginSessions.java

## SamlLoginServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java

## SamlLogoutServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java

## SamlMetadataServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:security/saml/ SamlSettingsHolder.java

## SamlResponseValidator.java
- 이 파일을 씀 (2): service:security/auth/ SamlAuthServletHandler.java; service:security/saml/ TestLoginSamlHandler.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ AuthenticationException.java

## SamlSettingsHolder.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java; service:security/auth/ SamlAuthServletHandler.java; service:security/saml/ SamlMetadataServlet.java, TestLoginSamlHandler.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ OpenMetadataApplicationConfig.java; service:security/ TokenValidityResolver.java; service:security/auth/ SecurityConfigurationManager.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:security/client/ samlSSOClientConfig.json

## SamlTokenRefreshServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java

## TestLoginSamlHandler.java
- 이 파일을 씀 (1): service:security/auth/ TestLoginRoundTrip.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ SamlIdentityResolver.java; service:security/auth/ TestLoginService.java, TestLoginStageRecorder.java; service:security/saml/ SamlResponseValidator.java, SamlSettingsHolder.java
- 쓰는 스키마 (3): schema:configuration/ securityConfiguration.json; schema:security/client/ samlSSOClientConfig.json; schema:system/ testLoginResult.json
