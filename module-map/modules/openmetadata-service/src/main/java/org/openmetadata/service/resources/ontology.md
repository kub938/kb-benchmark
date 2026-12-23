# openmetadata-service/src/main/java/org/openmetadata/service/resources/ontology

온톨로지 REST 리소스. OntologyResource, OntologyConceptResource, OntologyPropertyResource, OntologyAxiomResource, OntologyChangeSetResource, OntologyReleaseResource 와 Mapper 가 API 를 제공한다.

## OntologyAiResource.java
- 이 파일이 씀 (17): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, RelationshipTypeRepository.java, EntityRepository.java; service:llm/ LLMClientHolder.java; service:ontology/ LlmOntologyAiCompletionGateway.java, OntologyAiAvailability.java, OntologyAiService.java, OpenMetadataOntologyAiCatalog.java; service:rdf/ OntologySparqlQueryValidator.java; service:rdf/federation/ SparqlFederationGuard.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (10): schema:api/data/ ontologyDomainDraftRequest.json, ontologyDomainDraftResult.json, ontologyMappingSuggestionList.json, ontologyMappingSuggestionRequest.json, ontologyNaturalLanguageQueryRequest.json, ontologyNaturalLanguageQueryResult.json, ontologyRelationshipSuggestionList.json, ontologyRelationshipSuggestionRequest.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyAxiomMapper.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyAxiomResource.java
- 이 파일이 씀 (2): service:/ Entity.java; service:mapper/ EntityMapper.java
- 쓰는 스키마 (3): schema:api/data/ createOntologyAxiom.json; schema:entity/data/ ontologyAxiom.json; schema:type/ include.json

## OntologyAxiomResource.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyAxiomRepository.java
- 이 파일이 씀 (12): service:/ Entity.java; service:jdbi3/ ListFilter.java, OntologyAxiomRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ontology/ OntologyAxiomMapper.java, OntologyResourceAccess.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (7): schema:api/data/ createOntologyAxiom.json, ontologyProfileReport.json, restoreEntity.json; schema:entity/data/ ontologyAxiom.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyBulkResource.java
- 이 파일이 씀 (13): service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, EntityRepository.java; service:ontology/ OntologyBulkExecutionService.java, OntologyBulkJobManager.java, OntologyBulkServiceFactory.java, OntologyBulkTemplateFactory.java; service:resources/ Collection.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java
- 쓰는 스키마 (8): schema:api/data/ ontologyBulkJob.json, ontologyBulkJobList.json, ontologyBulkRequest.json, ontologyBulkResultArtifact.json, ontologyBulkSubmission.json, ontologyBulkTemplate.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyChangeSetMapper.java
- 이 파일을 씀 (2): service:ontology/ OntologyPackSliceApplier.java; service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:mapper/ EntityMapper.java
- 쓰는 스키마 (5): schema:api/data/ createOntologyChangeSet.json; schema:entity/data/ ontologyChangeSet.json; schema:type/ entityReference.json, include.json, ontologyChangeOperation.json

## OntologyChangeSetResource.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyChangeSetRepository.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ GlossaryTermRepository.java, ListFilter.java, OntologyChangeSetRepository.java; service:limits/ Limits.java; service:ontology/ NativeOntologyChanges.java, OntologyChangeApplicationService.java, OntologyChangeSetValidator.java, OntologyEditLeasePolicy.java, OntologyEditLockService.java; service:resources/ Collection.java, EntityResource.java; service:resources/ontology/ OntologyChangeSetMapper.java, OntologyResourceAccess.java; service:security/ Authorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (13): schema:api/data/ applyOntologyChangeSet.json, createOntologyChangeSet.json, ontologyChangeSetCommand.json, restoreEntity.json, updateOntologyChangeSet.json; schema:entity/data/ glossary.json, ontologyChangeSet.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, entityReference.json, include.json, ontologyChangeOperation.json, ontologyEditLeaseToken.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyConceptMapper.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyConceptResource.java
- 이 파일이 씀 (2): service:/ Entity.java; service:mapper/ EntityMapper.java
- 쓰는 스키마 (3): schema:api/data/ createOntologyConcept.json; schema:entity/data/ ontologyConcept.json; schema:type/ include.json

