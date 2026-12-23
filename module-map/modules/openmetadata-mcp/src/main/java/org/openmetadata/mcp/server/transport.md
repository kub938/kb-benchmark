# openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport

MCP HTTP 전송 계층. HttpServletStatelessServerTransport 가 JSON-RPC 요청을 받고, OAuthHttpStatelessServerTransportProvider 가 OAuth 경로, CORS, 인증을 처리한다.

## HttpServletStatelessServerTransport.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ OAuthWellKnownFilter.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ JsonRpcErrorBody.java

## JsonRpcErrorBody.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ HttpServletStatelessServerTransport.java, OAuthHttpStatelessServerTransportProvider.java

## OAuthHttpStatelessServerTransportProvider.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java, OAuthWellKnownFilter.java
- 이 파일이 씀 (34): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/ AuthEnrichedMcpContextExtractor.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ AuthorizationCode.java, OAuthAuthorizationServerProvider.java, OAuthClientInformation.java, OAuthClientMetadata.java, OAuthMetadata.java, OAuthToken.java, ProtectedResourceMetadata.java, RefreshToken.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/exception/ TokenException.java, RegistrationException.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ AuthorizationHandler.java, RegistrationHandler.java, RevocationHandler.java, BasicAuthLoginServlet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/html/ HtmlTemplates.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/middleware/ ClientAuthenticator.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/model/ AuthorizationErrorResponse.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ OAuthClientRepository.java, OAuthTokenRepository.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/util/ ClientCredentialsExtractor.java, McpResourceUri.java, UriUtils.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ HttpServletStatelessServerTransport.java, JsonRpcErrorBody.java; service:security/ JwtFilter.java, McpClientPolicy.java, TokenAudience.java; service:security/auth/ SecurityConfigurationManager.java; service:security/credentials/ CredentialUnavailableException.java; service:security/jwt/ JWTTokenGenerator.java; service:socket/ SocketAddressFilter.java
- 쓰는 스키마 (1): schema:entity/services/connections/metadata/ openMetadataConnection.json
