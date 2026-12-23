# openmetadata-service/src/main/java/org/openmetadata/service/resources/ontology

온톨로지 REST API. 공리, 변경 세트, 편집 잠금, 일괄 작성, 영향 분석, 팩, 패턴, 구조 비교·병합, 부분집합, AI 제안, RelationshipTypeResource 를 노출한다.

## OntologyAiResource.java
- 이 파일이 씀 (25): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ ContextMemoryRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, OntologyChangeSetRepository.java, RelationshipTypeRepository.java, EntityRepository.java; service:jobs/ JobDAO.java; service:llm/ LLMClientHolder.java; service:ontology/ LlmOntologyAiCompletionGateway.java, OntologyAiAvailability.java, OntologyAiService.java, OntologyMemoryDerivationJobHandler.java, OntologyMemoryDerivationService.java, OpenMetadataOntologyAiCatalog.java; service:rdf/ OntologySparqlQueryValidator.java; service:rdf/federation/ SparqlFederationGuard.java; service:resources/ Collection.java; service:resources/context/ ContextMemoryVisibility.java; service:security/ Authorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (18): schema:api/data/ ontologyDomainDraftRequest.json, ontologyDomainDraftResult.json, ontologyMappingSuggestionList.json, ontologyMappingSuggestionRequest.json, ontologyMemoryDerivationRequest.json, ontologyMemoryProposalStatus.json, ontologyNaturalLanguageQueryRequest.json, ontologyNaturalLanguageQueryResult.json, ontologyRelationshipSuggestionList.json, ontologyRelationshipSuggestionRequest.json; schema:entity/context/ contextMemory.json; schema:entity/data/ glossary.json, ontologyChangeSet.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:jobs/ backgroundJob.json; schema:type/ entityReference.json, include.json, ontologyChangeOperation.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyAxiomMapper.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyAxiomResource.java
- 이 파일이 씀 (2): service:/ Entity.java; service:mapper/ EntityMapper.java
- 쓰는 스키마 (3): schema:api/data/ createOntologyAxiom.json; schema:entity/data/ ontologyAxiom.json; schema:type/ include.json

## OntologyAxiomResource.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyAxiomRepository.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ ListFilter.java, OntologyAxiomRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ontology/ OntologyAxiomMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (8): schema:api/data/ createOntologyAxiom.json, ontologyProfileReport.json, restoreEntity.json; schema:entity/data/ ontologyAxiom.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyBulkResource.java
- 이 파일이 씀 (13): service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, EntityRepository.java; service:ontology/ OntologyBulkExecutionService.java, OntologyBulkJobManager.java, OntologyBulkServiceFactory.java, OntologyBulkTemplateFactory.java; service:resources/ Collection.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java
- 쓰는 스키마 (8): schema:api/data/ ontologyBulkJob.json, ontologyBulkJobList.json, ontologyBulkRequest.json, ontologyBulkResultArtifact.json, ontologyBulkSubmission.json, ontologyBulkTemplate.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyChangeSetMapper.java
- 이 파일을 씀 (2): service:ontology/ OntologyMemoryDerivationService.java; service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:mapper/ EntityMapper.java
- 쓰는 스키마 (5): schema:api/data/ createOntologyChangeSet.json; schema:entity/data/ ontologyChangeSet.json; schema:type/ entityReference.json, include.json, ontologyChangeOperation.json

