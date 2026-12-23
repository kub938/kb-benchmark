# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/mcp

MCP 서비스 REST API. McpServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 McpServiceMapper 가 변환한다.

## McpServiceMapper.java
- 이 파일을 씀 (1): service:resources/services/mcp/ McpServiceResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/services/ createMcpService.json; schema:entity/services/ mcpService.json

## McpServiceResource.java
- 이 파일을 씀 (1): service:jdbi3/ McpServiceRepository.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ McpServiceRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/mcp/ McpServiceMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (9): schema:api/data/ restoreEntity.json; schema:api/services/ createMcpService.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ mcpService.json, serviceType.json; schema:entity/services/connections/ testConnectionResult.json; schema:type/ changeEvent.json, entityHistory.json, include.json