## OntologyConceptResource.java
- 이 파일이 씀 (15): service:/ Entity.java; service:jdbi3/ ListFilter.java, OntologyConceptBindingStore.java, OntologyConceptRepository.java; service:limits/ Limits.java; service:ontology/ OntologyConceptBindingService.java, OntologyConceptQueryService.java; service:resources/ Collection.java, EntityResource.java; service:resources/ontology/ OntologyConceptMapper.java, OntologyResourceAccess.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (11): schema:api/data/ createOntologyConcept.json, ontologyConceptDeleteImpact.json, ontologyConceptQuery.json, restoreEntity.json, updateOntologyConceptBinding.json; schema:entity/data/ ontologyConcept.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, include.json, ontologyAssetConceptLinks.json, ontologyConceptBindingsResponse.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyEditLockResource.java
- 이 파일이 씀 (8): service:/ Entity.java; service:limits/ Limits.java; service:ontology/ OntologyEditLeasePolicy.java, OntologyEditLockService.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (3): schema:api/data/ acquireOntologyEditLock.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ ontologyEditLock.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyImpactResource.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ GlossaryTermRepository.java, EntityRepository.java; service:ontology/ OntologyImpactService.java; service:resources/ Collection.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ BulkFieldHydrator.java, OperationContext.java, ResourceContext.java, SubjectContext.java
- 쓰는 스키마 (7): schema:api/data/ deleteOntologyResource.json, ontologyDeleteResult.json, ontologyImpactReport.json; schema:entity/data/ glossaryTerm.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, include.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyMapper.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/data/ createOntology.json; schema:entity/data/ ontology.json

## OntologyPackResource.java
- 이 파일이 씀 (17): service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, OntologyRepository.java, EntityRepository.java; service:ontology/ OntologyPackInstallations.java, OntologyPackInstaller.java, OntologyPackModels.java, OntologyPackSampler.java, OntologyPackCatalog.java; service:resources/ Collection.java; service:security/ Authorizer.java, DefaultAuthorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java, SubjectContext.java
- 쓰는 스키마 (9): schema:api/data/ installOntologyPack.json, ontologyPackInstallResult.json, ontologyPackList.json, ontologyPackManifest.json, ontologyPackSample.json; schema:entity/data/ glossary.json, ontology.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ include.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyPatternResource.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, OntologyChangeSetRepository.java, EntityRepository.java; service:ontology/ OntologyPatternCatalog.java, OntologyPatternInstantiationService.java, RelationshipTypeResolver.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (5): schema:api/data/ instantiateOntologyPattern.json, ontologyPatternInstantiationResult.json, ontologyPatternList.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json

## OntologyPropertyMapper.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyPropertyResource.java
- 이 파일이 씀 (2): service:/ Entity.java; service:mapper/ EntityMapper.java
- 쓰는 스키마 (3): schema:api/data/ createOntologyProperty.json; schema:entity/data/ ontologyProperty.json; schema:type/ include.json

