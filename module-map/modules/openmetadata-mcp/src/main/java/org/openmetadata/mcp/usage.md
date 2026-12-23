# openmetadata-mcp/src/main/java/org/openmetadata/mcp/usage

MCP 도구 호출을 한 건씩 DB 에 기록하는 McpUsageRecorder. record 가 실패해도 도구 실행에는 영향을 주지 않는다.

## McpUsageRecorder.java
- 이 파일이 씀 (6): service:/ Entity.java; service:apps/ AbstractNativeApplication.java, ApplicationContext.java; service:apps/bundles/mcp/ McpAppConstants.java; service:jdbi3/ CollectionDAO.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java
- 쓰는 스키마 (3): schema:entity/applications/ app.json, appExtension.json; schema:entity/applications/mcp/ mcpToolCallUsage.json
