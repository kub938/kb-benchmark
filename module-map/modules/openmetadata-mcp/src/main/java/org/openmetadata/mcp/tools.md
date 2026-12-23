# openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools

MCP 도구 구현. SearchMetadataTool, GetEntityTool, GetLineageTool, PatchEntityTool, RootCauseAnalysisTool, Create*Tool, 컨텍스트 조회 도구와 호출을 나누는 DefaultToolContext 를 둔다.

## CommonUtils.java
- 이 파일을 씀 (9): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateClassificationTool.java, CreateContextMemoryTool.java, CreateDataProductTool.java, CreateDomainTool.java, CreateMetricTool.java, CreateTagTool.java, CreateTestCaseTool.java, GlossaryTermTool.java, GlossaryTool.java
- 이 파일이 씀 (12): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ TeamRepository.java, UserRepository.java, EntityRepository.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ CreateEntity.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ team.json, user.json; schema:type/ entityReference.json, include.json, tagLabel.json

## CreateClassificationTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (16): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ ClassificationRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/tags/ ClassificationMapper.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/classification/ createClassification.json; schema:entity/classification/ classification.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEventType.json, entityReference.json

## CreateContextMemoryTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (16): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/context/ ContextMemoryMapper.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:api/context/ createContextMemory.json; schema:entity/context/ contextMemory.json; schema:entity/policies/accessControl/ resourceDescriptor.json

## CreateDataProductTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (16): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ DataProductRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/domains/ DataProductMapper.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:api/domains/ createDataProduct.json; schema:entity/domains/ dataProduct.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json

## CreateDomainTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (16): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ DomainRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/domains/ DomainMapper.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:api/domains/ createDomain.json; schema:entity/domains/ domain.json; schema:entity/policies/accessControl/ resourceDescriptor.json

## CreateMetricTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (16): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ MetricRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/metrics/ MetricMapper.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:api/data/ createMetric.json; schema:entity/data/ metric.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ tagLabel.json

## CreateTagTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (17): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ TagRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/tags/ TagMapper.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:api/classification/ createTag.json; schema:entity/classification/ tag.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json

## CreateTestCaseTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (17): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ TestCaseRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/dqtests/ TestCaseMapper.java; service:resources/feeds/ MessageParser.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:api/tests/ createTestCase.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ testCase.json

## DefaultToolContext.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java
- 이 파일이 씀 (32): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpUtils.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateClassificationTool.java, CreateContextMemoryTool.java, CreateDataProductTool.java, CreateDomainTool.java, CreateMetricTool.java, CreateTagTool.java, CreateTestCaseTool.java, FindContextTool.java, GetAssetContextTool.java, GetCompanyContextTool.java, GetEntityTool.java, GetKnowledgeContentTool.java, GetLineageTool.java, GetPersonaContextTool.java, GetUserContextTool.java, GlossaryTermTool.java, GlossaryTool.java, LineageTool.java, McpTool.java, PatchEntityTool.java, RootCauseAnalysisTool.java, SearchCompanyContextTool.java, SearchMetadataTool.java, SemanticSearchTool.java, TestDefinitionsTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java; service:limits/ Limits.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/applications/mcp/ mcpToolCallUsage.json

## FindContextTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java; service:/ Entity.java; service:aicontext/ AIContextFinder.java, AIContextFinderAccess.java, AIContextMarkdown.java; service:limits/ Limits.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## GetAssetContextTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (9): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; service:aicontext/ AIContextBuilder.java, AIContextMarkdown.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ aiContext.json

## GetCompanyContextTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (9): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:entity/policies/accessControl/ resourceDescriptor.json

## GetEntityTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java; service:/ Entity.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourceDescriptor.json

## GetKnowledgeContentTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (11): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java; service:/ Entity.java; service:aicontext/ AIContextBuilder.java; service:limits/ Limits.java; service:search/vector/ OpenSearchVectorService.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ include.json

## GetLineageTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, ResponseBudget.java; service:/ Entity.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityLineage.json, entityReference.json

## GetPersonaContextTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java; service:/ Entity.java; service:aicontext/ PersonaContextAccess.java, PersonaContextBuilder.java, PersonaContextCache.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/teams/ persona.json; schema:type/ include.json

