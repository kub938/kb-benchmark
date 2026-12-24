# openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools

MCP 도구 구현 모음. SearchMetadataTool, GetEntityTool, GetLineageTool, CreateEntityTool, PatchEntityTool 과 SPARQL, 온톨로지, 컨텍스트 조회 도구를 제공한다.

## AgentSparqlToolErrors.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RdfMcpTool.java, SparqlQueryTool.java
- 이 파일이 씀 (6): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RdfProjectionDegradedException.java, RdfQueryTimeoutException.java, RdfRetryLaterException.java; service:rdf/agent/ AgentSparqlException.java; service:rdf/storage/ RdfPolicyFilterUnavailableException.java; service:security/ AuthorizationException.java
- 쓰는 스키마 (1): schema:api/rdf/ rdfStatus.json

## AiSkillPackage.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetEntityTool.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/ AiSkillResource.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java; service:exception/ EntityNotFoundException.java
- 쓰는 스키마 (1): schema:entity/ai/ aiSkill.json

## ColumnLineageScope.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetLineageTool.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:lineage/ LineageGraphPruner.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ entityLineage.json

## CommonUtils.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, CreateEntityTool.java, CreateTermRelationTool.java, CreateTestCaseTool.java, DescribeEntityTypeTool.java, GetEntityTool.java, GetLineageTool.java, LineageTool.java, PatchEntityTool.java, SparqlQueryTool.java
- 이 파일이 씀 (31): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java, MetricRelationVisibility.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:glossary/ GlossaryTermPropertyVisibility.java; service:jdbi3/ TeamRepository.java, UserRepository.java, EntityRepository.java; service:ontology/ OntologyChangeEvidenceView.java, OntologyConceptBindingService.java; service:resources/ EntityResource.java; service:resources/ai/ AISkillVisibility.java, LLMModelResource.java, McpServerResource.java, PromptTemplateResource.java; service:resources/context/ ContextMemoryDocumentAccess.java, ContextMemoryEvidenceAccess.java, ContextMemoryVisibility.java; service:resources/feeds/ AnnouncementVisibility.java; service:security/ AuthorizationException.java, Authorizer.java, ViewPermissionFilter.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java; service:util/ ValidatorUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ CreateEntity.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (13): schema:entity/ai/ aiSkill.json, llmModel.json, mcpServer.json, promptTemplate.json; schema:entity/context/ contextMemory.json; schema:entity/data/ glossaryTerm.json, ontologyChangeSet.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ team.json, user.json; schema:type/ entityReference.json, include.json, tagLabel.json

## CompanyContextTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (27): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, RankedHits.java, ResponseBudget.java, VectorPagingContract.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:limits/ Limits.java; service:resources/context/ ContextMemoryDocumentAccess.java, ContextMemoryVisibility.java; service:search/indexes/ ContextMemoryIndex.java; service:search/vector/ VectorIndexService.java, VectorSearchParameters.java; service:search/vector/utils/ DTOs.java; service:security/ Authorizer.java, DefaultAuthorizer.java, EntityTypeAccess.java, ViewPermissionFilter.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, RowDecisionGate.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json

## CreateEntityTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (24): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, DescribeEntityTypeTool.java, EntityCreationSpec.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:limits/ Limits.java; service:resources/teams/ TeamGrantAuthorizer.java; service:rules/ RuleEngine.java; service:security/ AuthorizationException.java, Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ DescriptionSanitizer.java, EntityUtil.java, FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (15): schema:api/domains/ createDomain.json; schema:entity/classification/ classification.json, tag.json; schema:entity/context/ contextMemory.json; schema:entity/data/ glossaryTerm.json, metric.json, page.json; schema:entity/domains/ domain.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ team.json; schema:type/ changeEventType.json, entityReference.json, include.json, tagLabel.json, votes.json

## CreateTermRelationTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpToolParameters.java; service:/ Entity.java; service:jdbi3/ GlossaryTermRepository.java; service:resources/lineage/ LineageEdgeAccess.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java; service:util/ RestUtil.java
- 쓰는 스키마 (6): schema:entity/data/ glossaryTerm.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEventType.json, entityReference.json, include.json, termRelation.json

## CreateTestCaseTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ TestCaseRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/dqtests/ TestCaseMapper.java, TestCaseWriteAuthRequests.java; service:resources/feeds/ MessageParser.java; service:security/ AuthRequest.java, Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ RestUtil.java, ValidatorUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:api/tests/ createTestCase.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ testCase.json; schema:type/ changeEventType.json

