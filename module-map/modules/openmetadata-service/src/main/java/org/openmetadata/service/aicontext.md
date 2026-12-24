# openmetadata-service/src/main/java/org/openmetadata/service/aicontext

데이터 자산과 Persona 의 AI Context 를 조립해 마크다운으로 렌더링한다. AIContextBuilder, AIContextFinder, PersonaContextBuilder, PersonaContextCache 가 용어집·아티클·지표 지식과 권한 필터를 다룬다.

## AIContextBuilder.java
- 이 파일을 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetConceptContextTool.java, GetEntityTool.java; service:aicontext/ AIContextFinder.java, AIContextFinderAccess.java, AIContextMarkdown.java, AttachedKnowledgeBatch.java, ConceptContextBuilder.java, ConceptContextCatalog.java, PersonaContextBuilder.java, PersonaContextVisibility.java; service:resources/ EntityResource.java; service:search/indexes/ AIContextIndex.java
- 이 파일이 씀 (27): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextMarkdown.java, ConceptContextBuilder.java, ConceptContextCatalog.java, MetricContextBudget.java, PromptText.java; service:jdbi3/ ContextFileRepository.java, CoreRelationshipDAOs.java, MetricRepository.java, TableRepository.java, EntityRepository.java; service:lineage/ LineagePermissionFilter.java; service:resources/context/ ContextMemoryVisibility.java; service:resources/drive/ ContextFileVisibility.java; service:search/ SearchRepository.java; service:search/vector/ PageBodyTextContributor.java, VectorIndexService.java; service:security/ AuthorizationException.java, Authorizer.java, DefaultAuthorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (18): schema:api/data/ createMetric.json; schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/data/ contextFile.json, glossaryTerm.json, metric.json, page.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ basic.json, testSuite.json; schema:type/ aiContext.json, entityLineage.json, entityReference.json, entityRelationship.json, include.json, status.json, tagLabel.json

## AIContextFinder.java
- 이 파일을 씀 (5): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ FindContextTool.java; service:aicontext/ AIContextFinderAccess.java, AIContextMarkdown.java, ConceptContextCatalog.java; service:resources/ai/ AIContextResource.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextBuilder.java; service:jdbi3/ MetricRepository.java, EntityRepository.java; service:search/ SearchClient.java, SearchConstants.java; service:search/vector/ VectorIndexService.java; service:search/vector/utils/ DTOs.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/data/ metric.json; schema:search/ searchRequest.json; schema:type/ aiContext.json, entityReference.json, entityRelationship.json, include.json, status.json

## AIContextFinderAccess.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ FindContextTool.java; service:resources/ai/ AIContextResource.java; service:resources/context/ ContextMemoryEvidenceAccess.java; service:resources/tags/ TagResource.java
- 이 파일이 씀 (7): service:/ Entity.java; service:aicontext/ AIContextBuilder.java, AIContextFinder.java; service:security/ Authorizer.java, EntityTypeAccess.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ aiContext.json

## AIContextMarkdown.java
- 이 파일을 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ FindContextTool.java, GetConceptContextTool.java, GetEntityTool.java; service:aicontext/ AIContextBuilder.java, ConceptContextMarkdown.java, PersonaContextMarkdown.java; service:resources/ EntityResource.java; service:resources/teams/ PersonaResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextBuilder.java, AIContextFinder.java, ConceptContextMarkdown.java, PromptText.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:type/ aiContext.json, entityLineage.json, personaContextDefinition.json

## AttachedKnowledgeBatch.java
- 이 파일을 씀 (1): service:resources/ai/ AIContextResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextBuilder.java, PersonaContextBuilder.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, CoreRelationshipDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (5): schema:entity/data/ metric.json, page.json; schema:type/ aiContext.json, entityRelationship.json, include.json

## BudgetTracker.java
- 이 파일을 씀 (1): service:aicontext/ PersonaContextMarkdown.java

## ConceptContextBuilder.java
- 이 파일을 씀 (3): service:aicontext/ AIContextBuilder.java, ConceptContextCatalog.java, MetricColumnResolver.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextBuilder.java, MetricColumnResolver.java; service:util/ ChildFieldResolver.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, FieldInterface.java
- 쓰는 스키마 (12): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/data/ glossaryTerm.json, metric.json, query.json, searchIndex.json, table.json; schema:type/ aiContext.json, entityReference.json, schema.json, tagLabel.json, termRelation.json

## ConceptContextCatalog.java
- 이 파일을 씀 (1): service:aicontext/ AIContextBuilder.java
- 이 파일이 씀 (15): service:/ Entity.java; service:aicontext/ AIContextBuilder.java, AIContextFinder.java, ConceptContextBuilder.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CoreRelationshipDAOs.java; service:resources/context/ ContextMemoryVisibility.java; service:search/ SearchClient.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ SubjectContext.java; service:util/ ChildFieldResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (10): schema:entity/context/ contextMemory.json; schema:entity/data/ glossaryTerm.json, query.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:search/ searchRequest.json; schema:type/ aiContext.json, entityReference.json, entityRelationship.json, include.json

