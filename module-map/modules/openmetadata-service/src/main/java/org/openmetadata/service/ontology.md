# openmetadata-service/src/main/java/org/openmetadata/service/ontology

온톨로지 편집과 AI 제안 서비스. OntologyChangeApplicationService 변경 적용, 대량 CSV 계획·작업(OntologyBulk*), 편집 락, AI 관계·매핑 제안, 팩과 패턴 설치, 관계 타입 검증을 맡는다.

## LegacyRelationshipTypeMapper.java
- 이 파일을 씀 (2): service:migration/utils/v210/ OntologyMigration.java; service:ontology/ LegacyRelationshipTypeSynchronizer.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:ontology/ RelationshipTypeIds.java
- 쓰는 스키마 (6): schema:configuration/ glossaryTermRelationSettings.json; schema:entity/data/ relationshipType.json; schema:type/ basic.json, entityReference.json, semanticReference.json, status.json

## LegacyRelationshipTypeSynchronizer.java
- 이 파일을 씀 (1): service:resources/system/ SystemResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ RelationshipTypeRepository.java, EntityRepository.java; service:ontology/ LegacyRelationshipTypeMapper.java
- 쓰는 스키마 (3): schema:configuration/ glossaryTermRelationSettings.json; schema:entity/data/ relationshipType.json; schema:type/ include.json

## LlmOntologyAiCompletionGateway.java
- 이 파일을 씀 (2): service:ontology/ OntologyMemoryDerivationJobHandler.java; service:resources/ontology/ OntologyAiResource.java
- 이 파일이 씀 (3): service:llm/ LLMCompletionClient.java; service:ontology/ OntologyAiCompletionGateway.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## OntologyAiAvailability.java
- 이 파일을 씀 (4): service:jdbi3/ ContextMemoryRepository.java; service:ontology/ OntologyMemoryDerivationJobHandler.java; service:resources/ontology/ OntologyAiResource.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (3): service:/ OpenMetadataApplicationConfigHolder.java; service:jobs/ JobDAO.java; service:llm/ LLMClientHolder.java
- 쓰는 스키마 (2): schema:api/configuration/ rdfConfiguration.json; schema:jobs/ backgroundJob.json

## OntologyAiCatalog.java
- 이 파일을 씀 (2): service:ontology/ OntologyAiService.java, OpenMetadataOntologyAiCatalog.java
- 쓰는 스키마 (3): schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json

## OntologyAiCompletionGateway.java
- 이 파일을 씀 (9): service:ontology/ LlmOntologyAiCompletionGateway.java, OntologyAiDomainDraftFactory.java, OntologyAiOutputValidator.java, OntologyAiProposalFactory.java, OntologyAiService.java, OntologyMemoryDerivationService.java, OntologyMemoryDraftFactory.java, OntologyMemoryExistingTermFinder.java, OntologyMemoryGlossarySelector.java

## OntologyAiDomainDraftFactory.java
- 이 파일을 씀 (1): service:ontology/ OntologyAiService.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyAiCompletionGateway.java, OntologyAiOutputValidator.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (9): schema:api/data/ createOntologyChangeSet.json, ontologyDomainDraftRequest.json; schema:entity/data/ glossary.json, glossaryTerm.json, ontologyChangeSet.json; schema:type/ basic.json, entityReference.json, ontologyChangeOperation.json, status.json

## OntologyAiOutputValidator.java
- 이 파일을 씀 (5): service:ontology/ OntologyAiDomainDraftFactory.java, OntologyAiProposalFactory.java, OntologyAiService.java, OntologyMemoryDraftFactory.java, OntologyMemoryGlossarySelector.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ OntologyAiProviderException.java; service:ontology/ OntologyAiCompletionGateway.java
- 쓰는 스키마 (1): schema:type/ conceptMapping.json

## OntologyAiProposalFactory.java
- 이 파일을 씀 (1): service:ontology/ OntologyAiService.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyAiCompletionGateway.java, OntologyAiOutputValidator.java
- 쓰는 스키마 (12): schema:api/data/ ontologyMappingSuggestion.json, ontologyMappingSuggestionRequest.json, ontologyRelationshipSuggestion.json, ontologyRelationshipSuggestionRequest.json; schema:entity/data/ glossaryTerm.json, relationshipType.json; schema:type/ conceptMapping.json, ontologyChangeOperation.json, ontologyRelationship.json, semanticReference.json, status.json, termRelation.json