## DefaultToolContext.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java, McpToolMetrics.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SemanticSearchTool.java
- 이 파일이 씀 (34): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpUtils.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, CreateEntityTool.java, CreateTermRelationTool.java, CreateTestCaseTool.java, DescribeEntityTypeTool.java, EntityNeighborhoodTool.java, FindByTagTool.java, FindContextTool.java, GetConceptContextTool.java, GetEntityTool.java, GetLineageTool.java, GetPersonaContextTool.java, GetUserContextTool.java, LineageTool.java, McpTool.java, OntologyDescribeTool.java, PatchEntityTool.java, RootCauseAnalysisTool.java, SearchMetadataTool.java, SemanticSearchTool.java, ShaclValidateTool.java, SparqlQueryTool.java, TestDefinitionsTool.java, RdfMcpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ HiddenCharacters.java, McpResponseTrim.java; service:limits/ Limits.java; service:rdf/storage/ RdfPolicyFilterUnavailableException.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (1): schema:entity/applications/mcp/ mcpToolCallUsage.json

## DescribeEntityTypeTool.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java, DefaultToolContext.java
- 이 파일이 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, EntityCreationSpec.java, McpTool.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## EntityCreationSpec.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java, DescribeEntityTypeTool.java
- 이 파일이 씀 (5): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, ServiceEntityInterface.java
- 쓰는 스키마 (5): schema:entity/classification/ tag.json; schema:entity/context/ contextMemory.json; schema:entity/data/ dataContract.json, page.json; schema:entity/domains/ domain.json

## EntityNeighborhoodTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpEntityReference.java, McpToolParameters.java, RdfBody.java, RdfMcpTool.java, SparqlResultSet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ ResponseBudget.java; service:rdf/ RdfRepository.java; service:rdf/storage/ AccessFilterExactness.java, SparqlReadResult.java; service:security/auth/ CatalogSecurityContext.java; service:security/listaccess/ AccessScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java
- 쓰는 스키마 (1): schema:api/rdf/ rdfStatus.json

## FindByTagTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpEntityReference.java, McpToolParameters.java, RdfMcpTool.java, SparqlResultSet.java; service:rdf/ RdfRepository.java, RdfUtils.java; service:rdf/storage/ AccessFilterExactness.java, SparqlReadResult.java; service:security/auth/ CatalogSecurityContext.java; service:security/listaccess/ AccessScope.java
- 쓰는 스키마 (1): schema:api/rdf/ rdfStatus.json

## FindContextTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (14): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java, MetricRelationVisibility.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java; service:/ Entity.java; service:aicontext/ AIContextFinder.java, AIContextFinderAccess.java, AIContextMarkdown.java; service:limits/ Limits.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## GetConceptContextTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpToolParameters.java, TypedMcpTool.java; service:/ Entity.java; service:aicontext/ AIContextBuilder.java, AIContextMarkdown.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ aiContext.json

## GetEntityTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (28): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/ AiSkillResource.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ AiSkillPackage.java, CommonUtils.java, McpTool.java, MetricVariants.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java; service:/ Entity.java; service:aicontext/ AIContextBuilder.java, AIContextMarkdown.java, PromptText.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ AISkillRepository.java, LineageRepository.java; service:limits/ Limits.java; service:lineage/ LineagePermissionFilter.java; service:ontology/ OntologyChangeSetReadAccess.java; service:search/vector/ PageBodyTextContributor.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (10): schema:entity/ai/ aiSkill.json; schema:entity/data/ metric.json, page.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ user.json; schema:tests/ testCase.json; schema:type/ aiContext.json, entityLineage.json, entityReference.json, include.json

## GetLineageTool.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java, LineageEdgeFilter.java, LineageEdgePager.java
- 이 파일이 씀 (23): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ ColumnLineageScope.java, CommonUtils.java, LineageAssetOwners.java, LineageEdgeFilter.java, LineageEdgePager.java, McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, PageCursor.java, VectorPagingContract.java; service:/ Entity.java; service:jdbi3/ LineageRepository.java; service:limits/ Limits.java; service:lineage/ LineagePermissionFilter.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityLineage.json, entityReference.json, include.json

## GetPersonaContextTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java; service:/ Entity.java; service:aicontext/ PersonaContextAccess.java, PersonaContextBuilder.java, PersonaContextCache.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/teams/ persona.json; schema:type/ include.json, personaContext.json

## GetUserContextTool.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java, UserContextSearch.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java, UserContextSearch.java; service:limits/ Limits.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (2): schema:entity/teams/ user.json; schema:type/ entityReference.json

## LineageAssetOwners.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetLineageTool.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ LineageEdgeFilter.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:type/ entityLineage.json, entityReference.json, include.json

## LineageEdgeFilter.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetLineageTool.java, LineageAssetOwners.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetLineageTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java; service:util/ FullyQualifiedName.java

