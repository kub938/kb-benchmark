# openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools

MCP 서버가 노출하는 도구 모음. SearchMetadataTool, GetEntityTool, CreateEntityTool, PatchEntityTool, GetLineageTool, SparqlQueryTool 등 엔티티 검색·조회·생성·수정과 지식 그래프 도구를 구현한다.

## CommonUtils.java
- 이 파일을 씀 (7): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, CreateEntityTool.java, CreateTestCaseTool.java, DescribeEntityTypeTool.java, GetEntityTool.java, PatchEntityTool.java, SparqlQueryTool.java
- 이 파일이 씀 (13): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ TeamRepository.java, UserRepository.java, EntityRepository.java; service:resources/context/ ContextMemoryVisibility.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ CreateEntity.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ team.json, user.json; schema:type/ entityReference.json, include.json, tagLabel.json

## CompanyContextTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (19): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, ResponseBudget.java, VectorPagingContract.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:limits/ Limits.java; service:resources/context/ ContextMemoryVisibility.java; service:search/vector/ OpenSearchVectorService.java; service:search/vector/utils/ DTOs.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:entity/policies/accessControl/ resourceDescriptor.json

## CreateEntityTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (22): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, DescribeEntityTypeTool.java, EntityCreationSpec.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:limits/ Limits.java; service:rules/ RuleEngine.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ DescriptionSanitizer.java, EntityUtil.java, FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (13): schema:api/domains/ createDomain.json; schema:entity/classification/ classification.json, tag.json; schema:entity/context/ contextMemory.json; schema:entity/data/ metric.json, page.json; schema:entity/domains/ domain.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEventType.json, entityReference.json, include.json, tagLabel.json, votes.json

## CreateTestCaseTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (17): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ TestCaseRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/dqtests/ TestCaseMapper.java; service:resources/feeds/ MessageParser.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:api/tests/ createTestCase.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ testCase.json

## DefaultToolContext.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SemanticSearchTool.java
- 이 파일이 씀 (29): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpUtils.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, CreateEntityTool.java, CreateTestCaseTool.java, DescribeEntityTypeTool.java, EntityNeighborhoodTool.java, FindByTagTool.java, FindContextTool.java, GetEntityTool.java, GetLineageTool.java, GetPersonaContextTool.java, GetUserContextTool.java, LineageTool.java, McpTool.java, OntologyDescribeTool.java, PatchEntityTool.java, RootCauseAnalysisTool.java, SearchMetadataTool.java, SemanticSearchTool.java, ShaclValidateTool.java, SparqlQueryTool.java, TestDefinitionsTool.java, RdfMcpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java; service:limits/ Limits.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/applications/mcp/ mcpToolCallUsage.json

## DescribeEntityTypeTool.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java, DefaultToolContext.java
- 이 파일이 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, EntityCreationSpec.java, McpTool.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## EntityCreationSpec.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java, DescribeEntityTypeTool.java
- 이 파일이 씀 (5): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, ServiceEntityInterface.java
- 쓰는 스키마 (4): schema:entity/classification/ tag.json; schema:entity/context/ contextMemory.json; schema:entity/data/ page.json; schema:entity/domains/ domain.json

## EntityNeighborhoodTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpEntityReference.java, McpToolParameters.java, RdfBody.java, RdfMcpTool.java, SparqlResultSet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ ResponseBudget.java; service:rdf/ RdfRepository.java; service:security/auth/ CatalogSecurityContext.java

## FindByTagTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (7): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpEntityReference.java, McpToolParameters.java, RdfMcpTool.java, SparqlResultSet.java; service:rdf/ RdfRepository.java, RdfUtils.java; service:security/auth/ CatalogSecurityContext.java

## FindContextTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java; service:/ Entity.java; service:aicontext/ AIContextFinder.java, AIContextFinderAccess.java, AIContextMarkdown.java; service:limits/ Limits.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## GetEntityTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java; service:/ Entity.java; service:aicontext/ AIContextBuilder.java, AIContextMarkdown.java; service:jdbi3/ LineageRepository.java; service:limits/ Limits.java; service:lineage/ LineagePermissionFilter.java; service:search/vector/ OpenSearchVectorService.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ aiContext.json, entityLineage.json, entityReference.json, include.json

## GetLineageTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, ResponseBudget.java; service:/ Entity.java; service:jdbi3/ LineageRepository.java; service:limits/ Limits.java; service:lineage/ LineagePermissionFilter.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityLineage.json, entityReference.json

## GetPersonaContextTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java; service:/ Entity.java; service:aicontext/ PersonaContextAccess.java, PersonaContextBuilder.java, PersonaContextCache.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/teams/ persona.json; schema:type/ include.json

## GetUserContextTool.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java, UserContextSearch.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java, UserContextSearch.java; service:limits/ Limits.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (2): schema:entity/teams/ user.json; schema:type/ entityReference.json

## LineageTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; service:/ Entity.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/lineage/ addLineage.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityLineage.json, entityReference.json, include.json

## McpChangeEventUtil.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java, CreateTestCaseTool.java, PatchEntityTool.java
- 이 파일이 씀 (4): service:/ Entity.java; service:formatter/util/ FormatterUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, changeEventType.json

## McpEntityReference.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ EntityNeighborhoodTool.java, FindByTagTool.java, ShaclValidateTool.java
- 이 파일이 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpToolParameters.java

## McpResponseUtils.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java, CreateTestCaseTool.java, PatchEntityTool.java
- 이 파일이 씀 (2): openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ changeEventType.json, entityHistory.json

## McpTool.java
- 이 파일을 씀 (16): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, CreateEntityTool.java, CreateTestCaseTool.java, DefaultToolContext.java, DescribeEntityTypeTool.java, FindContextTool.java, GetEntityTool.java, GetLineageTool.java, GetPersonaContextTool.java, GetUserContextTool.java, LineageTool.java, PatchEntityTool.java, RootCauseAnalysisTool.java, SearchMetadataTool.java, SemanticSearchTool.java, TestDefinitionsTool.java
- 이 파일이 씀 (3): service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java

## McpToolParameters.java
- 이 파일을 씀 (6): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ EntityNeighborhoodTool.java, FindByTagTool.java, McpEntityReference.java, OntologyDescribeTool.java, ShaclValidateTool.java, SparqlQueryTool.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java

## OntologyDescribeTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpToolParameters.java, RdfBody.java, RdfMcpTool.java; service:rdf/ OntologyDocument.java, RdfIriValidator.java, RdfRepository.java, RdfSerializationFormat.java; service:security/auth/ CatalogSecurityContext.java

## PatchEntityTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:limits/ Limits.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ changeSummaryMap.json

## PersonaSearchScope.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SearchMetadataTool.java, SemanticSearchTool.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:aicontext/ PersonaContextAccess.java, PersonaContextBuilder.java; service:exception/ EntityNotFoundException.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/teams/ persona.json; schema:type/ personaContext.json, personaContextDefinition.json

## RdfBody.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ EntityNeighborhoodTool.java, OntologyDescribeTool.java, ShaclValidateTool.java, SparqlQueryTool.java
- 이 파일이 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ ResponseBudget.java

## RdfMcpTool.java
- 이 파일을 씀 (6): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ EntityNeighborhoodTool.java, FindByTagTool.java, OntologyDescribeTool.java, ShaclValidateTool.java, SparqlQueryTool.java, DefaultToolContext.java
- 이 파일이 씀 (7): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RdfNotEnabledException.java, TypedMcpTool.java; service:limits/ Limits.java; service:rdf/ RdfRepository.java, SparqlQueryExecutionGuard.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java

## RdfNotEnabledException.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RdfMcpTool.java

## RootCauseAnalysisTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java, SearchMetadataTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, ResponseBudget.java; service:/ Entity.java; service:jdbi3/ TestCaseResultRepository.java, EntityTimeSeriesRepository.java; service:limits/ Limits.java; service:search/ SearchListFilter.java, SearchUtils.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (7): schema:api/lineage/ lineageDirection.json, searchLineageRequest.json, searchLineageResult.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ basic.json; schema:type/ entityLineage.json, entityReference.json

## SearchMetadataTool.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java, RootCauseAnalysisTool.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java, PersonaSearchScope.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, PageCursor.java, ResponseBudget.java; service:/ Entity.java; service:limits/ Limits.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json

## SemanticSearchTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (15): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java, McpTool.java, PersonaSearchScope.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, ResponseBudget.java, VectorPagingContract.java; service:/ Entity.java; service:limits/ Limits.java; service:search/vector/ VectorIndexService.java, VectorSearchParameters.java; service:search/vector/utils/ DTOs.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## ShaclValidateTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (7): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpEntityReference.java, McpToolParameters.java, RdfBody.java, RdfMcpTool.java; service:rdf/ RdfRepository.java, RdfValidationService.java; service:security/auth/ CatalogSecurityContext.java

## SparqlQueryTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (9): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpToolParameters.java, RdfBody.java, RdfMcpTool.java; service:rdf/ RdfRepository.java, RdfSparqlService.java, SparqlQueryExecutionGuard.java; service:rdf/federation/ SparqlFederationGuard.java; service:security/auth/ CatalogSecurityContext.java

## SparqlResultSet.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ EntityNeighborhoodTool.java, FindByTagTool.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ SparqlTermFormatter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## TestDefinitionsTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (15): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, PageCursor.java, ResponseBudget.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, TestDefinitionRepository.java, EntityRepository.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ testDefinition.json; schema:type/ include.json

## TypedMcpTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RdfMcpTool.java
- 이 파일이 씀 (3): service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java

## UserContextSearch.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetUserContextTool.java
- 이 파일이 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetUserContextTool.java; service:/ Entity.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json