## OntologyAiService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyAiResource.java
- 이 파일이 씀 (9): service:exception/ OntologyAiProviderException.java; service:monitoring/ OntologyMetrics.java; service:ontology/ OntologyAiCatalog.java, OntologyAiCompletionGateway.java, OntologyAiDomainDraftFactory.java, OntologyAiOutputValidator.java, OntologyAiProposalFactory.java; service:rdf/ OntologySparqlQueryValidator.java; service:rdf/federation/ SparqlFederationGuard.java
- 쓰는 스키마 (14): schema:api/data/ createOntologyChangeSet.json, ontologyDomainDraftRequest.json, ontologyDomainDraftResult.json, ontologyMappingSuggestion.json, ontologyMappingSuggestionList.json, ontologyMappingSuggestionRequest.json, ontologyNaturalLanguageQueryRequest.json, ontologyNaturalLanguageQueryResult.json, ontologyRelationshipSuggestion.json, ontologyRelationshipSuggestionList.json, ontologyRelationshipSuggestionRequest.json; schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json

## OntologyAnnexService.java
- 이 파일을 씀 (1): service:rdf/ GlossaryRdfImporter.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ CollectionDAO.java, RdfInfraDAOs.java; service:ontology/ RdfBlankNodeCanonicalizer.java
- 쓰는 스키마 (3): schema:type/ entityReference.json, include.json, ontologyAnnexRevision.json

## OntologyAttributeInheritance.java
- 이 파일을 씀 (1): service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, ontologyAttribute.json

## OntologyAttributeValidator.java
- 이 파일을 씀 (1): service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:type/ ontologyAttribute.json

## OntologyBulkArtifactFactory.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkExecutionService.java, OntologyBulkServiceFactory.java
- 이 파일이 씀 (1): service:ontology/ OntologyBulkPlan.java
- 쓰는 스키마 (4): schema:api/data/ ontologyBulkRequest.json, ontologyBulkResultArtifact.json; schema:entity/data/ glossary.json, ontologyChangeSet.json

## OntologyBulkCsvAccumulator.java
- 이 파일을 씀 (1): service:ontology/ OntologyBulkCsvPlanner.java
- 이 파일이 씀 (2): service:ontology/ OntologyBulkCsvAction.java, OntologyBulkPlanningErrors.java
- 쓰는 스키마 (2): schema:api/data/ ontologyBulkResultArtifact.json; schema:type/ ontologyChangeOperation.json

## OntologyBulkCsvAction.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkCsvAccumulator.java, OntologyBulkCsvPlanner.java

## OntologyBulkCsvContext.java
- 이 파일을 씀 (1): service:ontology/ OntologyBulkCsvPlanner.java
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, glossaryTerm.json

## OntologyBulkCsvParser.java
- 이 파일을 씀 (4): service:ontology/ OntologyBulkCsvPlanner.java, OntologyBulkCsvValueParser.java, OntologyBulkServiceFactory.java, OntologyBulkTemplateFactory.java
- 쓰는 스키마 (1): schema:api/data/ ontologyBulkResultArtifact.json

## OntologyBulkCsvPlanner.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkPlanner.java, OntologyBulkServiceFactory.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyBulkCsvAccumulator.java, OntologyBulkCsvAction.java, OntologyBulkCsvContext.java, OntologyBulkCsvParser.java, OntologyBulkCsvValueParser.java, OntologyBulkPlan.java, OntologyBulkPlanningErrors.java, OntologyIriMinter.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:api/data/ ontologyBulkRequest.json, ontologyBulkResultArtifact.json, ontologyIriPreviewRequest.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ basic.json, entityReference.json, ontologyChangeOperation.json, status.json

## OntologyBulkCsvValueParser.java
- 이 파일을 씀 (1): service:ontology/ OntologyBulkCsvPlanner.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyBulkCsvParser.java, OntologyBulkPlanningErrors.java
- 쓰는 스키마 (1): schema:api/data/ ontologyBulkResultArtifact.json