## LineageEdgePager.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetLineageTool.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetLineageTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java, ResponseBudget.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## LineageTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpTool.java; service:/ Entity.java; service:limits/ Limits.java; service:resources/lineage/ LineageEdgeAccess.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:util/ ValidatorUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/lineage/ addLineage.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityLineage.json, entityReference.json, include.json

## McpChangeEventUtil.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java, CreateTermRelationTool.java, CreateTestCaseTool.java, PatchEntityTool.java
- 이 파일이 씀 (6): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java; service:/ Entity.java; service:events/ ChangeEvents.java; service:security/ ImpersonationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, changeEventType.json

## McpEntityReference.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ EntityNeighborhoodTool.java, FindByTagTool.java, ShaclValidateTool.java
- 이 파일이 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpToolParameters.java

## McpResponseUtils.java
- 이 파일을 씀 (6): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CreateEntityTool.java, CreateTermRelationTool.java, CreateTestCaseTool.java, McpChangeEventUtil.java, PatchEntityTool.java
- 이 파일이 씀 (17): service:/ Entity.java; service:alerting/channel/ DestinationSecrets.java, ProfileWebhookSecrets.java; service:fernet/ Fernet.java; service:jdbi3/ ServiceEntityRepository.java; service:secrets/ SecretsManager.java; service:secrets/masker/ EntityMasker.java, EntityMaskerFactory.java, McpServerMasker.java, PasswordEntityMasker.java, WorkflowDefinitionMasker.java; service:security/ Authorizer.java, ServiceConnectionAccess.java; service:security/policyevaluator/ ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (11): schema:entity/ai/ mcpServer.json; schema:entity/automations/ workflow.json; schema:entity/data/ metricGroup.json; schema:entity/services/ serviceType.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ team.json, user.json; schema:events/ eventSubscription.json; schema:governance/workflows/ workflowDefinition.json; schema:type/ changeEventType.json, entityHistory.json

## McpTool.java
- 이 파일을 씀 (16): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, CreateEntityTool.java, CreateTestCaseTool.java, DefaultToolContext.java, DescribeEntityTypeTool.java, FindContextTool.java, GetEntityTool.java, GetLineageTool.java, GetPersonaContextTool.java, GetUserContextTool.java, LineageTool.java, PatchEntityTool.java, RootCauseAnalysisTool.java, SearchMetadataTool.java, SemanticSearchTool.java, TestDefinitionsTool.java
- 이 파일이 씀 (3): service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java

## McpToolParameters.java
- 이 파일을 씀 (9): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateTermRelationTool.java, EntityNeighborhoodTool.java, FindByTagTool.java, GetConceptContextTool.java, McpEntityReference.java, OntologyDescribeTool.java, RdfMcpTool.java, ShaclValidateTool.java, SparqlQueryTool.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java

## MetricRelationVisibility.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, FindContextTool.java, SemanticSearchTool.java
- 이 파일이 씀 (6): service:/ Entity.java; service:jdbi3/ MetricGroupRepository.java, MetricRepository.java; service:resources/metrics/ MetricResource.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:entity/data/ metric.json, metricGroup.json; schema:type/ entityReference.json

## MetricVariants.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetEntityTool.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java; service:/ Entity.java; service:jdbi3/ MetricRepository.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/data/ createMetric.json; schema:entity/data/ metric.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, include.json

## OntologyDescribeTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpToolParameters.java, RdfBody.java, RdfMcpTool.java; service:rdf/ OntologyDocument.java, RdfIriValidator.java, RdfRepository.java, RdfSerializationFormat.java; service:rdf/storage/ AccessFilterExactness.java, SparqlReadResult.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/listaccess/ AccessScope.java
- 쓰는 스키마 (1): schema:api/rdf/ rdfStatus.json

## PatchEntityTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (18): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java, ServiceEntityRepository.java; service:limits/ Limits.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ ResourceContext.java, ResourceContextInterface.java; service:util/ BoundedJsonPatch.java, JsonPatchUtils.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ changeSummaryMap.json

## PersonaSearchScope.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SearchMetadataTool.java, SemanticSearchTool.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:aicontext/ PersonaContextAccess.java, PersonaContextCache.java; service:exception/ EntityNotFoundException.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/teams/ persona.json; schema:type/ personaContext.json

## RdfBody.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ EntityNeighborhoodTool.java, OntologyDescribeTool.java, ShaclValidateTool.java, SparqlQueryTool.java
- 이 파일이 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ ResponseBudget.java

