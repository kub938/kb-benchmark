# openmetadata-mcp/src/main/java/org/openmetadata/mcp

MCP 서버의 진입점 McpServer. 도구와 프롬프트를 등록하고 stateless 전송을 붙이며, OAuthWellKnownFilter 와 McpUtils 가 well-known 경로와 정의 JSON 로딩을 처리한다.

## AuthEnrichedMcpContextExtractor.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (1): service:security/ JwtFilter.java

## McpServer.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpUtils.java
- 이 파일이 씀 (29): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ AuthEnrichedMcpContextExtractor.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts/ DefaultPromptsContext.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java, McpCallbackServlet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/jobs/ OAuthTokenCleanupScheduler.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ McpPendingAuthRequestRepository.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/util/ UriUtils.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ JsonRpcErrorBody.java, OAuthHttpStatelessServerTransportProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/usage/ McpUsageRecorder.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:apps/ McpServerProvider.java, ApplicationContext.java; service:apps/bundles/mcp/ McpAppConstants.java; service:jdbi3/ SystemRepository.java; service:limits/ Limits.java; service:rdf/ RdfRepository.java; service:security/ Authorizer.java, JwtFilter.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java, SecurityConfigurationManager.java, AuthenticatorHandler.java; service:security/credentials/ CredentialUnavailableException.java; service:util/ PerRequestContextCleaner.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/applications/mcp/ mcpToolCallUsage.json

## McpUtils.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts/ DefaultPromptsContext.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## OAuthWellKnownFilter.java
- 이 파일이 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ HttpServletStatelessServerTransport.java, OAuthHttpStatelessServerTransportProvider.java