## OntologyBulkDraftFactory.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkExecutionService.java, OntologyBulkServiceFactory.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (5): schema:api/data/ ontologyBulkRequest.json; schema:entity/data/ glossary.json, ontologyChangeSet.json; schema:type/ basic.json, ontologyChangeOperation.json

## OntologyBulkExecutionService.java
- 이 파일을 씀 (5): service:ontology/ OntologyBulkJobHandler.java, OntologyBulkJobManager.java, OntologyBulkServiceFactory.java, OntologyBulkTemplateFactory.java; service:resources/ontology/ OntologyBulkResource.java
- 이 파일이 씀 (5): service:ontology/ OntologyBulkArtifactFactory.java, OntologyBulkDraftFactory.java, OntologyBulkPlan.java, OntologyBulkPlanner.java, OntologyBulkRequestValidator.java
- 쓰는 스키마 (6): schema:api/data/ ontologyBulkJob.json, ontologyBulkRequest.json, ontologyBulkResultArtifact.json, ontologyBulkSubmission.json; schema:entity/data/ glossary.json, ontologyChangeSet.json

## OntologyBulkJobCancelledException.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkJobHandler.java, OntologyBulkJobManager.java

## OntologyBulkJobHandler.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:ontology/ OntologyBulkJobManager.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, EntityRepository.java; service:jobs/ BackgroundJobException.java, JobHandler.java; service:ontology/ OntologyBulkExecutionService.java, OntologyBulkJobCancelledException.java, OntologyBulkJobManager.java, OntologyBulkServiceFactory.java
- 쓰는 스키마 (4): schema:api/data/ ontologyBulkJobArguments.json, ontologyBulkResultArtifact.json; schema:entity/data/ glossary.json; schema:jobs/ backgroundJob.json

## OntologyBulkJobManager.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java; service:ontology/ OntologyBulkJobHandler.java, OntologyBulkServiceFactory.java; service:resources/ontology/ OntologyBulkResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jobs/ JobDAO.java; service:ontology/ OntologyBulkExecutionService.java, OntologyBulkJobCancelledException.java, OntologyBulkJobHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:api/data/ ontologyBulkJob.json, ontologyBulkJobArguments.json, ontologyBulkJobList.json, ontologyBulkRequest.json, ontologyBulkResultArtifact.json; schema:entity/data/ glossary.json; schema:jobs/ backgroundJob.json

## OntologyBulkPlan.java
- 이 파일을 씀 (7): service:ontology/ OntologyBulkArtifactFactory.java, OntologyBulkCsvPlanner.java, OntologyBulkExecutionService.java, OntologyBulkPlanner.java, OntologyBulkPlanningErrors.java, OntologyFindReplacePlanner.java, OntologyRelationshipRetypePlanner.java
- 쓰는 스키마 (3): schema:api/data/ ontologyBulkRequest.json, ontologyBulkResultArtifact.json; schema:type/ ontologyChangeOperation.json

## OntologyBulkPlanner.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkExecutionService.java, OntologyBulkServiceFactory.java
- 이 파일이 씀 (5): service:ontology/ OntologyBulkCsvPlanner.java, OntologyBulkPlan.java, OntologyBulkTermCatalog.java, OntologyFindReplacePlanner.java, OntologyRelationshipRetypePlanner.java
- 쓰는 스키마 (3): schema:api/data/ ontologyBulkRequest.json; schema:entity/data/ glossary.json, glossaryTerm.json

## OntologyBulkPlanningErrors.java
- 이 파일을 씀 (5): service:ontology/ OntologyBulkCsvAccumulator.java, OntologyBulkCsvPlanner.java, OntologyBulkCsvValueParser.java, OntologyFindReplacePlanner.java, OntologyRelationshipRetypePlanner.java
- 이 파일이 씀 (1): service:ontology/ OntologyBulkPlan.java
- 쓰는 스키마 (1): schema:api/data/ ontologyBulkResultArtifact.json

## OntologyBulkRequestValidator.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkExecutionService.java, OntologyBulkServiceFactory.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (2): schema:api/data/ ontologyBulkRequest.json; schema:entity/data/ glossary.json

