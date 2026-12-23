# openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers

MCP OAuth 핸들러와 서블릿. AuthorizationHandler, RegistrationHandler(RFC 7591), RevocationHandler, BasicAuthLoginServlet, SSO 콜백을 받는 McpCallbackServlet 을 둔다.

## AuthorizationHandler.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ AuthorizationParams.java, InvalidRedirectUriException.java, InvalidScopeException.java, OAuthAuthorizationServerProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/exception/ AuthorizeException.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/model/ AuthorizationErrorResponse.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/util/ McpResourceUri.java, UriUtils.java; service:security/ McpClientPolicy.java; service:security/auth/ SecurityConfigurationManager.java

## BasicAuthLoginServlet.java
- 이 파일이 씀 (17): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthClientMetadata.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/html/ HtmlTemplates.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ McpPendingAuthRequestRepository.java, OAuthClientRepository.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/util/ UriUtils.java; service:/ Entity.java; service:exception/ CatalogExceptionMessage.java, CustomExceptionMessage.java; service:jdbi3/ McpGrantTransaction.java; service:jdbi3/oauth/ OAuthRecords.java; service:security/ AuthenticationException.java; service:security/auth/ AuthenticatorHandler.java, LdapAuthenticator.java, LoginAttemptCache.java, NoopAuthenticator.java, SecurityConfigurationManager.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 쓰는 스키마 (2): schema:entity/teams/ user.json; schema:type/ include.json

## McpCallbackServlet.java
- 이 파일이 씀 (13): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ McpPendingAuthRequestRepository.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/util/ UriUtils.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/validators/ IdTokenValidator.java; service:/ Entity.java; service:jdbi3/ SystemRepository.java; service:jdbi3/oauth/ OAuthRecords.java; service:security/ AuthenticationCodeFlowHandler.java, OidcIdentityResolver.java, SecurityUtil.java, SignInFailure.java; service:security/auth/ SecurityConfigurationManager.java; service:util/ UserUtil.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java
- 쓰는 스키마 (3): schema:configuration/ mcpConfiguration.json, openMetadataBaseUrlConfiguration.json; schema:settings/ settings.json

## RegistrationHandler.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (6): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthClientInformation.java, OAuthClientMetadata.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/exception/ RegistrationException.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ OAuthClientRepository.java; service:security/ McpClientPolicy.java; service:security/auth/ SecurityConfigurationManager.java

## RevocationHandler.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ OAuthTokenRepository.java
