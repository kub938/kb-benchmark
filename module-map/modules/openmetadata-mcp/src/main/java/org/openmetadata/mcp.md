# openmetadata-mcp/src/main/java/org/openmetadata/mcp

MCP 서버 본체. McpServer 가 도구와 프롬프트를 등록하고 stateless 전송을 붙이며, McpUtils 가 도구 정의 JSON 을 읽고 OAuthWellKnownFilter 가 well-known 경로를 처리한다.

## AuthEnrichedMcpContextExtractor.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 이 파일이 씀 (1): service:security/ JwtFilter.java

## McpServer.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpUtils.java
- 이 파일이 씀 (14): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ AuthEnrichedMcpContextExtractor.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts/ DefaultPromptsContext.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/jobs/ OAuthTokenCleanupScheduler.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:apps/ McpServerProvider.java; service:apps/bundles/mcp/ McpAppConstants.java; service:limits/ Limits.java; service:security/ Authorizer.java, JwtFilter.java; service:security/auth/ SecurityConfigurationManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## McpUtils.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts/ DefaultPromptsContext.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; service:security/ JwtFilter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## OAuthWellKnownFilter.java
- 이 파일이 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