## OntologyBulkServiceFactory.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkJobHandler.java; service:resources/ontology/ OntologyBulkResource.java
- 이 파일이 씀 (16): service:/ Entity.java; service:jdbi3/ GlossaryTermRepository.java, OntologyChangeSetRepository.java; service:ontology/ OntologyBulkArtifactFactory.java, OntologyBulkCsvParser.java, OntologyBulkCsvPlanner.java, OntologyBulkDraftFactory.java, OntologyBulkExecutionService.java, OntologyBulkJobManager.java, OntologyBulkPlanner.java, OntologyBulkRequestValidator.java, OntologyFindReplacePlanner.java, OntologyIriMinter.java, OntologyRelationshipRetypePlanner.java, RelationshipTypeResolver.java, RepositoryOntologyBulkTermCatalog.java

## OntologyBulkTemplateFactory.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyBulkResource.java
- 이 파일이 씀 (2): service:ontology/ OntologyBulkCsvParser.java, OntologyBulkExecutionService.java
- 쓰는 스키마 (1): schema:api/data/ ontologyBulkTemplate.json

## OntologyBulkTermCatalog.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkPlanner.java, RepositoryOntologyBulkTermCatalog.java
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, glossaryTerm.json

## OntologyChangeApplicationService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, OntologyAxiomRepository.java, OntologyChangeSetRepository.java; service:ontology/ OntologyChangeEventPublisher.java, OntologyChangeOperationExecutor.java, OntologyChangePreflight.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (6): schema:entity/data/ ontologyChangeSet.json; schema:type/ changeEventType.json, entityReference.json, include.json, ontologyChangeApplicationResult.json, ontologyChangeOperation.json

## OntologyChangeEventPublisher.java
- 이 파일을 씀 (3): service:jdbi3/ RelationshipTypeRepository.java; service:ontology/ OntologyChangeApplicationService.java; service:rdf/ GlossaryRdfImporter.java
- 이 파일이 씀 (3): service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, changeEventType.json

## OntologyChangeOperationExecutor.java
- 이 파일을 씀 (1): service:ontology/ OntologyChangeApplicationService.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, OntologyAxiomRepository.java, EntityRepository.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (10): schema:entity/data/ glossary.json, glossaryTerm.json, ontologyAxiom.json; schema:type/ conceptMapping.json, entityReference.json, include.json, ontologyAttribute.json, ontologyChangeOperation.json, ontologyRelationship.json, termRelation.json

## OntologyChangePreflight.java
- 이 파일을 씀 (1): service:ontology/ OntologyChangeApplicationService.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (8): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/data/ glossaryTerm.json, ontologyAxiom.json, ontologyChangeSet.json; schema:type/ entityReference.json, ontologyChangeOperation.json, ontologyRelationship.json

## OntologyChangeSetValidator.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyChangeSetRepository.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyChangeSet.json; schema:type/ ontologyChangeOperation.json

## OntologyEditLeasePolicy.java
- 이 파일을 씀 (3): service:ontology/ OntologyEditLockService.java; service:resources/ontology/ OntologyChangeSetResource.java, OntologyEditLockResource.java
- 이 파일이 씀 (2): service:jdbi3/ RdfInfraDAOs.java; service:monitoring/ OntologyMetrics.java

## OntologyEditLockService.java
- 이 파일을 씀 (2): service:resources/ontology/ OntologyChangeSetResource.java, OntologyEditLockResource.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ DeadlockRetry.java, RdfInfraDAOs.java; service:ontology/ OntologyEditLeasePolicy.java
- 쓰는 스키마 (4): schema:api/data/ acquireOntologyEditLock.json; schema:type/ entityReference.json, include.json, ontologyEditLock.json

## OntologyFindReplacePlanner.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkPlanner.java, OntologyBulkServiceFactory.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyBulkPlan.java, OntologyBulkPlanningErrors.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/data/ ontologyBulkRequest.json, ontologyBulkResultArtifact.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ ontologyChangeOperation.json

