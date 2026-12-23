# openmetadata-mcp/src/main/java/org/openmetadata/mcp/usage

McpUsageRecorder. MCP 도구를 호출할 때마다 사용 기록을 한 줄씩 DB 에 남기며, 실패해도 호출에는 영향을 주지 않는다.

## McpUsageRecorder.java
- 이 파일이 씀 (6): service:/ Entity.java; service:apps/ AbstractNativeApplication.java, ApplicationContext.java; service:apps/bundles/mcp/ McpAppConstants.java; service:jdbi3/ CollectionDAO.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/applications/ app.json, appExtension.json; schema:entity/applications/mcp/ mcpToolCallUsage.json
