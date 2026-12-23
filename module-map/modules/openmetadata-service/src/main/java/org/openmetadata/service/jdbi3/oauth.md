# openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/oauth

OAuth 2.0 클라이언트, 인가 코드, 액세스와 리프레시 토큰, MCP 인증 요청, SSO Test Login 세션(SsoTestLoginSession)을 DB 에 저장하는 레코드 클래스 OAuthRecords.

## OAuthRecords.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java, McpCallbackServlet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ McpPendingAuthRequestRepository.java, OAuthAuthorizationCodeRepository.java, OAuthClientRepository.java, OAuthTokenRepository.java; service:jdbi3/ OAuthDAOs.java, SystemTokenDAOs.java; service:security/auth/ JdbiTestLoginSessionStore.java
