# openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth

MCP OAuth 의 데이터 모델. AccessToken, RefreshToken, AuthorizationCode, OAuthClientMetadata, OAuthMetadata(RFC 8414), ProtectedResourceMetadata(RFC 9728) 등을 정의한다.

## AccessToken.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthAuthorizationServerProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ OAuthTokenRepository.java

## AuthorizationCode.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthAuthorizationServerProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java

## AuthorizationParams.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthAuthorizationServerProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ AuthorizationHandler.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java

## InvalidRedirectUriException.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthClientMetadata.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ AuthorizationHandler.java

## InvalidScopeException.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthClientMetadata.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ AuthorizationHandler.java

## OAuthAuthorizationServerProvider.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ AuthorizationHandler.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/middleware/ ClientAuthenticator.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (9): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ AccessToken.java, AuthorizationCode.java, AuthorizationParams.java, OAuthClientInformation.java, OAuthToken.java, RefreshToken.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/exception/ AuthorizeException.java, RegistrationException.java, TokenException.java

## OAuthClientInformation.java
- 이 파일을 씀 (6): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthAuthorizationServerProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ RegistrationHandler.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/middleware/ ClientAuthenticator.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ OAuthClientRepository.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthClientMetadata.java

## OAuthClientMetadata.java
- 이 파일을 씀 (6): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthClientInformation.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ RegistrationHandler.java, BasicAuthLoginServlet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ OAuthClientRepository.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ InvalidRedirectUriException.java, InvalidScopeException.java

## OAuthMetadata.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java

## OAuthToken.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthAuthorizationServerProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java

## ProtectedResourceMetadata.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java

## RefreshToken.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthAuthorizationServerProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ OAuthTokenRepository.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
