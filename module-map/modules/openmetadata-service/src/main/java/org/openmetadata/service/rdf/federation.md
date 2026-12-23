# openmetadata-service/src/main/java/org/openmetadata/service/rdf/federation

SPARQL 페더레이션 방어. SparqlFederationGuard 가 쿼리의 SERVICE 절 엔드포인트를 허용 목록과 비교하고 SparqlQueryWalker 가 서브쿼리를 포함해 모든 패턴을 순회한다.

## SparqlFederationGuard.java
- 이 파일을 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SparqlQueryTool.java; service:ontology/ OntologyAiService.java, OntologyDraftQuery.java, OntologyReleaseQuery.java; service:rdf/ OntologySparqlQueryService.java, OntologySparqlQueryValidator.java, RdfSparqlService.java; service:rdf/agent/ AgentSparqlService.java; service:resources/glossary/ GlossaryResource.java; service:resources/ontology/ OntologyAiResource.java, OntologyResource.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (1): service:rdf/federation/ SparqlQueryWalker.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## SparqlQueryWalker.java
- 이 파일을 씀 (2): service:rdf/agent/ AgentSparqlQueryInspector.java; service:rdf/federation/ SparqlFederationGuard.java