## OntologyImpactService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyImpactResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ GlossaryTermRepository.java, EntityRepository.java; service:security/jwt/ InternalActionTokenSigner.java; service:util/ FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (11): schema:api/data/ deleteOntologyResource.json, ontologyDeleteResult.json, ontologyImpactReport.json; schema:api/tests/ moveGlossaryTermRequest.json; schema:entity/data/ glossaryTerm.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ conceptMapping.json, entityReference.json, entityRelationship.json, include.json, termRelation.json

## OntologyIriMinter.java
- 이 파일을 씀 (8): service:ontology/ OntologyBulkCsvPlanner.java, OntologyBulkServiceFactory.java, OntologyLayerValidator.java, OntologyPatternDraftFactory.java, OntologyPatternInstantiationService.java, OntologySubsetDraftFactory.java, OntologySubsetService.java; service:resources/ontology/ OntologyModelingResource.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (4): schema:api/data/ ontologyIriPreview.json, ontologyIriPreviewRequest.json; schema:entity/data/ glossary.json; schema:type/ ontologyConfiguration.json

## OntologyLayerValidator.java
- 이 파일을 씀 (1): service:jdbi3/ GlossaryRepository.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:ontology/ OntologyIriMinter.java
- 쓰는 스키마 (3): schema:entity/data/ glossary.json; schema:type/ entityReference.json, ontologyConfiguration.json

## OntologyMemoryDerivationJobHandler.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:ontology/ OntologyMemoryDerivationQueue.java; service:resources/ontology/ OntologyAiResource.java
- 이 파일이 씀 (14): service:/ Entity.java; service:jdbi3/ ContextMemoryRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, OntologyChangeSetRepository.java; service:jobs/ BackgroundJobException.java, JobDAO.java, JobHandler.java; service:llm/ LLMClientHolder.java; service:ontology/ LlmOntologyAiCompletionGateway.java, OntologyAiAvailability.java, OntologyMemoryDerivationService.java; service:util/ RequestEntityCache.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/data/ ontologyMemoryProposalStatus.json; schema:jobs/ backgroundJob.json

## OntologyMemoryDerivationQueue.java
- 이 파일을 씀 (1): service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (3): service:jobs/ JobDAO.java; service:ontology/ OntologyMemoryDerivationJobHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:type/ entityReference.json

## OntologyMemoryDerivationService.java
- 이 파일을 씀 (3): service:ontology/ OntologyMemoryDerivationJobHandler.java, OntologyMemoryDraftFactory.java; service:resources/ontology/ OntologyAiResource.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextMemoryRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, OntologyChangeSetRepository.java, EntityRepository.java; service:ontology/ OntologyAiCompletionGateway.java, OntologyMemoryDraftFactory.java, OntologyMemoryExistingTermFinder.java, OntologyMemoryGlossarySelector.java; service:resources/ontology/ OntologyChangeSetMapper.java
- 쓰는 스키마 (6): schema:api/data/ createOntologyChangeSet.json; schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/data/ glossary.json, ontologyChangeSet.json; schema:type/ include.json

## OntologyMemoryDraftFactory.java
- 이 파일을 씀 (1): service:ontology/ OntologyMemoryDerivationService.java
- 이 파일이 씀 (5): service:ontology/ OntologyAiCompletionGateway.java, OntologyAiOutputValidator.java, OntologyMemoryDerivationService.java, OntologyMemoryGlossarySelector.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (7): schema:api/data/ createOntologyChangeSet.json; schema:entity/data/ glossary.json, glossaryTerm.json, ontologyChangeSet.json; schema:type/ basic.json, ontologyChangeOperation.json, status.json

## OntologyMemoryExistingTermFinder.java
- 이 파일을 씀 (1): service:ontology/ OntologyMemoryDerivationService.java
- 이 파일이 씀 (5): service:exception/ OntologyAiProviderException.java; service:ontology/ OntologyAiCompletionGateway.java, OntologyMemoryGlossarySelector.java; service:search/ SearchRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json

