# openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository

MCP OAuth 상태를 DB 에 저장하는 저장소. 클라이언트 등록(BCrypt), 인가 코드, 액세스와 리프레시 토큰, 대기 중인 인가 요청을 다룬다.

## McpPendingAuthRequestRepository.java
- 이 파일을 씀 (5): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java, McpCallbackServlet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/jobs/ OAuthTokenCleanupJob.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java
- 이 파일이 씀 (7): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ OAuthTokenRepository.java; service:/ Entity.java; service:jdbi3/ CollectionDAO.java, McpGrantTransaction.java, OAuthDAOs.java; service:jdbi3/oauth/ OAuthRecords.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## OAuthAuthorizationCodeRepository.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/jobs/ OAuthTokenCleanupJob.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java
- 이 파일이 씀 (6): service:/ Entity.java; service:jdbi3/ CollectionDAO.java, McpGrantTransaction.java, OAuthDAOs.java; service:jdbi3/oauth/ OAuthRecords.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## OAuthClientRepository.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java, RegistrationHandler.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ OAuthClientInformation.java, OAuthClientMetadata.java; service:/ Entity.java; service:jdbi3/ CollectionDAO.java, McpGrantTransaction.java, OAuthDAOs.java; service:jdbi3/oauth/ OAuthRecords.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## OAuthTokenRepository.java
- 이 파일을 씀 (5): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ RevocationHandler.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/jobs/ OAuthTokenCleanupJob.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ McpPendingAuthRequestRepository.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (9): openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/ AccessToken.java, RefreshToken.java; service:/ Entity.java; service:fernet/ Fernet.java; service:jdbi3/ CollectionDAO.java, McpGrantTransaction.java, OAuthDAOs.java; service:jdbi3/oauth/ OAuthRecords.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
