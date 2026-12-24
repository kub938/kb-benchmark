# openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/middleware

OAuth 클라이언트의 client_id 와 client_secret 을 검증하는 ClientAuthenticator. 실패하면 AuthenticationException 을 던진다.

## ClientAuthenticator.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthAuthorizationServerProvider.java, OAuthClientInformation.java