## OntologyMemoryGlossarySelector.java
- 이 파일을 씀 (3): service:ontology/ OntologyMemoryDerivationService.java, OntologyMemoryDraftFactory.java, OntologyMemoryExistingTermFinder.java
- 이 파일이 씀 (9): service:exception/ EntityNotFoundException.java; service:jdbi3/ GlossaryRepository.java, ListFilter.java, EntityRepository.java; service:ontology/ OntologyAiCompletionGateway.java, OntologyAiOutputValidator.java; service:search/ SearchRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (4): schema:entity/data/ glossary.json; schema:search/ searchRequest.json; schema:type/ basic.json, include.json

## OntologyPackCatalog.java
- 이 파일을 씀 (2): service:ontology/ OntologyPackInstaller.java; service:resources/ontology/ OntologyPackResource.java
- 이 파일이 씀 (3): service:ontology/ OntologyPackContentLoader.java, OntologyPackVerifier.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/data/ ontologyPackManifest.json; schema:type/ ontologyPackModule.json

## OntologyPackContentLoader.java
- 이 파일을 씀 (3): service:ontology/ OntologyPackCatalog.java, OntologyPackInstaller.java, OntologyPackVerifier.java

## OntologyPackInstallationService.java
- 이 파일을 씀 (1): service:ontology/ OntologyPackInstaller.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ GlossaryRepository.java; service:ontology/ OntologyPackInstaller.java
- 쓰는 스키마 (7): schema:api/data/ ontologyPackManifest.json; schema:entity/data/ glossary.json; schema:type/ include.json, ontologyConfiguration.json, ontologyPackInstallation.json, ontologyPackModule.json, ontologyPackModuleInstallation.json

## OntologyPackInstaller.java
- 이 파일을 씀 (2): service:ontology/ OntologyPackInstallationService.java; service:resources/ontology/ OntologyPackResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:monitoring/ OntologyMetrics.java; service:ontology/ OntologyPackCatalog.java, OntologyPackContentLoader.java, OntologyPackInstallationService.java; service:rdf/ GlossaryRdfImporter.java
- 쓰는 스키마 (6): schema:api/data/ installOntologyPack.json, ontologyImportResult.json, ontologyPackInstallResult.json, ontologyPackManifest.json; schema:type/ ontologyPackInstallation.json, ontologyPackModule.json

## OntologyPackVerifier.java
- 이 파일을 씀 (1): service:ontology/ OntologyPackCatalog.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyPackContentLoader.java
- 쓰는 스키마 (2): schema:api/data/ ontologyPackManifest.json; schema:type/ ontologyPackModule.json

## OntologyPatternCatalog.java
- 이 파일을 씀 (4): service:ontology/ OntologyPatternDraftFactory.java, OntologyPatternInstantiationService.java, OntologyPatternRequestValidator.java; service:resources/ontology/ OntologyPatternResource.java
- 쓰는 스키마 (2): schema:api/data/ ontologyPatternList.json, ontologyPatternTemplate.json

## OntologyPatternDraftFactory.java
- 이 파일을 씀 (1): service:ontology/ OntologyPatternInstantiationService.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyIriMinter.java, OntologyPatternCatalog.java, OntologyPatternRequestValidator.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (11): schema:api/data/ instantiateOntologyPattern.json, ontologyIriPreviewRequest.json; schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json; schema:type/ basic.json, entityReference.json, ontologyChangeOperation.json, ontologyRelationship.json, status.json, termRelation.json

## OntologyPatternInstantiationService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyPatternResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ OntologyChangeSetRepository.java, EntityRepository.java; service:ontology/ OntologyIriMinter.java, OntologyPatternCatalog.java, OntologyPatternDraftFactory.java, OntologyPatternRequestValidator.java, RelationshipTypeResolver.java
- 쓰는 스키마 (5): schema:api/data/ instantiateOntologyPattern.json, ontologyPatternInstantiationResult.json; schema:entity/data/ glossary.json, ontologyChangeSet.json; schema:type/ basic.json

## OntologyPatternRequestValidator.java
- 이 파일을 씀 (2): service:ontology/ OntologyPatternDraftFactory.java, OntologyPatternInstantiationService.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyPatternCatalog.java
- 쓰는 스키마 (2): schema:api/data/ instantiateOntologyPattern.json, ontologyPatternTemplate.json

