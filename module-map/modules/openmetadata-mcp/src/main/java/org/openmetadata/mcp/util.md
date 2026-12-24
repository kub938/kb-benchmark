# openmetadata-mcp/src/main/java/org/openmetadata/mcp/util

MCP 도구가 함께 쓰는 유틸리티. PageCursor 페이지 커서, ResponseBudget 응답 크기 제한, McpParams 인자 변환, McpResponseTrim 응답 축소, HiddenCharacters 숨은 문자 제거를 맡는다.

## HiddenCharacters.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java

## McpParams.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, FindContextTool.java, GetEntityTool.java, GetLineageTool.java, LineageEdgeFilter.java, McpToolParameters.java, RootCauseAnalysisTool.java, SearchMetadataTool.java, SemanticSearchTool.java, TestDefinitionsTool.java

## McpResponseTrim.java
- 이 파일을 씀 (16): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ AiSkillResource.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ AiSkillPackage.java, CompanyContextTool.java, DefaultToolContext.java, FindContextTool.java, GetEntityTool.java, GetLineageTool.java, GetPersonaContextTool.java, LineageEdgePager.java, MetricVariants.java, RootCauseAnalysisTool.java, SearchMetadataTool.java, SemanticSearchTool.java, TestDefinitionsTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ ResponseBudget.java, VectorPagingContract.java
- 이 파일이 씀 (2): service:security/auth/ SecurityConfigurationManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:configuration/ mcpConfiguration.json

## PageCursor.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetLineageTool.java, SearchMetadataTool.java, TestDefinitionsTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ VectorPagingContract.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## RankedHits.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, SemanticSearchTool.java

## ResponseBudget.java
- 이 파일을 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, EntityNeighborhoodTool.java, LineageEdgePager.java, RdfBody.java, RootCauseAnalysisTool.java, SearchMetadataTool.java, SemanticSearchTool.java, TestDefinitionsTool.java
- 이 파일이 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java

## VectorPagingContract.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, GetLineageTool.java, SemanticSearchTool.java
- 이 파일이 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java, PageCursor.java; service:search/vector/utils/ DTOs.java