## OntologyPropertyResource.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ ListFilter.java, OntologyPropertyRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ontology/ OntologyPropertyMapper.java, OntologyResourceAccess.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:api/data/ createOntologyProperty.json, restoreEntity.json; schema:entity/data/ ontologyProperty.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyReasoningResource.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ GlossaryRepository.java, EntityRepository.java; service:rdf/ RdfRepository.java; service:rdf/inference/ InferenceExplanationService.java, InferenceRuleRepository.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (4): schema:api/data/ ontologyInferenceExplanation.json, ontologyInferenceExplanationRequest.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyReleaseResource.java
- 이 파일이 씀 (21): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ ListFilter.java, OntologyConceptBindingStore.java, OntologyReleaseRepository.java; service:limits/ Limits.java; service:ontology/ OntologyBoundAssetLinks.java, OntologyConceptBindingService.java, OntologyExportGate.java, OntologyReleaseComparison.java, OntologyReleaseReader.java, OntologyReleaseStructure.java, OntologyReleaseValidationService.java; service:rdf/ OntologyExportFormat.java, OntologyReleaseExporter.java, RdfRepository.java; service:resources/ Collection.java, EntityResource.java; service:resources/ontology/ OntologyResourceAccess.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (10): schema:api/configuration/ rdfConfiguration.json; schema:api/data/ ontologyReleaseDiff.json, ontologyReleaseExportOptions.json, ontologyReleaseReview.json, ontologyReleaseStructureReport.json, ontologyReleaseValidation.json; schema:entity/data/ ontologyRelease.json; schema:type/ include.json, ontologyReleaseEvent.json, ontologyReleaseMember.json
- API (1): ui:rest/ ontologyAPI.ts

## OntologyResource.java
- 이 파일이 씀 (47): service:/ Entity.java; service:fernet/ Fernet.java; service:jdbi3/ ListFilter.java, OntologyAxiomRepository.java, OntologyConceptBindingStore.java, OntologyConceptRepository.java, OntologyPropertyRepository.java, OntologyReleaseRepository.java, OntologyRepository.java; service:limits/ Limits.java; service:ontology/ NativeOntologyDataGraphPager.java, NativeOntologyDataGraphService.java, NativeOntologyTopologyCursorCodec.java, OntologyConceptBindingService.java, OntologyDraftQuery.java, OntologyFormatDetector.java, OntologyPackCatalog.java, OntologyPackContentLoader.java, OntologyPackInstallJobManager.java, OntologyPackInstallations.java, OntologyPackModels.java, OntologyReleaseActivation.java, OntologyReleaseCapture.java, OntologyReleaseComparison.java, OntologyReleaseHistory.java, OntologyReleaseQuery.java, OntologyReleaseReviewReader.java, OntologyStructureValidator.java, OntologyWorkingSnapshot.java; service:rdf/ NativeOntologyRdfImporter.java, OntologyExportFormat.java, OntologyReleaseExporter.java, RdfRepository.java, RdfUpdater.java, SparqlQueryExecutionGuard.java; service:rdf/federation/ SparqlFederationGuard.java; service:resources/ Collection.java, EntityResource.java; service:resources/ontology/ OntologyMapper.java, OntologyResourceAccess.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (28): schema:api/data/ activateOntologyRelease.json, captureOntologyRelease.json, createOntology.json, createOntologyChangeSet.json, installNativeOntologyPack.json, nativeOntologyDataGraph.json, nativeOntologyDataGraphPage.json, nativeOntologyDataGraphPageRequest.json, nativeOntologyImportDetection.json, nativeOntologyImportPreview.json, nativeOntologyImportSummary.json, ontologyPackInstallJob.json, ontologyProfileReport.json, ontologyReleaseExportOptions.json, ontologyReleaseReview.json, ontologyWorkingDiff.json, previewNativeOntologyImport.json, previewNativeOntologyPack.json, restoreEntity.json; schema:api/rdf/ sparqlQuery.json; schema:entity/data/ ontology.json, ontologyRelease.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, include.json, ontologyReference.json, ontologyReleaseMember.json, ontologyState.json
- API (2): ui:rest/ ontologyAPI.ts, rdfAPI.ts

## OntologyResourceAccess.java
- 이 파일을 씀 (6): service:resources/ontology/ OntologyAxiomResource.java, OntologyChangeSetResource.java, OntologyConceptResource.java, OntologyPropertyResource.java, OntologyReleaseResource.java, OntologyResource.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ EntityRepository.java, OntologyEntityRepository.java; service:security/ Authorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java, ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, OntologyDefinition.java
- 쓰는 스키마 (7): schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, include.json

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