## OntologyRelationshipRetypePlanner.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkPlanner.java, OntologyBulkServiceFactory.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyBulkPlan.java, OntologyBulkPlanningErrors.java, RelationshipTypeResolver.java
- 쓰는 스키마 (7): schema:api/data/ ontologyBulkRequest.json, ontologyBulkResultArtifact.json; schema:entity/data/ glossaryTerm.json, relationshipType.json; schema:type/ ontologyChangeOperation.json, ontologyRelationship.json, termRelation.json

## OntologyStructuralDiffService.java
- 이 파일을 씀 (3): service:ontology/ OntologyStructuralMergeService.java, RepositoryOntologyStructuralTermReader.java; service:resources/ontology/ OntologyStructureResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ GlossaryTermRepository.java; service:ontology/ OntologyTermStructureMapper.java, RepositoryOntologyStructuralTermReader.java
- 쓰는 스키마 (5): schema:api/data/ ontologyStructuralDiff.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ ontologySourceProvenance.json, ontologyTermStructure.json

## OntologyStructuralMergeService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyStructureResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ GlossaryTermRepository.java, OntologyChangeSetRepository.java; service:ontology/ OntologyStructuralDiffService.java, OntologyStructuralRelationshipMerger.java, OntologyStructuralTermContext.java, RelationshipTypeResolver.java, RepositoryOntologyStructuralTermReader.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (12): schema:api/data/ mergeOntologyStructure.json, ontologyStructuralDiff.json, ontologyStructuralMergeResult.json; schema:entity/data/ glossary.json, glossaryTerm.json, ontologyChangeSet.json; schema:type/ basic.json, conceptMapping.json, entityReference.json, ontologyChangeOperation.json, ontologySourceProvenance.json, ontologyTermStructure.json

## OntologyStructuralRelationshipMerger.java
- 이 파일을 씀 (1): service:ontology/ OntologyStructuralMergeService.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyStructuralTermContext.java, OntologyTermStructureMapper.java, RelationshipTypeResolver.java
- 쓰는 스키마 (7): schema:entity/data/ glossaryTerm.json, relationshipType.json; schema:type/ ontologyChangeOperation.json, ontologyRelationship.json, ontologyTermStructure.json, status.json, termRelation.json

## OntologyStructuralTermContext.java
- 이 파일을 씀 (2): service:ontology/ OntologyStructuralMergeService.java, OntologyStructuralRelationshipMerger.java
- 쓰는 스키마 (3): schema:entity/data/ glossaryTerm.json; schema:type/ entityReference.json, ontologySourceProvenance.json

## OntologySubsetDraftFactory.java
- 이 파일을 씀 (1): service:ontology/ OntologySubsetService.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyIriMinter.java, OntologySubsetTermSelector.java, OntologyTermStructureMapper.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (12): schema:api/data/ ontologyIriPreviewRequest.json; schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json; schema:type/ basic.json, conceptMapping.json, entityReference.json, ontologyChangeOperation.json, ontologyRelationship.json, ontologySourceProvenance.json, status.json, termRelation.json

## OntologySubsetService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologySubsetResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ GlossaryTermRepository.java, OntologyChangeSetRepository.java; service:ontology/ OntologyIriMinter.java, OntologySubsetDraftFactory.java, OntologySubsetTermSelector.java, OntologySubsetValidator.java, RelationshipTypeResolver.java, RepositoryOntologySubsetTermLookup.java
- 쓰는 스키마 (5): schema:api/data/ buildOntologySubset.json, ontologySubsetResult.json; schema:entity/data/ glossary.json, ontologyChangeSet.json; schema:type/ basic.json

## OntologySubsetTermSelector.java
- 이 파일을 씀 (3): service:ontology/ OntologySubsetDraftFactory.java, OntologySubsetService.java, RepositoryOntologySubsetTermLookup.java
- 쓰는 스키마 (3): schema:api/data/ buildOntologySubset.json; schema:entity/data/ glossary.json, glossaryTerm.json

## OntologySubsetValidator.java
- 이 파일을 씀 (1): service:ontology/ OntologySubsetService.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (3): schema:api/data/ buildOntologySubset.json; schema:entity/data/ glossary.json; schema:type/ ontologyConfiguration.json