## OntologyChangeSetResource.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyChangeSetRepository.java
- 이 파일이 씀 (19): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ GlossaryTermRepository.java, ListFilter.java, OntologyAxiomRepository.java, OntologyChangeSetRepository.java; service:limits/ Limits.java; service:ontology/ OntologyChangeApplicationService.java, OntologyEditLeasePolicy.java, OntologyEditLockService.java; service:resources/ Collection.java, EntityResource.java; service:resources/ontology/ OntologyChangeSetMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (12): schema:api/data/ applyOntologyChangeSet.json, createOntologyChangeSet.json, ontologyChangeSetCommand.json, restoreEntity.json, updateOntologyChangeSet.json; schema:entity/data/ glossary.json, ontologyChangeSet.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, entityReference.json, include.json, ontologyEditLeaseToken.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyEditLockResource.java
- 이 파일이 씀 (8): service:/ Entity.java; service:limits/ Limits.java; service:ontology/ OntologyEditLeasePolicy.java, OntologyEditLockService.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (3): schema:api/data/ acquireOntologyEditLock.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ ontologyEditLock.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyImpactResource.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ GlossaryTermRepository.java, EntityRepository.java; service:ontology/ OntologyImpactService.java; service:resources/ Collection.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ BulkFieldHydrator.java, OperationContext.java, ResourceContext.java, SubjectContext.java
- 쓰는 스키마 (7): schema:api/data/ deleteOntologyResource.json, ontologyDeleteResult.json, ontologyImpactReport.json; schema:entity/data/ glossaryTerm.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, include.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyModelingResource.java
- 이 파일이 씀 (8): service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, EntityRepository.java; service:ontology/ OntologyIriMinter.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (4): schema:api/data/ ontologyIriPreview.json, ontologyIriPreviewRequest.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyPackResource.java
- 이 파일이 씀 (12): service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, EntityRepository.java; service:ontology/ OntologyPackInstaller.java, OntologyPackCatalog.java; service:resources/ Collection.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java, SubjectContext.java
- 쓰는 스키마 (7): schema:api/data/ installOntologyPack.json, ontologyPackInstallResult.json, ontologyPackList.json, ontologyPackManifest.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ include.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyPatternResource.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, OntologyChangeSetRepository.java, EntityRepository.java; service:ontology/ OntologyPatternCatalog.java, OntologyPatternInstantiationService.java, RelationshipTypeResolver.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (5): schema:api/data/ instantiateOntologyPattern.json, ontologyPatternInstantiationResult.json, ontologyPatternList.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyReasoningResource.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, EntityRepository.java; service:rdf/ RdfRepository.java; service:rdf/inference/ InferenceExplanationService.java, InferenceRuleRepository.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (4): schema:api/data/ ontologyInferenceExplanation.json, ontologyInferenceExplanationRequest.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyStructureResource.java
- 이 파일이 씀 (12): service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, OntologyChangeSetRepository.java, EntityRepository.java; service:ontology/ OntologyStructuralDiffService.java, OntologyStructuralMergeService.java, RelationshipTypeResolver.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (6): schema:api/data/ mergeOntologyStructure.json, ontologyStructuralDiff.json, ontologyStructuralDiffRequest.json, ontologyStructuralMergeResult.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologySubsetResource.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, OntologyChangeSetRepository.java, EntityRepository.java; service:ontology/ OntologySubsetService.java, RelationshipTypeResolver.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (4): schema:api/data/ buildOntologySubset.json, ontologySubsetResult.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json
- API (1): ui:rest/ ontologyAPI.ts

## RelationshipTypeMapper.java
- 이 파일을 씀 (1): service:resources/ontology/ RelationshipTypeResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (4): schema:api/data/ createRelationshipType.json; schema:entity/data/ relationshipType.json; schema:type/ entityReference.json, semanticReference.json

## RelationshipTypeResource.java
- 이 파일을 씀 (1): service:jdbi3/ RelationshipTypeRepository.java
- 이 파일이 씀 (11): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ ListFilter.java, RelationshipTypeRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ontology/ RelationshipTypeMapper.java, RelationshipTypeSeedLoader.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:api/data/ createRelationshipType.json, restoreEntity.json; schema:entity/data/ relationshipType.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ ontologyAPI.ts

## RelationshipTypeSeedLoader.java
- 이 파일을 씀 (1): service:resources/ontology/ RelationshipTypeResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ RelationshipTypeRepository.java, EntityRepository.java; service:ontology/ RelationshipTypeIds.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ relationshipType.json; schema:type/ include.json
