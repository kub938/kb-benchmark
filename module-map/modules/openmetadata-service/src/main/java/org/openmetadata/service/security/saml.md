# openmetadata-service/src/main/java/org/openmetadata/service/security/saml

SAML 로그인용 서블릿 모음. SamlLoginServlet, SamlAssertionConsumerServlet, SamlLogoutServlet, SamlMetadataServlet 이 IdP 와 연동하고 SamlSettingsHolder 가 설정을 보관한다.

## JwtTokenCacheManager.java
- 이 파일을 씀 (2): service:resources/teams/ UserResource.java; service:security/ JwtFilter.java
- 이 파일이 씀 (1): service:security/jwt/ JWTTokenGenerator.java
- 쓰는 스키마 (1): schema:auth/ logoutRequest.json

## OMMicrometerHttpFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## SamlAssertionConsumerServlet.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java

## SamlLoginServlet.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java

## SamlLogoutServlet.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## SamlMetadataServlet.java
- 이 파일이 씀 (1): service:security/saml/ SamlSettingsHolder.java

## SamlSettingsHolder.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:security/auth/ SamlAuthServletHandler.java; service:security/saml/ SamlMetadataServlet.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ OpenMetadataApplicationConfig.java; service:security/ TokenValidityResolver.java; service:security/auth/ SecurityConfigurationManager.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:security/client/ samlSSOClientConfig.json

## SamlTokenRefreshServlet.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java