## RdfMcpTool.java
- 이 파일을 씀 (6): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ EntityNeighborhoodTool.java, FindByTagTool.java, OntologyDescribeTool.java, ShaclValidateTool.java, SparqlQueryTool.java, DefaultToolContext.java
- 이 파일이 씀 (18): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ AgentSparqlToolErrors.java, McpToolParameters.java, RdfNotEnabledException.java, TypedMcpTool.java; service:/ Entity.java; service:limits/ Limits.java; service:rdf/ RdfProjectionStateResolver.java, RdfRepository.java, SparqlQueryExecutionGuard.java; service:rdf/agent/ AgentSparqlException.java, AgentSparqlService.java; service:resources/rdf/ RdfQueryResourceContext.java; service:security/ AuthorizationException.java, Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/listaccess/ AccessScope.java; service:security/policyevaluator/ OperationContext.java
- 쓰는 스키마 (2): schema:api/rdf/ rdfStatus.json; schema:entity/policies/accessControl/ resourceDescriptor.json

## RdfNotEnabledException.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RdfMcpTool.java

## RdfProjectionDegradedException.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ AgentSparqlToolErrors.java

## RdfQueryTimeoutException.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ AgentSparqlToolErrors.java

## RdfRetryLaterException.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ AgentSparqlToolErrors.java

## ReadableTestDefinitions.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ TestDefinitionsTool.java
- 이 파일이 씀 (12): service:/ Entity.java; service:jdbi3/ ListFilter.java, TestDefinitionRepository.java, EntityRepository.java; service:security/ Authorizer.java, ViewPermissionFilter.java; service:security/auth/ CatalogSecurityContext.java; service:security/listaccess/ CallerScope.java; service:util/ FilteredListScan.java, ListCursors.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ testDefinition.json; schema:type/ paging.json

## RootCauseAnalysisTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (25): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java, SearchMetadataTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, ResponseBudget.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityTimeSeriesRepository.java, TestCaseResultRepository.java; service:limits/ Limits.java; service:lineage/ LineagePermissionFilter.java; service:search/ EntityBuilderConstant.java, SearchListFilter.java, SearchUtils.java; service:search/lineage/ SearchLineagePermissionFilter.java; service:security/ AuthorizationException.java, Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (8): schema:api/lineage/ lineageDirection.json, searchLineageRequest.json, searchLineageResult.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ basic.json; schema:type/ entityLineage.json, entityReference.json, include.json

## SearchMetadataTool.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java, RootCauseAnalysisTool.java
- 이 파일이 씀 (22): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/ AiSkillResource.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java, PersonaSearchScope.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, PageCursor.java, ResponseBudget.java; service:/ Entity.java; service:jdbi3/ AISkillRepository.java; service:limits/ Limits.java; service:search/ EntityBuilderConstant.java, SearchAccessDecision.java, SearchClient.java; service:search/lineage/ SearchHitLineageFilter.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/mask/ TestCaseSearchMasker.java; service:security/policyevaluator/ SubjectContext.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json

## SemanticSearchTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (20): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java, McpTool.java, MetricRelationVisibility.java, PersonaSearchScope.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, RankedHits.java, ResponseBudget.java, VectorPagingContract.java; service:/ Entity.java; service:jdbi3/ MetricRepository.java, EntityRepository.java; service:limits/ Limits.java; service:search/vector/ VectorIndexService.java, VectorSearchParameters.java; service:search/vector/utils/ DTOs.java; service:security/ Authorizer.java, ViewPermissionFilter.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/data/ metric.json; schema:type/ entityReference.json, include.json

## ShaclValidateTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (9): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpEntityReference.java, McpToolParameters.java, RdfBody.java, RdfMcpTool.java; service:rdf/ RdfRepository.java, RdfValidationService.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/listaccess/ AccessScope.java

## SparqlQueryTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (17): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ AgentSparqlToolErrors.java, CommonUtils.java, McpToolParameters.java, RdfBody.java, RdfMcpTool.java; service:rdf/ RdfRepository.java, RdfSparqlService.java, SparqlQueryExecutionGuard.java; service:rdf/agent/ AgentSparqlAudit.java, AgentSparqlCaller.java, AgentSparqlException.java, AgentSparqlResult.java, AgentSparqlService.java; service:rdf/federation/ SparqlFederationGuard.java; service:security/ ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/listaccess/ AccessScope.java
- 쓰는 스키마 (3): schema:api/rdf/ agentSparqlError.json, agentSparqlResponse.json, rdfStatus.json

## SparqlResultSet.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ EntityNeighborhoodTool.java, FindByTagTool.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ SparqlTermFormatter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## TestDefinitionsTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (14): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java, ReadableTestDefinitions.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, PageCursor.java, ResponseBudget.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, TestDefinitionRepository.java; service:limits/ Limits.java; service:security/ Authorizer.java, EntityTypeAccess.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ testDefinition.json; schema:type/ include.json

## TypedMcpTool.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetConceptContextTool.java, RdfMcpTool.java
- 이 파일이 씀 (3): service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java

## UserContextSearch.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetUserContextTool.java
- 이 파일이 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetUserContextTool.java; service:/ Entity.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json