## OntologyTermStructureMapper.java
- 이 파일을 씀 (3): service:ontology/ OntologyStructuralDiffService.java, OntologyStructuralRelationshipMerger.java, OntologySubsetDraftFactory.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (7): schema:entity/data/ glossaryTerm.json; schema:type/ conceptMapping.json, entityReference.json, ontologyAttribute.json, ontologySourceProvenance.json, ontologyTermStructure.json, termRelation.json

## OpenMetadataOntologyAiCatalog.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyAiResource.java
- 이 파일이 씀 (5): service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, RelationshipTypeRepository.java, EntityRepository.java; service:ontology/ OntologyAiCatalog.java
- 쓰는 스키마 (4): schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json; schema:type/ include.json

## OwlProfileGuard.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyAxiomRepository.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (4): schema:api/data/ ontologyProfileReport.json; schema:entity/data/ ontologyAxiom.json; schema:type/ ontologyExpression.json, ontologyProfileViolation.json

## RdfBlankNodeCanonicalizer.java
- 이 파일을 씀 (3): service:ontology/ OntologyAnnexService.java; service:rdf/ GlossaryRdfImporter.java, RdfEntityDiffService.java

## RelationshipTypeGraphValidator.java
- 이 파일을 씀 (1): service:jdbi3/ RelationshipTypeRepository.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (2): schema:entity/data/ relationshipType.json; schema:type/ entityReference.json

## RelationshipTypeIds.java
- 이 파일을 씀 (4): service:jdbi3/ CoreRelationshipDAOs.java; service:ontology/ LegacyRelationshipTypeMapper.java; service:rdf/ GlossaryRdfImporter.java; service:resources/ontology/ RelationshipTypeSeedLoader.java
- 이 파일이 씀 (1): service:/ Entity.java

## RelationshipTypeResolver.java
- 이 파일을 씀 (16): service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, OntologyAxiomRepository.java, RelationshipTypeRepository.java; service:ontology/ OntologyBulkServiceFactory.java, OntologyPatternInstantiationService.java, OntologyRelationshipRetypePlanner.java, OntologyStructuralMergeService.java, OntologyStructuralRelationshipMerger.java, OntologySubsetService.java; service:rdf/ GlossaryOntologyExporter.java, GlossaryRdfImporter.java, RdfRepository.java; service:resources/ontology/ OntologyPatternResource.java, OntologyStructureResource.java, OntologySubsetResource.java
- 이 파일이 씀 (6): service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, EntityDAO.java, RdfInfraDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ relationshipType.json; schema:type/ include.json

## RelationshipTypeValidator.java
- 이 파일을 씀 (1): service:jdbi3/ RelationshipTypeRepository.java
- 쓰는 스키마 (2): schema:entity/data/ relationshipType.json; schema:type/ entityReference.json

## RepositoryOntologyBulkTermCatalog.java
- 이 파일을 씀 (1): service:ontology/ OntologyBulkServiceFactory.java
- 이 파일이 씀 (5): service:jdbi3/ GlossaryTermRepository.java, ListFilter.java, EntityRepository.java; service:ontology/ OntologyBulkTermCatalog.java; service:util/ EntityUtil.java
- 쓰는 스키마 (3): schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ include.json

## RepositoryOntologyStructuralTermReader.java
- 이 파일을 씀 (2): service:ontology/ OntologyStructuralDiffService.java, OntologyStructuralMergeService.java
- 이 파일이 씀 (4): service:jdbi3/ GlossaryTermRepository.java, EntityRepository.java; service:ontology/ OntologyStructuralDiffService.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:type/ include.json

## RepositoryOntologySubsetTermLookup.java
- 이 파일을 씀 (1): service:ontology/ OntologySubsetService.java
- 이 파일이 씀 (6): service:jdbi3/ GlossaryTermRepository.java, ListFilter.java, EntityRepository.java; service:ontology/ OntologySubsetTermSelector.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:type/ include.json

## TermRelationMutator.java
- 이 파일을 씀 (1): service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java, EntityNotFoundException.java
- 쓰는 스키마 (3): schema:api/data/ updateTermRelation.json; schema:entity/data/ glossaryTerm.json; schema:type/ termRelation.json
