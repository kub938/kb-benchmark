# openmetadata-service/src/main/java/org/openmetadata/service/rdf/agent

에이전트용 SPARQL 엔드포인트. AgentSparqlService 가 SELECT 질의만 검증해 서버 RDF 데이터셋에서 실행하고 오류를 안정적인 코드로 변환한다.

## AgentSparqlAudit.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SparqlQueryTool.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (4): service:rdf/agent/ AgentSparqlCaller.java, AgentSparqlException.java, AgentSparqlFailures.java, AgentSparqlResult.java
- 쓰는 스키마 (1): schema:api/rdf/ agentSparqlError.json

## AgentSparqlCaller.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SparqlQueryTool.java; service:rdf/agent/ AgentSparqlAudit.java; service:resources/rdf/ RdfResource.java

## AgentSparqlException.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ AgentSparqlToolErrors.java, RdfMcpTool.java, SparqlQueryTool.java; service:rdf/agent/ AgentSparqlAudit.java, AgentSparqlFailures.java, AgentSparqlQueryInspector.java, AgentSparqlQueryValidator.java, AgentSparqlResultMapper.java, AgentSparqlService.java; service:resources/rdf/ AgentSparqlTransport.java
- 쓰는 스키마 (2): schema:api/rdf/ agentSparqlError.json, rdfStatus.json

## AgentSparqlFailures.java
- 이 파일을 씀 (3): service:rdf/agent/ AgentSparqlAudit.java, AgentSparqlService.java; service:resources/rdf/ AgentSparqlTransport.java
- 이 파일이 씀 (11): service:exception/ EntityNotFoundException.java; service:rdf/ SparqlQueryExecutionGuard.java, SparqlQueryLimits.java; service:rdf/agent/ AgentSparqlException.java; service:rdf/storage/ JenaFusekiStorage.java, RdfPolicyFilterUnavailableException.java, RdfStorageCircuitOpenException.java; service:security/ AuthenticationException.java, AuthorizationException.java, ImpersonationDeniedException.java, ImpersonationTargetNotFoundException.java
- 쓰는 스키마 (1): schema:api/rdf/ agentSparqlError.json

## AgentSparqlQueryInspector.java
- 이 파일을 씀 (1): service:rdf/agent/ AgentSparqlQueryValidator.java
- 이 파일이 씀 (2): service:rdf/agent/ AgentSparqlException.java; service:rdf/federation/ SparqlQueryWalker.java
- 쓰는 스키마 (1): schema:api/rdf/ agentSparqlError.json

## AgentSparqlQueryPlan.java
- 이 파일을 씀 (3): service:rdf/agent/ AgentSparqlQueryValidator.java, AgentSparqlResultMapper.java, AgentSparqlService.java

## AgentSparqlQueryValidator.java
- 이 파일을 씀 (1): service:rdf/agent/ AgentSparqlService.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ SparqlQueryLimits.java; service:rdf/agent/ AgentSparqlException.java, AgentSparqlQueryInspector.java, AgentSparqlQueryPlan.java
- 쓰는 스키마 (1): schema:api/rdf/ agentSparqlError.json

## AgentSparqlResult.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SparqlQueryTool.java; service:rdf/agent/ AgentSparqlAudit.java, AgentSparqlService.java; service:resources/rdf/ RdfResource.java
- 쓰는 스키마 (1): schema:api/rdf/ agentSparqlResponse.json

## AgentSparqlResultMapper.java
- 이 파일을 씀 (1): service:rdf/agent/ AgentSparqlService.java
- 이 파일이 씀 (6): service:rdf/ SparqlQueryLimits.java; service:rdf/agent/ AgentSparqlException.java, AgentSparqlQueryPlan.java; service:rdf/storage/ SparqlReadResult.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/rdf/ agentSparqlError.json, agentSparqlResponse.json

## AgentSparqlService.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RdfMcpTool.java, SparqlQueryTool.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (15): service:rdf/ RdfRepository.java, RdfSparqlService.java, SparqlQueryExecutionGuard.java, SparqlQueryLimits.java; service:rdf/agent/ AgentSparqlException.java, AgentSparqlFailures.java, AgentSparqlQueryPlan.java, AgentSparqlQueryValidator.java, AgentSparqlResult.java, AgentSparqlResultMapper.java; service:rdf/federation/ SparqlFederationGuard.java; service:rdf/storage/ SparqlReadResult.java; service:security/ ImpersonationContext.java; service:security/listaccess/ AccessScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:api/rdf/ agentSparqlError.json, agentSparqlResponse.json, rdfStatus.json