## GetUserContextTool.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java, UserContextSearch.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java, UserContextSearch.java; service:limits/ Limits.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (2): schema:entity/teams/ user.json; schema:type/ entityReference.json

## GlossaryTermTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (15): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ GlossaryTermRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/glossary/ GlossaryTermMapper.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ RestUtil.java
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:entity/policies/accessControl/ resourceDescriptor.json

## GlossaryTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (15): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, McpChangeEventUtil.java, McpResponseUtils.java, McpTool.java; service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/glossary/ GlossaryMapper.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java; service:util/ RestUtil.java
- 쓰는 스키마 (4): schema:api/data/ createGlossary.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json

## LineageTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; service:/ Entity.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:api/lineage/ addLineage.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityLineage.json, entityReference.json

## McpChangeEventUtil.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateClassificationTool.java, CreateContextMemoryTool.java, CreateDataProductTool.java, CreateDomainTool.java, CreateMetricTool.java, CreateTagTool.java, CreateTestCaseTool.java, GlossaryTermTool.java, GlossaryTool.java, PatchEntityTool.java
- 이 파일이 씀 (4): service:/ Entity.java; service:formatter/util/ FormatterUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, changeEventType.json

## McpResponseUtils.java
- 이 파일을 씀 (9): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateClassificationTool.java, CreateContextMemoryTool.java, CreateDataProductTool.java, CreateDomainTool.java, CreateMetricTool.java, CreateTagTool.java, CreateTestCaseTool.java, GlossaryTermTool.java, GlossaryTool.java
- 이 파일이 씀 (2): openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ changeEventType.json

## McpTool.java
- 이 파일을 씀 (25): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateClassificationTool.java, CreateContextMemoryTool.java, CreateDataProductTool.java, CreateDomainTool.java, CreateMetricTool.java, CreateTagTool.java, CreateTestCaseTool.java, DefaultToolContext.java, FindContextTool.java, GetAssetContextTool.java, GetCompanyContextTool.java, GetEntityTool.java, GetKnowledgeContentTool.java, GetLineageTool.java, GetPersonaContextTool.java, GetUserContextTool.java, GlossaryTermTool.java, GlossaryTool.java, LineageTool.java, PatchEntityTool.java, RootCauseAnalysisTool.java, SearchCompanyContextTool.java, SearchMetadataTool.java, SemanticSearchTool.java, TestDefinitionsTool.java
- 이 파일이 씀 (3): service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java

## PatchEntityTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpChangeEventUtil.java, McpTool.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:limits/ Limits.java; service:security/ Authorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ changeSummaryMap.json

## RootCauseAnalysisTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (17): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java, SearchMetadataTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, ResponseBudget.java; service:/ Entity.java; service:jdbi3/ TestCaseResultRepository.java, EntityTimeSeriesRepository.java; service:limits/ Limits.java; service:search/ SearchListFilter.java, SearchUtils.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (5): schema:api/lineage/ lineageDirection.json, searchLineageRequest.json, searchLineageResult.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ basic.json

## SearchCompanyContextTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (14): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, ResponseBudget.java, VectorPagingContract.java; service:/ Entity.java; service:limits/ Limits.java; service:search/vector/ OpenSearchVectorService.java; service:search/vector/utils/ DTOs.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:entity/policies/accessControl/ resourceDescriptor.json

## SearchMetadataTool.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java, RootCauseAnalysisTool.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java, PageCursor.java, ResponseBudget.java; service:/ Entity.java; service:limits/ Limits.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json

## SemanticSearchTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, ResponseBudget.java, VectorPagingContract.java; service:/ Entity.java; service:limits/ Limits.java; service:search/vector/ VectorIndexService.java; service:search/vector/utils/ DTOs.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## TestDefinitionsTool.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java
- 이 파일이 씀 (15): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpTool.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpParams.java, McpResponseTrim.java, PageCursor.java, ResponseBudget.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, TestDefinitionRepository.java, EntityRepository.java; service:limits/ Limits.java; service:security/ Authorizer.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ testDefinition.json; schema:type/ include.json

## UserContextSearch.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetUserContextTool.java
- 이 파일이 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetUserContextTool.java; service:/ Entity.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json
