# openmetadata-service/src/main/java/org/openmetadata/service/resources/rdf

RDF 관련 REST API. RdfResource 가 SPARQL, 그래프, 추론 규칙, 저장 쿼리를 제공하고 LodResource 가 내용 협상을, RdfSqlResource 가 SQL→SPARQL 변환을 맡는다.

## AgentSparqlTransport.java
- 이 파일을 씀 (2): service:exception/ CatalogGenericExceptionMapper.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/agent/ AgentSparqlException.java, AgentSparqlFailures.java; service:resources/rdf/ RdfResource.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/rdf/ agentSparqlError.json, agentSparqlQuery.json

## LodResource.java
- 이 파일이 씀 (8): service:/ OpenMetadataApplicationConfigHolder.java; service:rdf/ RdfEntityTypeValidator.java, RdfSerializationFormat.java; service:resources/ Collection.java; service:resources/rdf/ RdfResource.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourceDescriptor.json

## RdfQueryResourceContext.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RdfMcpTool.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:security/policyevaluator/ ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, tagLabel.json

## RdfReindexResource.java
- 이 파일이 씀 (7): service:/ Entity.java; service:exception/ BadRequestException.java; service:jdbi3/ CollectionDAO.java, RdfInfraDAOs.java; service:rdf/ RdfExcludedEntities.java; service:resources/ Collection.java; service:security/ Authorizer.java
- 쓰는 스키마 (1): schema:api/rdf/ rdfReindexFailuresResponse.json
- API (1): ui:rest/ rdfAPI.ts

## RdfResource.java
- 이 파일을 씀 (2): service:resources/rdf/ AgentSparqlTransport.java, LodResource.java
- 이 파일이 씀 (40): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ DocumentRepository.java, OntologyConceptBindingStore.java; service:ontology/ OntologyAiAvailability.java, OntologyBindingGraphLinks.java, OntologyConceptBindingService.java; service:rdf/ OntologyDocument.java, RdfEntityDiffService.java, RdfEntityTypeValidator.java, RdfGraphService.java, RdfProjectionStateResolver.java, RdfRepository.java, RdfSparqlService.java, RdfValidationService.java, SavedSparqlQueryService.java, SavedSparqlQueryStore.java, SparqlQueryExecutionGuard.java; service:rdf/agent/ AgentSparqlAudit.java, AgentSparqlCaller.java, AgentSparqlResult.java, AgentSparqlService.java; service:rdf/extension/ CustomOntologyRepository.java, CustomOntologyValidator.java; service:rdf/federation/ SparqlFederationGuard.java; service:rdf/inference/ InferenceRuleService.java, InferenceRuleValidator.java; service:rdf/insights/ RdfInsightsService.java; service:rdf/semantic/ SemanticSearchEngine.java; service:resources/ Collection.java; service:resources/rdf/ AgentSparqlTransport.java, RdfQueryResourceContext.java; service:resources/settings/ SettingsCache.java; service:security/ AuthorizationException.java, Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (18): schema:api/configuration/rdf/ customOntology.json, inferenceMaterializationResult.json, inferenceRule.json, inferenceRuleList.json, inferenceRuleStatus.json; schema:api/data/ rdfEntityDiff.json; schema:api/rdf/ agentSparqlError.json, agentSparqlQuery.json, agentSparqlResponse.json, entityGraph.json, rdfInferenceStatus.json, rdfStatus.json, savedSparqlQueries.json, sparqlQuery.json; schema:configuration/ sparqlQuerySettings.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:settings/ settings.json; schema:type/ include.json
- API (2): ui:rest/ ontologyAPI.ts, rdfAPI.ts

## RdfSqlResource.java
- 이 파일이 씀 (4): service:/ OpenMetadataApplicationConfig.java; service:rdf/sql2sparql/ SqlToSparqlService.java; service:resources/ Collection.java; service:security/ Authorizer.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json
