# openmetadata-mcp/src/main/java/org/openmetadata/mcp

MCP 서버의 시작과 요청 처리를 맡는다. McpServer 가 도구와 프롬프트를 등록하고, McpAvailabilityFilter, OAuthWellKnownFilter, ToolCallLimiter 가 접근과 호출 횟수를 제어한다.

## AiSkillResource.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ AiSkillPackage.java, GetEntityTool.java, SearchMetadataTool.java
- 이 파일이 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java; service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## AuthEnrichedMcpContextExtractor.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (1): service:security/ JwtFilter.java

## McpAvailabilityFilter.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java, OAuthWellKnownFilter.java
- 이 파일이 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ HttpServletStatelessServerTransport.java; service:/ Entity.java; service:apps/bundles/mcp/ McpAppConstants.java; service:security/auth/ SecurityConfigurationManager.java
- 쓰는 스키마 (3): schema:configuration/ mcpConfiguration.json; schema:entity/applications/ app.json; schema:type/ include.json

## McpServer.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpUtils.java
- 이 파일이 씀 (39): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/ AuthEnrichedMcpContextExtractor.java, McpAvailabilityFilter.java, McpToolMetrics.java, ToolCallLimiter.java, AiSkillResource.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts/ DefaultPromptsContext.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java, McpCallbackServlet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/jobs/ OAuthTokenCleanupScheduler.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository/ McpPendingAuthRequestRepository.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/util/ McpResourceUri.java, UriUtils.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ JsonRpcErrorBody.java, OAuthHttpStatelessServerTransportProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/usage/ McpCaller.java, McpUsageRecorder.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ HiddenCharacters.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:apps/ McpServerProvider.java, ApplicationContext.java; service:apps/bundles/mcp/ McpAppConstants.java, McpToolRegistry.java; service:jdbi3/ SystemRepository.java; service:limits/ Limits.java; service:rdf/ RdfRepository.java; service:security/ Authorizer.java, ImpersonationDeniedException.java, ImpersonationTargetNotFoundException.java, JwtFilter.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java, SecurityConfigurationManager.java; service:security/credentials/ CredentialUnavailableException.java; service:util/ PerRequestContextCleaner.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, mcpConfiguration.json; schema:entity/applications/mcp/ mcpToolCallUsage.json

## McpToolMetrics.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java
- 이 파일이 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java; service:monitoring/ MetricUtils.java
- 쓰는 스키마 (1): schema:entity/applications/mcp/ mcpToolCallUsage.json

## McpUtils.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts/ DefaultPromptsContext.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## OAuthWellKnownFilter.java
- 이 파일이 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpAvailabilityFilter.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ HttpServletStatelessServerTransport.java, OAuthHttpStatelessServerTransportProvider.java

## ToolCallLimiter.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java
