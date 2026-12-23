# openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/jobs

만료된 MCP OAuth 토큰을 정리하는 Quartz 작업. OAuthTokenCleanupScheduler 가 주기를 예약하고 OAuthTokenCleanupJob.execute 가 삭제한다.

## OAuthTokenCleanupJob.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/jobs/ OAuthTokenCleanupScheduler.java
- 이 파일이 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ McpPendingAuthRequestRepository.java, OAuthAuthorizationCodeRepository.java, OAuthTokenRepository.java

## OAuthTokenCleanupScheduler.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java
- 이 파일이 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/jobs/ OAuthTokenCleanupJob.java
