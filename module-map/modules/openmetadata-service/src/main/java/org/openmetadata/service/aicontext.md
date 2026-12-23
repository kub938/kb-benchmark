# openmetadata-service/src/main/java/org/openmetadata/service/aicontext

AI 컨텍스트 생성. AIContextBuilder 가 자산의 용어집·문서 지식을 모으고, AIContextMarkdown 이 마크다운으로, PersonaContextBuilder, PersonaContextCache 가 페르소나 컨텍스트를 만든다.

## AIContextBuilder.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetConceptContextTool.java, GetEntityTool.java; service:aicontext/ AIContextFinderAccess.java, AIContextMarkdown.java, AttachedKnowledgeBatch.java, ConceptContextBuilder.java, ConceptContextCatalog.java, PersonaContextBuilder.java; service:resources/ EntityResource.java; service:search/indexes/ AIContextIndex.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextMarkdown.java, ConceptContextBuilder.java, ConceptContextCatalog.java; service:jdbi3/ TableRepository.java, EntityRepository.java; service:resources/context/ ContextMemoryVisibility.java; service:search/vector/ OpenSearchVectorService.java; service:security/ AuthorizationException.java, Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (17): schema:api/data/ createMetric.json; schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/data/ glossaryTerm.json, metric.json, page.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ basic.json, testSuite.json; schema:type/ aiContext.json, entityLineage.json, entityReference.json, entityRelationship.json, include.json, status.json, tagLabel.json

## AIContextFinder.java
- 이 파일을 씀 (5): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ FindContextTool.java; service:aicontext/ AIContextFinderAccess.java, AIContextMarkdown.java, ConceptContextCatalog.java; service:resources/ai/ AIContextResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:search/ SearchClient.java, SearchConstants.java; service:search/vector/ OpenSearchVectorService.java; service:search/vector/utils/ DTOs.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:search/ searchRequest.json; schema:type/ aiContext.json, entityReference.json, entityRelationship.json, status.json

## AIContextFinderAccess.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ FindContextTool.java; service:resources/ai/ AIContextResource.java; service:resources/context/ ContextMemoryEvidenceAccess.java; service:resources/tags/ TagResource.java
- 이 파일이 씀 (6): service:/ Entity.java; service:aicontext/ AIContextBuilder.java, AIContextFinder.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ aiContext.json

## AIContextMarkdown.java
- 이 파일을 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ FindContextTool.java, GetConceptContextTool.java, GetEntityTool.java; service:aicontext/ AIContextBuilder.java, ConceptContextMarkdown.java, PersonaContextMarkdown.java; service:resources/ EntityResource.java; service:resources/teams/ PersonaResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextBuilder.java, AIContextFinder.java, ConceptContextMarkdown.java, PromptText.java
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

## PersonaContextAccess.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetPersonaContextTool.java, PersonaSearchScope.java; service:resources/teams/ PersonaResource.java
- 이 파일이 씀 (6): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ UserRepository.java; service:security/ AuthorizationException.java, DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (3): schema:entity/teams/ persona.json; schema:type/ entityReference.json, include.json

## PersonaContextBuilder.java
- 이 파일을 씀 (7): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetPersonaContextTool.java, PersonaSearchScope.java; service:aicontext/ AttachedKnowledgeBatch.java, PersonaContextCache.java, PersonaContextMarkdown.java; service:jdbi3/ PersonaRepository.java; service:resources/teams/ PersonaResource.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextBuilder.java, PersonaContextMarkdown.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, DataProductRepository.java, MetricRepository.java, CoreRelationshipDAOs.java, TimeSeriesDAOs.java; service:search/ SearchRepository.java, SearchResultListMapper.java, SearchSortFilter.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (13): schema:api/data/ metricObservability.json; schema:entity/data/ glossaryTerm.json, metric.json, page.json, table.json; schema:entity/teams/ persona.json; schema:type/ aiContext.json, entityReference.json, entityRelationship.json, include.json, personaContext.json, personaContextDefinition.json, status.json

## PersonaContextCache.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetPersonaContextTool.java; service:jdbi3/ PersonaRepository.java; service:resources/teams/ PersonaResource.java
- 이 파일이 씀 (10): service:/ Entity.java; service:aicontext/ PersonaContextBuilder.java, PersonaContextHash.java; service:cache/ CacheBundle.java, CacheConfig.java, CacheInvalidationPubSub.java, CacheKeys.java, CacheProvider.java, Invalidatable.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/teams/ persona.json; schema:type/ personaContext.json, personaContextDefinition.json

## PersonaContextHash.java
- 이 파일을 씀 (2): service:aicontext/ PersonaContextCache.java, PersonaContextMarkdown.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ personaContextDefinition.json

## PersonaContextMarkdown.java
- 이 파일을 씀 (1): service:aicontext/ PersonaContextBuilder.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:aicontext/ AIContextMarkdown.java, BudgetTracker.java, PersonaContextBuilder.java, PersonaContextHash.java, PromptText.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (10): schema:entity/data/ glossaryTerm.json, metric.json, page.json; schema:entity/teams/ persona.json; schema:type/ aiContext.json, entityReference.json, personaContext.json, personaContextDefinition.json, tagLabel.json, termRelation.json

## PromptText.java
- 이 파일을 씀 (3): service:aicontext/ AIContextMarkdown.java, ConceptContextMarkdown.java, PersonaContextMarkdown.java
- 이 파일이 씀 (1): service:util/ DescriptionSanitizer.java