## ConceptContextMarkdown.java
- 이 파일을 씀 (1): service:aicontext/ AIContextMarkdown.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:aicontext/ AIContextMarkdown.java, PromptText.java
- 쓰는 스키마 (3): schema:type/ aiContext.json, personaContextDefinition.json, termRelation.json

## MetricColumnResolver.java
- 이 파일을 씀 (1): service:aicontext/ ConceptContextBuilder.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:aicontext/ ConceptContextBuilder.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## MetricContextBudget.java
- 이 파일을 씀 (1): service:aicontext/ AIContextBuilder.java

## PersonaContextAccess.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetPersonaContextTool.java, PersonaSearchScope.java; service:resources/teams/ PersonaResource.java
- 이 파일이 씀 (8): service:/ Entity.java; service:aicontext/ PersonaContextCache.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ UserRepository.java; service:security/ AuthorizationException.java, Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (3): schema:entity/teams/ persona.json; schema:type/ entityReference.json, include.json

## PersonaContextBuilder.java
- 이 파일을 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetPersonaContextTool.java; service:aicontext/ AttachedKnowledgeBatch.java, PersonaContextCache.java, PersonaContextMarkdown.java, PersonaContextSourceCache.java, PersonaContextVisibility.java; service:jdbi3/ PersonaRepository.java; service:resources/teams/ PersonaResource.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextBuilder.java, PersonaContextMarkdown.java, PersonaContextRuleValidation.java, PersonaContextSourceCache.java, PersonaContextVisibility.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, DataProductRepository.java, MetricRepository.java, CoreRelationshipDAOs.java, TimeSeriesDAOs.java; service:search/ SearchRepository.java, SearchResultListMapper.java, SearchSortFilter.java; service:security/ Authorizer.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (12): schema:api/data/ metricObservability.json; schema:entity/data/ glossaryTerm.json, metric.json, page.json, table.json; schema:entity/teams/ persona.json; schema:type/ aiContext.json, entityReference.json, entityRelationship.json, include.json, personaContext.json, personaContextDefinition.json

## PersonaContextCache.java
- 이 파일을 씀 (5): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ PersonaSearchScope.java, GetPersonaContextTool.java; service:aicontext/ PersonaContextAccess.java; service:jdbi3/ PersonaRepository.java; service:resources/teams/ PersonaResource.java
- 이 파일이 씀 (13): service:/ Entity.java; service:aicontext/ PersonaContextBuilder.java, PersonaContextHash.java, PersonaContextSourceCache.java; service:cache/ CacheBundle.java, CacheConfig.java, CacheInvalidationPubSub.java, CacheKeys.java, CacheProvider.java, Invalidatable.java; service:security/ Authorizer.java; service:util/ PerRequestContextCleaner.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/teams/ persona.json; schema:type/ personaContext.json, personaContextDefinition.json

## PersonaContextHash.java
- 이 파일을 씀 (3): service:aicontext/ PersonaContextCache.java, PersonaContextMarkdown.java, PersonaContextSourceCache.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ personaContextDefinition.json

## PersonaContextMarkdown.java
- 이 파일을 씀 (1): service:aicontext/ PersonaContextBuilder.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:aicontext/ AIContextMarkdown.java, BudgetTracker.java, PersonaContextBuilder.java, PersonaContextHash.java, PromptText.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (10): schema:entity/data/ glossaryTerm.json, metric.json, page.json; schema:entity/teams/ persona.json; schema:type/ aiContext.json, entityReference.json, personaContext.json, personaContextDefinition.json, tagLabel.json, termRelation.json

## PersonaContextRuleValidation.java
- 이 파일을 씀 (2): service:aicontext/ PersonaContextBuilder.java; service:jdbi3/ PersonaRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/ SearchClient.java, SearchRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ personaContextDefinition.json

## PersonaContextSourceCache.java
- 이 파일을 씀 (2): service:aicontext/ PersonaContextBuilder.java, PersonaContextCache.java
- 이 파일이 씀 (4): service:aicontext/ PersonaContextBuilder.java, PersonaContextHash.java; service:search/ SearchResultListMapper.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/teams/ persona.json; schema:type/ personaContextDefinition.json

## PersonaContextVisibility.java
- 이 파일을 씀 (1): service:aicontext/ PersonaContextBuilder.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextBuilder.java, PersonaContextBuilder.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/data/ glossaryTerm.json, metric.json, page.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ aiContext.json, entityReference.json, personaContext.json

## PromptText.java
- 이 파일을 씀 (6): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetEntityTool.java; service:aicontext/ AIContextBuilder.java, AIContextMarkdown.java, ConceptContextMarkdown.java, PersonaContextMarkdown.java; service:search/vector/ PageBodyTextContributor.java
- 이 파일이 씀 (1): service:util/ DescriptionSanitizer.java
