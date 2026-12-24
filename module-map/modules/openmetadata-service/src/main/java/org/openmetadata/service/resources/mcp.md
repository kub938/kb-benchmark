# openmetadata-service/src/main/java/org/openmetadata/service/resources/mcp

MCP 연동용 REST API. McpOAuthClientResource 가 OAuth 클라이언트 목록, 토큰 폐기, 삭제를 맡고 McpUsageResource 가 도구 호출 사용량을 요약, 이력, 도구별, 사용자별로 읽기 전용 조회한다.

## McpConnectionResource.java
- 이 파일이 씀 (4): service:resources/ Collection.java; service:resources/mcp/ McpConnectionService.java; service:security/ Authorizer.java, IdentityEndpoint.java
- 쓰는 스키마 (1): schema:api/mcp/ mcpConnectionList.json
- API (1): ui:rest/ mcpConfigAPI.ts

## McpConnectionService.java
- 이 파일을 씀 (1): service:resources/mcp/ McpConnectionResource.java
- 이 파일이 씀 (6): service:/ Entity.java; service:apps/bundles/mcp/ McpAppConstants.java; service:jdbi3/ CollectionDAO.java, McpConnectionDAO.java, McpGrantTransaction.java; service:resources/mcp/ McpUsageResource.java
- 쓰는 스키마 (7): schema:api/mcp/ mcpConnection.json, mcpConnectionList.json; schema:auth/ emailVerificationToken.json; schema:entity/applications/ appExtension.json; schema:entity/applications/mcp/ mcpToolCallUsage.json; schema:type/ entityRelationship.json, paging.json

## McpOAuthClientResource.java
- 이 파일이 씀 (5): service:/ Entity.java; service:jdbi3/ OAuthDAOs.java; service:resources/ Collection.java; service:security/ Authorizer.java, IdentityEndpoint.java
- 쓰는 스키마 (3): schema:api/mcp/ oauthClient.json, oauthClientList.json; schema:type/ paging.json
- API (1): ui:rest/ mcpConfigAPI.ts

## McpUsageResource.java
- 이 파일을 씀 (1): service:resources/mcp/ McpConnectionService.java
- 이 파일이 씀 (5): service:/ Entity.java; service:apps/bundles/mcp/ McpAppConstants.java; service:jdbi3/ AppRepository.java; service:resources/ Collection.java; service:security/ Authorizer.java
- 쓰는 스키마 (4): schema:entity/applications/ app.json, appExtension.json; schema:entity/applications/mcp/ mcpToolCallUsage.json; schema:type/ include.json
