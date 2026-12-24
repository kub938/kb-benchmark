# openmetadata-service/src/main/java/org/openmetadata/service/ontology

온톨로지 서비스 계층. 변경 세트, 대량 작성, CSV 읽기와 쓰기, 팩 설치, 릴리스 캡처, 바인딩, SHACL 모양 검사, AI 제안, 데이터 그래프 페이지 조회를 맡는다.

## LegacyRelationshipTypeMapper.java
- 이 파일을 씀 (3): service:migration/utils/v210/ OntologyMigration.java; service:ontology/ LegacyRelationshipTypeSynchronizer.java; service:resources/system/ SystemResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ RelationshipTypeIds.java, RelationshipTypeReferenceNames.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (6): schema:configuration/ glossaryTermRelationSettings.json; schema:entity/data/ relationshipType.json; schema:type/ basic.json, entityReference.json, semanticReference.json, status.json

## LegacyRelationshipTypeSynchronizer.java
- 이 파일을 씀 (1): service:resources/system/ SystemResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ RelationshipTypeRepository.java, EntityRepository.java; service:ontology/ LegacyRelationshipTypeMapper.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (3): schema:configuration/ glossaryTermRelationSettings.json; schema:entity/data/ relationshipType.json; schema:type/ include.json

## LlmOntologyAiCompletionGateway.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyAiResource.java
- 이 파일이 씀 (3): service:llm/ LLMCompletionClient.java; service:ontology/ OntologyAiCompletionGateway.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## NativeOntologyChangeExecutor.java
- 이 파일을 씀 (2): service:ontology/ OntologyChangeApplicationService.java, OntologyChangeOperationExecutor.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ OntologyEntityRepository.java, OntologyRepository.java, EntityRepository.java; service:ontology/ NativeOntologyChanges.java, OntologyChangeOperationExecutor.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:entity/data/ ontologyAxiom.json, ontologyChangeSet.json, ontologyConcept.json, ontologyProperty.json, ontologyShape.json; schema:type/ entityRelationship.json, include.json, ontologyChangeOperation.json

## NativeOntologyChanges.java
- 이 파일을 씀 (6): service:ontology/ NativeOntologyChangeExecutor.java, OntologyChangePreflight.java, OntologyChangeSetValidator.java, OntologyDeclinedDefinitions.java, OntologyPackInstallations.java; service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:ontology/ OntologyBindingChanges.java, OntologyChangePreflight.java, OntologyChangeSetValidator.java, OntologyPropertyRules.java, OntologyShapeRules.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java
- 쓰는 스키마 (4): schema:entity/data/ ontologyChangeSet.json, ontologyShape.json; schema:type/ ontologyChangeOperation.json, ontologyProfileViolation.json

## NativeOntologyCsvCells.java
- 이 파일을 씀 (2): service:ontology/ NativeOntologyCsvReader.java, NativeOntologyCsvWriter.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:ontology/ NativeOntologyCsvCodec.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:type/ conceptMapping.json, ontologyExpression.json, ontologyTextAnnotation.json

## NativeOntologyCsvCodec.java
- 이 파일을 씀 (6): service:ontology/ NativeOntologyCsvCells.java, NativeOntologyCsvReader.java, NativeOntologyCsvWriter.java, OntologyFormatDetector.java; service:rdf/ NativeOntologyRdfImporter.java, OntologyReleaseExporter.java
- 이 파일이 씀 (3): service:ontology/ NativeOntologyCsvReader.java, NativeOntologyCsvWriter.java, NativeOntologyDocument.java

## NativeOntologyCsvReader.java
- 이 파일을 씀 (2): service:ontology/ NativeOntologyCsvCodec.java, NativeOntologyCsvWriter.java
- 이 파일이 씀 (7): service:exception/ BadRequestException.java; service:ontology/ NativeOntologyCsvCells.java, NativeOntologyCsvCodec.java, NativeOntologyDocument.java, OwlProfileGuard.java; service:rdf/ OwlEntityDeclarations.java, SafeRdfModelParser.java
- 쓰는 스키마 (8): schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, relationshipType.json; schema:type/ conceptMapping.json, ontologyConceptType.json, ontologyExpression.json, ontologyTextAnnotation.json

## NativeOntologyCsvWriter.java
- 이 파일을 씀 (1): service:ontology/ NativeOntologyCsvCodec.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ NativeOntologyCsvCells.java, NativeOntologyCsvCodec.java, NativeOntologyCsvReader.java, NativeOntologyDocument.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, relationshipType.json; schema:type/ ontologyExpression.json, ontologyTextAnnotation.json

## NativeOntologyDataGraphPager.java
- 이 파일을 씀 (2): service:ontology/ NativeOntologyTopologyCursorCodec.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (14): service:/ Entity.java; service:exception/ BadRequestException.java, PreconditionFailedException.java; service:jdbi3/ CollectionDAO.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java, OntologyDAO.java, OntologyReferenceDAO.java; service:ontology/ NativeOntologyDataGraphService.java, NativeOntologyPrefixLineage.java, NativeOntologyTopologyCursorCodec.java, OntologyConceptBindingService.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/data/ nativeOntologyDataGraphPage.json, nativeOntologyDataGraphPageRequest.json; schema:entity/data/ ontologyAxiom.json, ontologyConcept.json; schema:type/ entityReference.json

## NativeOntologyDataGraphService.java
- 이 파일을 씀 (4): service:ontology/ NativeOntologyDataGraphPager.java, NativeOntologyPrefixLineage.java, OntologyPropertyLinks.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (22): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java, OntologyConceptRepository.java, OntologyReferenceDAO.java, TimeSeriesDAOs.java; service:ontology/ OntologyBindingAccess.java, OntologyConceptBindingService.java, OntologyCountReader.java, OntologyCountRules.java, OntologyPropertyLinks.java, TableProfileFacts.java; service:security/ Authorizer.java, DefaultAuthorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ SubjectContext.java; service:util/ FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (15): schema:api/data/ nativeOntologyAssetCluster.json, nativeOntologyDataGraph.json; schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityLineage.json, entityProfile.json, entityReference.json, entityRelationship.json, include.json, ontologyConceptBindingsResponse.json, ontologyExpression.json, paging.json

## NativeOntologyDocument.java
- 이 파일을 씀 (8): service:jdbi3/ OntologyWorkingModel.java; service:ontology/ NativeOntologyCsvCodec.java, NativeOntologyCsvReader.java, NativeOntologyCsvWriter.java, OntologyPackModels.java; service:rdf/ NativeOntologyRdfImporter.java, NativeOntologyRdfReader.java, OntologyReleaseExporter.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ OwlSyntaxDocumentReader.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:api/data/ nativeOntologyImportSummary.json; schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json

## NativeOntologyPrefixLineage.java
- 이 파일을 씀 (1): service:ontology/ NativeOntologyDataGraphPager.java
- 이 파일이 씀 (5): service:jdbi3/ CollectionDAO.java, OntologyConceptBindingDAO.java, OntologyDAO.java; service:ontology/ NativeOntologyDataGraphService.java, OntologyConceptBindingService.java
- 쓰는 스키마 (3): schema:api/data/ nativeOntologyDataGraphPageRequest.json; schema:type/ entityLineage.json, ontologyConceptBindings.json

## NativeOntologyTopologyCursorCodec.java
- 이 파일을 씀 (2): service:ontology/ NativeOntologyDataGraphPager.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:jdbi3/ OntologyDAO.java, OntologyReferenceDAO.java; service:ontology/ NativeOntologyDataGraphPager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## OntologyAiAvailability.java
- 이 파일을 씀 (2): service:resources/ontology/ OntologyAiResource.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (1): service:llm/ LLMClientHolder.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## OntologyAiCatalog.java
- 이 파일을 씀 (2): service:ontology/ OntologyAiService.java, OpenMetadataOntologyAiCatalog.java
- 쓰는 스키마 (3): schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json

## OntologyAiCompletionGateway.java
- 이 파일을 씀 (5): service:ontology/ LlmOntologyAiCompletionGateway.java, OntologyAiDomainDraftFactory.java, OntologyAiOutputValidator.java, OntologyAiProposalFactory.java, OntologyAiService.java

## OntologyAiDomainDraftFactory.java
- 이 파일을 씀 (1): service:ontology/ OntologyAiService.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyAiCompletionGateway.java, OntologyAiOutputValidator.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (9): schema:api/data/ createOntologyChangeSet.json, ontologyDomainDraftRequest.json; schema:entity/data/ glossary.json, glossaryTerm.json, ontologyChangeSet.json; schema:type/ basic.json, entityReference.json, ontologyChangeOperation.json, status.json

## OntologyAiOutputValidator.java
- 이 파일을 씀 (3): service:ontology/ OntologyAiDomainDraftFactory.java, OntologyAiProposalFactory.java, OntologyAiService.java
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

## OntologyBindingAccess.java
- 이 파일을 씀 (14): service:ontology/ NativeOntologyDataGraphService.java, OntologyChangeEvidenceView.java, OntologyCheckProposals.java, OntologyCheckReconciler.java, OntologyConceptBindingService.java, OntologyConceptQueryService.java, OntologyCountReader.java, OntologyMappingHealthService.java, OntologyMappingReader.java, OntologyShapeCheckReader.java, OntologyStatementService.java, OntologyTableBindingChecks.java, OntologyTableMappings.java, OntologyVersion.java
- 이 파일이 씀 (13): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java; service:ontology/ OntologyConceptBindingService.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ BulkFieldHydrator.java, OperationContext.java, ResourceContext.java, ResourceContextInterface.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, OntologyDefinition.java
- 쓰는 스키마 (3): schema:entity/data/ table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ include.json

## OntologyBindingChangeExecutor.java
- 이 파일을 씀 (2): service:ontology/ OntologyChangeApplicationService.java; service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (9): service:/ Entity.java; service:exception/ PreconditionFailedException.java; service:jdbi3/ OntologyConceptBindingStore.java; service:ontology/ OntologyBindingChanges.java, OntologyBindingRules.java, OntologyChangeOperationExecutor.java, OntologyConceptBindingService.java, OntologyDeclaredJoins.java; service:security/ Authorizer.java
- 쓰는 스키마 (5): schema:entity/data/ ontologyChangeSet.json, ontologyConcept.json, ontologyProperty.json; schema:type/ ontologyBindingChange.json, ontologyChangeOperation.json

## OntologyBindingChanges.java
- 이 파일을 씀 (5): service:ontology/ NativeOntologyChanges.java, OntologyBindingChangeExecutor.java, OntologyChangeApplicationService.java, OntologyDraftPreflight.java; service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyBindingRules.java, OntologyChangeSetValidator.java, OntologyPropertyRules.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (3): schema:type/ ontologyBindingChange.json, ontologyChangeOperation.json, ontologyConceptBindings.json

## OntologyBindingGraphLinks.java
- 이 파일을 씀 (1): service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (6): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:ontology/ OntologyConceptBindingService.java; service:rdf/ RdfGraphService.java; service:security/ AuthorizationException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, ontologyConceptBindings.json

## OntologyBindingRules.java
- 이 파일을 씀 (14): service:ontology/ OntologyBindingChangeExecutor.java, OntologyBindingChanges.java, OntologyBoundTables.java, OntologyCheckGates.java, OntologyConceptBindingService.java, OntologyCountReader.java, OntologyCountRules.java, OntologyDraftPreflight.java, OntologyMappingHealthRules.java, OntologyRecordMapping.java, OntologyTableBindingChecks.java, OntologyTableMappingRules.java; service:rdf/translator/ RdfConceptBindingMapper.java; service:search/ OntologyTermSearch.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:jdbi3/ OntologyConceptBindingDAO.java; service:ontology/sql/ TypedValues.java; service:util/ ChildFieldResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ FieldInterface.java
- 쓰는 스키마 (4): schema:entity/data/ ontologyConcept.json, ontologyProperty.json, table.json; schema:type/ ontologyConceptBindings.json

## OntologyBoundAssetLinks.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyReleaseResource.java
- 이 파일이 씀 (5): service:exception/ BadRequestException.java, EntityNotFoundException.java; service:ontology/ OntologyConceptBindingService.java; service:rdf/ BoundAssetLinks.java; service:security/ AuthorizationException.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyConcept.json; schema:type/ ontologyConceptBindingsResponse.json

## OntologyBoundTables.java
- 이 파일을 씀 (1): service:ontology/ OntologyConceptQueryService.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ OntologyConceptBindingDAO.java; service:ontology/ OntologyBindingRules.java, OntologyConceptSqlGenerator.java, OntologyTableBindingChecks.java
- 쓰는 스키마 (3): schema:entity/data/ ontologyProperty.json, table.json; schema:type/ ontologyConceptBindings.json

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
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyBulkCsvAccumulator.java, OntologyBulkCsvAction.java, OntologyBulkCsvContext.java, OntologyBulkCsvParser.java, OntologyBulkCsvValueParser.java, OntologyBulkPlan.java, OntologyBulkPlanningErrors.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:api/data/ ontologyBulkRequest.json, ontologyBulkResultArtifact.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ basic.json, entityReference.json, ontologyChangeOperation.json, status.json

## OntologyBulkCsvValueParser.java
- 이 파일을 씀 (1): service:ontology/ OntologyBulkCsvPlanner.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyBulkCsvParser.java, OntologyBulkPlanningErrors.java
- 쓰는 스키마 (1): schema:api/data/ ontologyBulkResultArtifact.json

## OntologyBulkDraftFactory.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkExecutionService.java, OntologyBulkServiceFactory.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ ImpersonationContext.java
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
- 이 파일을 씀 (3): service:ontology/ OntologyBulkJobHandler.java, OntologyBulkServiceFactory.java; service:resources/ontology/ OntologyBulkResource.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:csv/ CsvAsyncJobManager.java; service:jobs/ BackgroundJobTypes.java, GenericBackgroundWorker.java, JobDAO.java; service:ontology/ OntologyBulkExecutionService.java, OntologyBulkJobCancelledException.java, OntologyBulkJobHandler.java; service:util/ FullyQualifiedName.java, PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java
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
- 이 파일이 씀 (15): service:/ Entity.java; service:jdbi3/ GlossaryTermRepository.java, OntologyChangeSetRepository.java; service:ontology/ OntologyBulkArtifactFactory.java, OntologyBulkCsvParser.java, OntologyBulkCsvPlanner.java, OntologyBulkDraftFactory.java, OntologyBulkExecutionService.java, OntologyBulkJobManager.java, OntologyBulkPlanner.java, OntologyBulkRequestValidator.java, OntologyFindReplacePlanner.java, OntologyRelationshipRetypePlanner.java, RelationshipTypeResolver.java, RepositoryOntologyBulkTermCatalog.java

## OntologyBulkTemplateFactory.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyBulkResource.java
- 이 파일이 씀 (2): service:ontology/ OntologyBulkCsvParser.java, OntologyBulkExecutionService.java
- 쓰는 스키마 (1): schema:api/data/ ontologyBulkTemplate.json

## OntologyBulkTermCatalog.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkPlanner.java, RepositoryOntologyBulkTermCatalog.java
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, glossaryTerm.json

## OntologyChangeApplicationService.java
- 이 파일을 씀 (5): service:jdbi3/ OntologyChangeSetRepository.java; service:ontology/ OntologyDraftPreflight.java, OntologyPackInstallJobHandler.java, OntologyPackSliceApplier.java; service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (25): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, OntologyAxiomRepository.java, OntologyChangeSetRepository.java, OntologyConceptRepository.java, OntologyPropertyRepository.java, OntologyRepository.java, OntologyShapeRepository.java; service:ontology/ NativeOntologyChangeExecutor.java, OntologyBindingChangeExecutor.java, OntologyBindingChanges.java, OntologyChangeEventPublisher.java, OntologyChangeOperationExecutor.java, OntologyChangePreflight.java, OntologyConceptBindingService.java, OntologyPackCatalog.java, OntologyPackInstallJobManager.java, OntologyPackInstallations.java, OntologyWorkingSnapshot.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (7): schema:entity/data/ ontologyChangeSet.json, ontologyConcept.json; schema:type/ changeEventType.json, entityReference.json, include.json, ontologyChangeApplicationResult.json, ontologyChangeOperation.json

## OntologyChangeEventPublisher.java
- 이 파일을 씀 (3): service:jdbi3/ RelationshipTypeRepository.java; service:ontology/ OntologyChangeApplicationService.java; service:rdf/ GlossaryRdfImporter.java
- 이 파일이 씀 (3): service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, changeEventType.json

## OntologyChangeEvidenceView.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java; service:jdbi3/ OntologyChangeSetRepository.java; service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ PreconditionFailedException.java; service:ontology/ OntologyBindingAccess.java, OntologyChangeSetValidator.java, OntologyConceptBindingService.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/data/ ontologyChangeSet.json; schema:type/ ontologyChangeEvidence.json, ontologyChangeOperation.json

## OntologyChangeOperationExecutor.java
- 이 파일을 씀 (3): service:ontology/ NativeOntologyChangeExecutor.java, OntologyBindingChangeExecutor.java, OntologyChangeApplicationService.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, EntityRepository.java; service:ontology/ NativeOntologyChangeExecutor.java; service:security/ ImpersonationContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:entity/data/ glossary.json, glossaryTerm.json, ontologyChangeSet.json; schema:type/ conceptMapping.json, entityReference.json, include.json, ontologyChangeOperation.json, ontologyRelationship.json, termRelation.json

## OntologyChangePreflight.java
- 이 파일을 씀 (3): service:ontology/ NativeOntologyChanges.java, OntologyChangeApplicationService.java, OntologyDraftNarrowing.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:ontology/ NativeOntologyChanges.java, OntologyClassHierarchy.java; service:rdf/ OwlEntityDeclarations.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (8): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/data/ glossaryTerm.json, ontologyChangeSet.json, ontologyProperty.json; schema:type/ entityReference.json, ontologyChangeOperation.json, ontologyRelationship.json

## OntologyChangeSetReadAccess.java
- 이 파일을 씀 (5): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetEntityTool.java; service:resources/audit/ AuditLogResource.java; service:resources/ontology/ OntologyChangeSetResource.java, OntologyDeclinedDefinitionEndpoint.java, OntologyEditLockResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java
- 쓰는 스키마 (4): schema:entity/data/ glossary.json, ontologyChangeSet.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json

## OntologyChangeSetValidator.java
- 이 파일을 씀 (5): service:jdbi3/ OntologyChangeSetRepository.java; service:ontology/ NativeOntologyChanges.java, OntologyBindingChanges.java, OntologyChangeEvidenceView.java; service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ NativeOntologyChanges.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyChangeSet.json; schema:type/ ontologyChangeOperation.json

## OntologyCheckGates.java
- 이 파일을 씀 (3): service:ontology/ OntologyShapeCardinalityRules.java, OntologyShapeCheckCompiler.java, OntologyShapeValueRules.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:jdbi3/ OntologyConceptBindingDAO.java; service:ontology/ OntologyBindingRules.java, OntologyCheckProbe.java, OntologyPartOutcome.java, OntologyRecordMapping.java, OntologySettled.java, OntologyShapeCheckFacts.java, OntologyTableBindingChecks.java; service:ontology/sql/ SqlEngineFamily.java, TypedRowFilter.java
- 쓰는 스키마 (4): schema:api/data/ ontologyShapeChecks.json; schema:entity/data/ ontologyProperty.json, table.json; schema:type/ ontologyConceptBindings.json

## OntologyCheckProbe.java
- 이 파일을 씀 (6): service:ontology/ OntologyCheckGates.java, OntologyPartOutcome.java, OntologyShapeCardinalityRules.java, OntologyShapeCheckSql.java, OntologyShapeValueRules.java, OntologyShapeCheckAnswer.java
- 이 파일이 씀 (4): service:ontology/ OntologyRecordMapping.java; service:ontology/sql/ SqlEngineFamily.java, TypedRowFilter.java, TypedValue.java

## OntologyCheckProposals.java
- 이 파일을 씀 (1): service:ontology/ OntologyStatementService.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ CollectionDAO.java, TaskRepository.java, TestCaseRepository.java, EntityRepository.java; service:ontology/ OntologyBindingAccess.java, OntologyConceptBindingService.java; service:tasks/ TestCaseSuggestion.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/data/ ontologyShapeChecks.json; schema:entity/tasks/ task.json; schema:tests/ basic.json, testCase.json; schema:type/ include.json

## OntologyCheckReconcileQueue.java
- 이 파일을 씀 (2): service:ontology/ OntologyConceptBindingService.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (2): service:/ Entity.java; service:ontology/ OntologyCheckReconciler.java

## OntologyCheckReconciler.java
- 이 파일을 씀 (1): service:ontology/ OntologyCheckReconcileQueue.java
- 이 파일이 씀 (25): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/workflows/ WorkflowEventConsumer.java; service:jdbi3/ CollectionDAO.java, OntologyConceptBindingStore.java, TaskRepository.java, TestCaseRepository.java, EntityRepository.java; service:ontology/ OntologyBindingAccess.java, OntologyCheckReconciliation.java, OntologyConceptBindingService.java, OntologyReleaseReader.java, OntologyShapeCheckAnswer.java, OntologyShapeCheckReader.java, OntologyVersion.java; service:security/ AuthorizationException.java, Authorizer.java, ChangeActor.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:tasks/ TestCaseSuggestion.java; service:util/ EntityUtil.java, FreshReadScope.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (15): schema:api/data/ ontologyShapeChecks.json; schema:api/tests/ createTestCase.json; schema:entity/data/ ontology.json, ontologyConcept.json, ontologyShape.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/tasks/ task.json; schema:entity/teams/ team.json; schema:tests/ testCase.json; schema:type/ entityReference.json, include.json, ontologyReleaseMember.json, suggestionPayload.json, testCaseProposal.json

## OntologyCheckReconciliation.java
- 이 파일을 씀 (1): service:ontology/ OntologyCheckReconciler.java

## OntologyClassHierarchy.java
- 이 파일을 씀 (15): service:jdbi3/ OntologyConceptBindingStore.java, OntologyConceptRepository.java, OntologyWorkingModel.java; service:ontology/ OntologyChangePreflight.java, OntologyConceptChanges.java, OntologyDisjointnessClashes.java, OntologyDraftPreflight.java, OntologyPropertyHierarchy.java, OntologyReferences.java, OntologyReleaseValidationService.java, OntologyStructureValidator.java, OntologyTableMappingRules.java, OntologyVersion.java; service:rdf/ NativeOntologyRdfReader.java, OntologySkosProjection.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OwlDatatypeSupport.java; service:rdf/ OwlEntityDeclarations.java, OwlSyntaxDocumentReader.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (7): schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json; schema:type/ conceptMapping.json, ontologyConceptType.json, ontologyExpression.json, ontologyProfileViolation.json

## OntologyColumnTypeFit.java
- 이 파일을 씀 (1): service:ontology/ OntologyMappingHealthRules.java
- 이 파일이 씀 (1): service:ontology/ OwlDatatypeSupport.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## OntologyConceptBindingService.java
- 이 파일을 씀 (27): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java; service:ontology/ NativeOntologyDataGraphPager.java, NativeOntologyDataGraphService.java, NativeOntologyPrefixLineage.java, OntologyBindingAccess.java, OntologyBindingChangeExecutor.java, OntologyBindingGraphLinks.java, OntologyBoundAssetLinks.java, OntologyChangeApplicationService.java, OntologyChangeEvidenceView.java, OntologyCheckProposals.java, OntologyCheckReconciler.java, OntologyConceptQueryService.java, OntologyCountReader.java, OntologyMappingHealthService.java, OntologyMappingReader.java, OntologyReleaseValidationService.java, OntologyShapeCheckReader.java, OntologyStatementService.java, OntologyTableBindingChecks.java, OntologyTableMappings.java, OntologyVersion.java; service:resources/ontology/ OntologyChangeSetResource.java, OntologyConceptResource.java, OntologyReleaseResource.java, OntologyResource.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java; service:ontology/ OntologyBindingAccess.java, OntologyBindingRules.java, OntologyCheckReconcileQueue.java, OntologyTableBindingChecks.java; service:rdf/ RdfUpdater.java; service:search/ OntologyTermSearch.java; service:security/ AuthorizationException.java, Authorizer.java; service:util/ FreshReadScope.java, FullyQualifiedName.java, PostCommitActionQueue.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (9): schema:api/data/ updateOntologyConceptBinding.json; schema:entity/data/ ontologyConcept.json, ontologyProperty.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, ontologyAssetConceptLinks.json, ontologyConceptBindings.json, ontologyConceptBindingsResponse.json

## OntologyConceptChanges.java
- 이 파일을 씀 (1): service:ontology/ OntologyReleaseComparison.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyClassHierarchy.java, OntologyReleaseComparison.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (6): schema:api/data/ ontologyReleaseDiff.json, ontologyWorkingDiff.json; schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json; schema:type/ ontologyReleaseMember.json

## OntologyConceptQueryService.java
- 이 파일을 씀 (4): service:ontology/ OntologyConceptSqlGenerator.java, OntologyMappingReader.java, OntologyShapeCheckReader.java; service:resources/ontology/ OntologyConceptResource.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java, TableRepository.java; service:ontology/ OntologyBindingAccess.java, OntologyBoundTables.java, OntologyConceptBindingService.java, OntologyConceptSqlGenerator.java, OntologyMappingReader.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ BulkFieldHydrator.java, OperationContext.java, ResourceContext.java; service:util/ EntityUtil.java, FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (7): schema:api/data/ ontologyConceptQuery.json; schema:entity/data/ ontologyConcept.json, ontologyProperty.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ include.json, ontologyConceptBindings.json

## OntologyConceptSqlGenerator.java
- 이 파일을 씀 (6): service:ontology/ OntologyBoundTables.java, OntologyConceptQueryService.java, OntologyHopJoins.java, OntologyRecordMapping.java, OntologyShapeCheckSql.java, OntologyStatementService.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:ontology/ OntologyConceptQueryService.java, OntologyHopJoins.java, OntologyRecordMapping.java, OntologyRelationPath.java, OntologySelectText.java, OntologyStatementMasks.java, OntologyStatementProjection.java; service:ontology/sql/ SqlEngineFamily.java, TypedRowFilter.java, TypedStatement.java, TypedValue.java, TypedValues.java, FinishedStatement.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (3): schema:api/data/ ontologyConceptQuery.json, ontologyStatementPlan.json; schema:entity/data/ table.json

## OntologyCountReader.java
- 이 파일을 씀 (1): service:ontology/ NativeOntologyDataGraphService.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ CollectionDAO.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java, TimeSeriesDAOs.java; service:ontology/ OntologyBindingAccess.java, OntologyBindingRules.java, OntologyConceptBindingService.java, OntologyCountRules.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:api/data/ nativeOntologyCount.json; schema:entity/data/ table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityProfile.json, entityReference.json, ontologyConceptBindings.json

## OntologyCountRules.java
- 이 파일을 씀 (2): service:ontology/ NativeOntologyDataGraphService.java, OntologyCountReader.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ OntologyConceptBindingDAO.java; service:ontology/ OntologyBindingRules.java, OntologyMappingReader.java, OntologyRelationPath.java
- 쓰는 스키마 (3): schema:api/data/ nativeOntologyCount.json; schema:entity/data/ table.json; schema:type/ ontologyConceptBindings.json

## OntologyDecisionNotice.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyReleaseRepository.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ActivityStreamRepository.java
- 쓰는 스키마 (5): schema:entity/activity/ activityEvent.json; schema:entity/data/ ontologyRelease.json; schema:entity/tasks/ task.json; schema:type/ entityReference.json, include.json

## OntologyDeclaredJoins.java
- 이 파일을 씀 (1): service:ontology/ OntologyBindingChangeExecutor.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:type/ include.json, ontologyBindingChange.json, ontologyConceptBindings.json

## OntologyDeclaredKeys.java
- 이 파일을 씀 (1): service:ontology/ OntologyShapeCardinalityRules.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyRecordMapping.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## OntologyDeclinedDefinitions.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyDeclinedDefinitionEndpoint.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ OntologyDeclinedDefinitionDAO.java; service:ontology/ NativeOntologyChanges.java, OntologyDefinitionDigest.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (10): schema:entity/data/ ontologyAxiom.json, ontologyChangeSet.json, ontologyConcept.json, ontologyProperty.json, ontologyShape.json; schema:type/ ontologyBindingChange.json, ontologyChangeOperation.json, ontologyDeclinedDefinition.json, ontologyDeclinedDefinitionMatches.json, ontologyDeclinedDefinitionPage.json

## OntologyDefinitionDigest.java
- 이 파일을 씀 (1): service:ontology/ OntologyDeclinedDefinitions.java
- 이 파일이 씀 (3): service:ontology/ OntologyJson.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, ontologyShape.json; schema:type/ ontologyBindingChange.json

## OntologyDefinitionStatusResolver.java
- 이 파일을 씀 (2): service:jdbi3/ OntologyConceptRepository.java; service:ontology/ OntologyUnpublishedChanges.java
- 이 파일이 씀 (8): service:jdbi3/ CollectionDAO.java, OntologyReleaseDAO.java; service:ontology/ OntologyReleaseComparison.java, OntologyReleaseMemberQuery.java, OntologyReleaseReader.java, OntologyReleaseRoles.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java
- 쓰는 스키마 (3): schema:entity/data/ ontologyRelease.json; schema:type/ ontologyDefinitionStatus.json, ontologyReleaseMember.json

## OntologyDisjointnessClashes.java
- 이 파일을 씀 (2): service:ontology/ OntologyStructureValidator.java; service:rdf/ NativeOntologyRdfImporter.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyClassHierarchy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (3): schema:entity/data/ ontologyAxiom.json, ontologyConcept.json; schema:type/ ontologyExpression.json

## OntologyDraftNarrowing.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyChangeSetRepository.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyChangePreflight.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyChangeSet.json; schema:type/ ontologyChangeOperation.json

## OntologyDraftPreflight.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ OntologyConceptBindingStore.java; service:ontology/ OntologyBindingChanges.java, OntologyBindingRules.java, OntologyChangeApplicationService.java, OntologyClassHierarchy.java; service:rdf/ OwlEntityDeclarations.java
- 쓰는 스키마 (5): schema:entity/data/ table.json; schema:type/ include.json, ontologyBindingChange.json, ontologyChangeOperation.json, ontologyConceptBindings.json

## OntologyDraftQuery.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (7): service:ontology/ OntologyReleaseContent.java, OntologyReleaseManifest.java, OntologyWorkingSnapshot.java; service:rdf/ OntologyReleaseProjection.java, OntologySparqlQueryService.java; service:rdf/federation/ SparqlFederationGuard.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (3): schema:api/rdf/ sparqlQuery.json; schema:entity/data/ ontologyRelease.json; schema:type/ ontologyReleaseMember.json

## OntologyEditLeasePolicy.java
- 이 파일을 씀 (3): service:ontology/ OntologyEditLockService.java; service:resources/ontology/ OntologyChangeSetResource.java, OntologyEditLockResource.java
- 이 파일이 씀 (2): service:jdbi3/ RdfInfraDAOs.java; service:monitoring/ OntologyMetrics.java

## OntologyEditLockService.java
- 이 파일을 씀 (2): service:resources/ontology/ OntologyChangeSetResource.java, OntologyEditLockResource.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ DeadlockRetry.java, RdfInfraDAOs.java; service:ontology/ OntologyEditLeasePolicy.java
- 쓰는 스키마 (4): schema:api/data/ acquireOntologyEditLock.json; schema:type/ entityReference.json, include.json, ontologyEditLock.json

## OntologyExportGate.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyReleaseResource.java
- 쓰는 스키마 (1): schema:api/data/ ontologyReleaseValidation.json

## OntologyExpressionShape.java
- 이 파일을 씀 (1): service:ontology/ OwlProfileGuard.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:type/ ontologyExpression.json

## OntologyFindReplacePlanner.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkPlanner.java, OntologyBulkServiceFactory.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyBulkPlan.java, OntologyBulkPlanningErrors.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/data/ ontologyBulkRequest.json, ontologyBulkResultArtifact.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ ontologyChangeOperation.json

## OntologyFormatDetector.java
- 이 파일을 씀 (2): service:rdf/ NativeOntologyRdfImporter.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (1): service:ontology/ NativeOntologyCsvCodec.java
- 쓰는 스키마 (1): schema:api/data/ previewNativeOntologyImport.json

## OntologyHeldDatatypes.java
- 이 파일을 씀 (1): service:ontology/ OntologyShapeValueRules.java
- 이 파일이 씀 (1): service:ontology/sql/ SqlEngineFamily.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## OntologyHopJoins.java
- 이 파일을 씀 (1): service:ontology/ OntologyConceptSqlGenerator.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:ontology/ OntologyConceptSqlGenerator.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## OntologyImpactService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyImpactResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ GlossaryTermRepository.java, EntityRepository.java; service:security/jwt/ InternalActionTokenSigner.java; service:util/ FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (11): schema:api/data/ deleteOntologyResource.json, ontologyDeleteResult.json, ontologyImpactReport.json; schema:api/tests/ moveGlossaryTermRequest.json; schema:entity/data/ glossaryTerm.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ conceptMapping.json, entityReference.json, entityRelationship.json, include.json, termRelation.json

## OntologyIriMinter.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyEntityRepository.java

## OntologyJson.java
- 이 파일을 씀 (7): service:jdbi3/ OntologyReleaseDAO.java; service:ontology/ OntologyDefinitionDigest.java, OntologyPackInstallations.java, OntologyPackSlicePlan.java, OntologyReleaseContent.java, OntologyReleaseManifest.java, OntologyReview.java
- 이 파일이 씀 (2): openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## OntologyLayerValidator.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyRepository.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:type/ ontologyConfiguration.json

## OntologyMappingHealthRules.java
- 이 파일을 씀 (1): service:ontology/ OntologyMappingHealthService.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ OntologyConceptBindingDAO.java; service:ontology/ OntologyBindingRules.java, OntologyColumnTypeFit.java; service:security/mask/ PIIMasker.java
- 쓰는 스키마 (5): schema:api/data/ ontologyMappingHealth.json; schema:entity/data/ ontologyProperty.json, table.json; schema:type/ entityReference.json, ontologyConceptBindings.json

## OntologyMappingHealthService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:jdbi3/ EntityRepository.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java; service:ontology/ OntologyBindingAccess.java, OntologyConceptBindingService.java, OntologyMappingHealthRules.java; service:security/ Authorizer.java; service:util/ FreshReadScope.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (6): schema:api/data/ ontologyMappingHealth.json; schema:entity/data/ ontology.json, ontologyProperty.json, table.json; schema:type/ entityReference.json, ontologyConceptBindings.json

## OntologyMappingReader.java
- 이 파일을 씀 (5): service:ontology/ OntologyConceptQueryService.java, OntologyCountRules.java, OntologyShapeCheckReader.java, OntologyStatementService.java, OntologyTableMappings.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java; service:ontology/ OntologyBindingAccess.java, OntologyConceptBindingService.java, OntologyConceptQueryService.java, OntologyRecordMapping.java, OntologyRelationPath.java; service:security/ AuthorizationException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## OntologyPackCatalog.java
- 이 파일을 씀 (11): service:jdbi3/ OntologyChangeSetRepository.java; service:ontology/ OntologyChangeApplicationService.java, OntologyPackContentLoader.java, OntologyPackInstallJobHandler.java, OntologyPackInstallJobManager.java, OntologyPackInstallations.java, OntologyPackInstaller.java, OntologyPackModels.java, OntologyPackSampler.java; service:resources/ontology/ OntologyResource.java, OntologyPackResource.java
- 이 파일이 씀 (3): service:ontology/ OntologyPackContentLoader.java, OntologyPackVerifier.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/data/ ontologyPackManifest.json; schema:type/ ontologyPackModule.json

## OntologyPackContentLoader.java
- 이 파일을 씀 (8): service:ontology/ OntologyPackCatalog.java, OntologyPackInstallJobHandler.java, OntologyPackInstallations.java, OntologyPackInstaller.java, OntologyPackModels.java, OntologyPackSampler.java, OntologyPackVerifier.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (1): service:ontology/ OntologyPackCatalog.java
- 쓰는 스키마 (2): schema:api/data/ ontologyPackManifest.json; schema:type/ ontologyPackModule.json

## OntologyPackInstallCancelledException.java
- 이 파일을 씀 (2): service:ontology/ OntologyPackInstallJobHandler.java, OntologyPackInstallJobManager.java

## OntologyPackInstallJobHandler.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java; service:ontology/ OntologyPackInstallJobManager.java, OntologyPackModels.java, OntologyPackSliceApplier.java
- 이 파일이 씀 (17): service:/ Entity.java; service:jdbi3/ GlossaryTermRepository.java, OntologyChangeSetRepository.java, OntologyRepository.java; service:jobs/ BackgroundJobException.java, JobHandler.java; service:ontology/ OntologyChangeApplicationService.java, OntologyPackCatalog.java, OntologyPackContentLoader.java, OntologyPackInstallCancelledException.java, OntologyPackInstallJobManager.java, OntologyPackInstallations.java, OntologyPackModels.java, OntologyPackSliceApplier.java, OntologyPackSlicePlan.java, OntologyWorkingSnapshot.java; service:rdf/ NativeOntologyRdfImporter.java
- 쓰는 스키마 (6): schema:api/data/ createOntologyChangeSet.json, ontologyPackInstallJobArguments.json, ontologyPackInstallPlan.json; schema:jobs/ backgroundJob.json; schema:type/ ontologyPackModule.json, ontologyPackSource.json

## OntologyPackInstallJobManager.java
- 이 파일을 씀 (3): service:ontology/ OntologyChangeApplicationService.java, OntologyPackInstallJobHandler.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jobs/ GenericBackgroundWorker.java, JobDAO.java; service:ontology/ OntologyPackCatalog.java, OntologyPackInstallCancelledException.java, OntologyPackInstallJobHandler.java, OntologyPackInstallations.java; service:util/ PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:api/data/ ontologyPackInstallJob.json, ontologyPackInstallJobArguments.json, ontologyPackInstallPlan.json, ontologyPackManifest.json; schema:jobs/ backgroundJob.json; schema:type/ ontologyPackModule.json, ontologyPackSource.json

## OntologyPackInstallations.java
- 이 파일을 씀 (8): service:jdbi3/ OntologyChangeSetRepository.java, OntologyRepository.java; service:ontology/ OntologyChangeApplicationService.java, OntologyPackInstallJobHandler.java, OntologyPackInstallJobManager.java, OntologyPackSlicePlan.java; service:resources/ontology/ OntologyPackResource.java, OntologyResource.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java, PreconditionFailedException.java; service:ontology/ NativeOntologyChanges.java, OntologyJson.java, OntologyPackCatalog.java, OntologyPackContentLoader.java, OntologyPackSlicePlan.java, OntologyWorkingSnapshot.java; service:rdf/ NativeOntologyRdfImporter.java, RdfSerializationFormat.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (10): schema:api/data/ ontologyPackInstallPlan.json, ontologyPackManifest.json; schema:entity/data/ ontology.json, ontologyChangeSet.json; schema:type/ ontologyChangeOperation.json, ontologyPackInstallation.json, ontologyPackInstallationRecord.json, ontologyPackModule.json, ontologyPackModuleInstallation.json, ontologyPackSource.json

## OntologyPackInstaller.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyPackResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:monitoring/ OntologyMetrics.java; service:ontology/ OntologyPackCatalog.java, OntologyPackContentLoader.java; service:rdf/ GlossaryRdfImporter.java
- 쓰는 스키마 (5): schema:api/data/ installOntologyPack.json, ontologyImportResult.json, ontologyPackInstallResult.json, ontologyPackManifest.json; schema:type/ ontologyPackModule.json

## OntologyPackModels.java
- 이 파일을 씀 (4): service:ontology/ OntologyPackInstallJobHandler.java, OntologyPackSampler.java; service:resources/ontology/ OntologyPackResource.java, OntologyResource.java
- 이 파일이 씀 (8): service:ontology/ NativeOntologyDocument.java, OntologyPackCatalog.java, OntologyPackContentLoader.java, OntologyPackInstallJobHandler.java; service:rdf/ NativeOntologyRdfImporter.java, RdfSerializationFormat.java, SafeRdfModelParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ ontologyPackModule.json

## OntologyPackSampler.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyPackResource.java
- 이 파일이 씀 (6): service:ontology/ OntologyPackCatalog.java, OntologyPackContentLoader.java, OntologyPackModels.java, OntologyWorkingSnapshot.java; service:rdf/ NativeOntologyRdfImporter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:api/data/ ontologyPackSample.json; schema:entity/data/ ontology.json, ontologyAxiom.json; schema:type/ ontologyChangeOperation.json, ontologyExpression.json, ontologyPackModule.json, ontologyReleaseMember.json, ontologyState.json

## OntologyPackSliceApplier.java
- 이 파일을 씀 (1): service:ontology/ OntologyPackInstallJobHandler.java
- 이 파일이 씀 (8): service:jdbi3/ OntologyChangeSetRepository.java, OntologyRepository.java, EntityRepository.java; service:ontology/ OntologyChangeApplicationService.java, OntologyPackInstallJobHandler.java, OntologyPackSlicePlan.java; service:resources/ontology/ OntologyChangeSetMapper.java; service:security/ ImpersonationContext.java
- 쓰는 스키마 (4): schema:api/data/ createOntologyChangeSet.json; schema:entity/data/ ontologyChangeSet.json; schema:type/ ontologyChangeApplicationResult.json, ontologyPackSource.json

## OntologyPackSlicePlan.java
- 이 파일을 씀 (3): service:ontology/ OntologyPackInstallJobHandler.java, OntologyPackInstallations.java, OntologyPackSliceApplier.java
- 이 파일이 씀 (2): service:ontology/ OntologyJson.java, OntologyPackInstallations.java
- 쓰는 스키마 (3): schema:entity/data/ ontologyConcept.json, ontologyProperty.json; schema:type/ ontologyChangeOperation.json

## OntologyPackVerifier.java
- 이 파일을 씀 (1): service:ontology/ OntologyPackCatalog.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyPackContentLoader.java
- 쓰는 스키마 (2): schema:api/data/ ontologyPackManifest.json; schema:type/ ontologyPackModule.json

## OntologyPartOutcome.java
- 이 파일을 씀 (5): service:ontology/ OntologyCheckGates.java, OntologyShapeCardinalityRules.java, OntologyShapeCheckAnswer.java, OntologyShapeCheckCompiler.java, OntologyShapeValueRules.java
- 이 파일이 씀 (3): service:jdbi3/ OntologyConceptBindingDAO.java; service:ontology/ OntologyCheckProbe.java, OntologyShapeCheckFacts.java
- 쓰는 스키마 (1): schema:api/data/ ontologyShapeChecks.json

## OntologyPatternCatalog.java
- 이 파일을 씀 (4): service:ontology/ OntologyPatternDraftFactory.java, OntologyPatternInstantiationService.java, OntologyPatternRequestValidator.java; service:resources/ontology/ OntologyPatternResource.java
- 쓰는 스키마 (2): schema:api/data/ ontologyPatternList.json, ontologyPatternTemplate.json

## OntologyPatternDraftFactory.java
- 이 파일을 씀 (1): service:ontology/ OntologyPatternInstantiationService.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyPatternCatalog.java, OntologyPatternRequestValidator.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (10): schema:api/data/ instantiateOntologyPattern.json; schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json; schema:type/ basic.json, entityReference.json, ontologyChangeOperation.json, ontologyRelationship.json, status.json, termRelation.json

## OntologyPatternInstantiationService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyPatternResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ OntologyChangeSetRepository.java, EntityRepository.java; service:ontology/ OntologyPatternCatalog.java, OntologyPatternDraftFactory.java, OntologyPatternRequestValidator.java, RelationshipTypeResolver.java; service:security/ ImpersonationContext.java
- 쓰는 스키마 (5): schema:api/data/ instantiateOntologyPattern.json, ontologyPatternInstantiationResult.json; schema:entity/data/ glossary.json, ontologyChangeSet.json; schema:type/ basic.json

## OntologyPatternRequestValidator.java
- 이 파일을 씀 (2): service:ontology/ OntologyPatternDraftFactory.java, OntologyPatternInstantiationService.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyPatternCatalog.java
- 쓰는 스키마 (2): schema:api/data/ instantiateOntologyPattern.json, ontologyPatternTemplate.json

## OntologyPortablePattern.java
- 이 파일을 씀 (1): service:ontology/ OntologyShapeValueRules.java

## OntologyPropertyHierarchy.java
- 이 파일을 씀 (1): service:ontology/ OntologyStructureValidator.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyClassHierarchy.java, OwlProfileGuard.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyProperty.json, relationshipType.json

## OntologyPropertyLinks.java
- 이 파일을 씀 (1): service:ontology/ NativeOntologyDataGraphService.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ NativeOntologyDataGraphService.java
- 쓰는 스키마 (1): schema:entity/data/ ontologyProperty.json

## OntologyPropertyRules.java
- 이 파일을 씀 (6): service:jdbi3/ OntologyEntityRepository.java, OntologyPropertyRepository.java; service:ontology/ NativeOntologyChanges.java, OntologyBindingChanges.java; service:rdf/ NativeOntologyRdfImporter.java, NativeOntologyRdfReader.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OwlDatatypeSupport.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/data/ ontologyProperty.json, relationshipType.json; schema:type/ ontologyExpression.json

## OntologyPublicationStatusResolver.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyRepository.java
- 이 파일이 씀 (4): service:jdbi3/ CollectionDAO.java, EntityDAO.java; service:ontology/ OntologyReleaseRoles.java, OntologyUnpublishedChanges.java
- 쓰는 스키마 (4): schema:entity/data/ ontology.json, ontologyRelease.json; schema:type/ ontologyPublicationStatus.json, status.json

## OntologyRecordMapping.java
- 이 파일을 씀 (18): service:ontology/ OntologyCheckGates.java, OntologyCheckProbe.java, OntologyConceptSqlGenerator.java, OntologyDeclaredKeys.java, OntologyMappingReader.java, OntologyRelationPath.java, OntologyShapeCardinalityRules.java, OntologyShapeCheckFacts.java, OntologyShapeCheckReader.java, OntologyShapeCheckSql.java, OntologyStatementMasks.java, OntologyStatementProjection.java, OntologyStatementService.java, OntologyTableMappings.java, OntologyVersion.java, OntologyShapeCheckAnswer.java, OntologyShapeCheckCompiler.java, OntologyShapeValueRules.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ OntologyConceptBindingDAO.java; service:ontology/ OntologyBindingRules.java, OntologyConceptSqlGenerator.java, OntologyTableBindingChecks.java; service:ontology/sql/ TypedRowFilter.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyProperty.json, table.json

## OntologyReferences.java
- 이 파일을 씀 (3): service:jdbi3/ OntologyReferenceIndex.java, OntologyWorkingModel.java; service:ontology/ OntologyStructureValidator.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:ontology/ OntologyClassHierarchy.java; service:rdf/ OwlSyntaxDocumentReader.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java
- 쓰는 스키마 (8): schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, ontologyShape.json; schema:type/ ontologyExpression.json, ontologyReference.json, ontologyShapeConstraint.json

## OntologyRelationPath.java
- 이 파일을 씀 (4): service:ontology/ OntologyConceptSqlGenerator.java, OntologyCountRules.java, OntologyMappingReader.java, OntologyStatementService.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ OntologyConceptBindingDAO.java; service:ontology/ OntologyRecordMapping.java
- 쓰는 스키마 (3): schema:api/data/ ontologyStatementPlan.json; schema:entity/data/ ontologyProperty.json; schema:type/ ontologyConceptBindings.json

## OntologyRelationshipRetypePlanner.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkPlanner.java, OntologyBulkServiceFactory.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyBulkPlan.java, OntologyBulkPlanningErrors.java, RelationshipTypeResolver.java
- 쓰는 스키마 (7): schema:api/data/ ontologyBulkRequest.json, ontologyBulkResultArtifact.json; schema:entity/data/ glossaryTerm.json, relationshipType.json; schema:type/ ontologyChangeOperation.json, ontologyRelationship.json, termRelation.json

## OntologyReleaseActivation.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (18): service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, OntologyReleaseRepository.java, OntologyRepository.java, TaskRepository.java, EntityRepository.java; service:ontology/ OntologyReleasePublication.java, OntologyReleaseReader.java, OntologyStructureValidator.java; service:rdf/ OntologyActiveGraph.java; service:search/ OntologyTermSearch.java; service:security/ AuthorizationException.java; service:util/ FreshReadScope.java, PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:api/data/ activateOntologyRelease.json; schema:entity/data/ ontologyRelease.json; schema:entity/tasks/ task.json; schema:type/ include.json, ontologyReleaseEvent.json, ontologyState.json, status.json

## OntologyReleaseCapture.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (19): service:exception/ BadRequestException.java, PreconditionFailedException.java; service:jdbi3/ CollectionDAO.java, OntologyEntityRepository.java, OntologyReleaseRepository.java, OntologyRepository.java, EntityRepository.java; service:ontology/ OntologyReleaseComparison.java, OntologyReleaseContent.java, OntologyReleaseManifest.java, OntologyReleasePublication.java, OntologyReleaseReader.java, OntologyReview.java, OntologyStructureValidator.java, OntologyWorkingSnapshot.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:api/data/ captureOntologyRelease.json; schema:entity/data/ ontology.json, ontologyRelease.json; schema:type/ include.json, ontologyReleaseChangeSummary.json, ontologyReleaseMember.json, ontologyState.json, status.json

## OntologyReleaseComparison.java
- 이 파일을 씀 (7): service:ontology/ OntologyConceptChanges.java, OntologyDefinitionStatusResolver.java, OntologyReleaseCapture.java, OntologyReleaseValidationService.java, OntologyUnpublishedChanges.java; service:resources/ontology/ OntologyReleaseResource.java, OntologyResource.java
- 이 파일이 씀 (11): service:exception/ BadRequestException.java, PreconditionFailedException.java; service:jdbi3/ OntologyReleaseRepository.java, EntityRepository.java; service:ontology/ OntologyConceptChanges.java, OntologyReleaseReader.java, OntologyReview.java, OntologyWorkingSnapshot.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java
- 쓰는 스키마 (11): schema:api/data/ ontologyReleaseDiff.json, ontologyWorkingDiff.json; schema:entity/data/ ontologyConcept.json, ontologyProperty.json, ontologyRelease.json; schema:type/ include.json, ontologyReleaseChangeSummary.json, ontologyReleaseKindCounts.json, ontologyReleaseMember.json, ontologyState.json, paging.json

## OntologyReleaseContent.java
- 이 파일을 씀 (4): service:ontology/ OntologyDraftQuery.java, OntologyReleaseCapture.java, OntologyReview.java, OntologyWorkingSnapshot.java
- 이 파일이 씀 (3): service:ontology/ OntologyJson.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, ontologyShape.json

## OntologyReleaseHistory.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (5): service:exception/ BadRequestException.java; service:jdbi3/ OntologyReleaseDAO.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (1): schema:entity/data/ ontologyRelease.json

## OntologyReleaseManifest.java
- 이 파일을 씀 (8): service:jdbi3/ OntologyWorkingModel.java; service:ontology/ OntologyDraftQuery.java, OntologyReleaseCapture.java, OntologyReleaseReader.java, OntologyShapeRules.java, OntologyWorkingSnapshot.java; service:rdf/ OntologyReleaseProjection.java, OntologySkosProjection.java
- 이 파일이 씀 (3): service:exception/ BadRequestException.java; service:ontology/ OntologyJson.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyRelease.json; schema:type/ ontologyReleaseMember.json

## OntologyReleaseMemberQuery.java
- 이 파일을 씀 (2): service:ontology/ OntologyDefinitionStatusResolver.java, OntologyUnpublishedChanges.java
- 이 파일이 씀 (1): service:jdbi3/ EntityDAO.java

## OntologyReleasePublication.java
- 이 파일을 씀 (2): service:ontology/ OntologyReleaseActivation.java, OntologyReleaseCapture.java
- 이 파일이 씀 (4): service:exception/ BadRequestException.java, PreconditionFailedException.java; service:jdbi3/ CollectionDAO.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:api/data/ captureOntologyRelease.json; schema:entity/data/ ontologyRelease.json; schema:type/ ontologyState.json

## OntologyReleaseQuery.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (13): service:exception/ BadRequestException.java; service:jdbi3/ OntologyReleaseRepository.java, OntologyRepository.java, EntityRepository.java; service:ontology/ OntologyReleaseReader.java; service:rdf/ OntologyActiveGraph.java, OntologyReleaseProjection.java, OntologySparqlQueryService.java, RdfRepository.java, SparqlQueryExecutionGuard.java, SparqlQueryLimits.java; service:rdf/federation/ SparqlFederationGuard.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (3): schema:api/rdf/ sparqlQuery.json; schema:entity/data/ ontologyRelease.json; schema:type/ include.json

## OntologyReleaseReader.java
- 이 파일을 씀 (21): service:jdbi3/ OntologyWorkingModel.java; service:ontology/ OntologyCheckReconciler.java, OntologyDefinitionStatusResolver.java, OntologyReleaseActivation.java, OntologyReleaseCapture.java, OntologyReleaseComparison.java, OntologyReleaseQuery.java, OntologyReleaseStructure.java, OntologyReleaseValidationService.java, OntologyStructureValidator.java, OntologyUnpublishedChanges.java, OntologyVersion.java; service:rdf/ NativeOntologyValidation.java, OntologyActiveGraph.java, OntologyReleaseExporter.java, OntologyReleaseProjection.java, OntologySkosProjection.java; service:rdf/translator/ DatabaseConceptBindingLookup.java; service:resources/ontology/ OntologyReleaseResource.java, OntologyResourceAccess.java; service:search/ OntologyTermSearch.java
- 이 파일이 씀 (5): service:exception/ BadRequestException.java; service:jdbi3/ CollectionDAO.java; service:ontology/ OntologyReleaseManifest.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, ontologyRelease.json, ontologyShape.json; schema:type/ ontologyReleaseMember.json

## OntologyReleaseReviewReader.java
- 이 파일을 씀 (2): service:jdbi3/ OntologyReleaseRepository.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:governance/workflows/ OntologyApprovalWorkflow.java; service:jdbi3/ TaskRepository.java; service:security/policyevaluator/ SubjectContext.java; service:tasks/ TaskReviewVotes.java
- 쓰는 스키마 (6): schema:api/data/ ontologyReleaseReview.json; schema:entity/data/ ontologyRelease.json; schema:entity/tasks/ task.json; schema:type/ entityReference.json, ontologyApprovalRule.json, status.json

## OntologyReleaseRoles.java
- 이 파일을 씀 (2): service:ontology/ OntologyDefinitionStatusResolver.java, OntologyPublicationStatusResolver.java
- 이 파일이 씀 (4): service:jdbi3/ CollectionDAO.java, EntityDAO.java, OntologyReleaseDAO.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyRelease.json; schema:type/ status.json

## OntologyReleaseStructure.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyReleaseResource.java
- 이 파일이 씀 (4): service:jdbi3/ OntologyReleaseRepository.java; service:ontology/ OntologyReleaseReader.java, OntologyStructureValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (2): schema:api/data/ ontologyReleaseStructureReport.json; schema:entity/data/ ontologyRelease.json

## OntologyReleaseValidationService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyReleaseResource.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:jdbi3/ OntologyReleaseRepository.java; service:ontology/ OntologyClassHierarchy.java, OntologyConceptBindingService.java, OntologyReleaseComparison.java, OntologyReleaseReader.java, OntologyStructureValidator.java; service:rdf/ NativeOntologyValidation.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (10): schema:api/data/ ontologyReleaseDiff.json, ontologyReleaseStructureReport.json, ontologyReleaseValidation.json; schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, ontologyRelease.json; schema:type/ entityReference.json, ontologyConceptBindingsResponse.json, ontologyReleaseMember.json

## OntologyReview.java
- 이 파일을 씀 (3): service:jdbi3/ OntologyReleaseRepository.java; service:ontology/ OntologyReleaseCapture.java, OntologyReleaseComparison.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:ontology/ OntologyJson.java, OntologyReleaseContent.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/data/ ontologyRelease.json; schema:entity/tasks/ task.json; schema:type/ entityReference.json, ontologyReviewTarget.json, status.json

## OntologySelectText.java
- 이 파일을 씀 (2): service:ontology/ OntologyConceptSqlGenerator.java, OntologyShapeCheckSql.java
- 이 파일이 씀 (2): service:ontology/sql/ TypedStatement.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (1): schema:api/data/ ontologyConceptQuery.json

## OntologySettled.java
- 이 파일을 씀 (4): service:ontology/ OntologyCheckGates.java, OntologyShapeCardinalityRules.java, OntologyShapeCheckCompiler.java, OntologyShapeValueRules.java
- 쓰는 스키마 (1): schema:api/data/ ontologyShapeChecks.json

## OntologyShapeCardinalityRules.java
- 이 파일을 씀 (1): service:ontology/ OntologyShapeCheckCompiler.java
- 이 파일이 씀 (7): service:ontology/ OntologyCheckGates.java, OntologyCheckProbe.java, OntologyDeclaredKeys.java, OntologyPartOutcome.java, OntologyRecordMapping.java, OntologySettled.java, OntologyShapeCheckFacts.java
- 쓰는 스키마 (3): schema:api/data/ ontologyShapeChecks.json; schema:entity/data/ ontologyProperty.json; schema:type/ ontologyConceptBindings.json

## OntologyShapeCheckAnswer.java
- 이 파일을 씀 (3): service:ontology/ OntologyCheckReconciler.java, OntologyShapeCheckReader.java, OntologyStatementService.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ OntologyConceptBindingDAO.java; service:ontology/ OntologyPartOutcome.java, OntologyShapeCheckCompiler.java, OntologyShapeCheckFacts.java, OntologyShapeCheckSql.java, OntologyCheckProbe.java, OntologyRecordMapping.java; service:ontology/sql/ SqlEngineFamily.java, FinishedStatement.java; service:resources/feeds/ MessageParser.java
- 쓰는 스키마 (5): schema:api/data/ ontologyShapeChecks.json; schema:entity/data/ ontologyShape.json, table.json; schema:tests/ testCase.json; schema:type/ ontologyShapeConstraint.json

## OntologyShapeCheckCompiler.java
- 이 파일을 씀 (1): service:ontology/ OntologyShapeCheckAnswer.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ OntologyConceptBindingDAO.java; service:ontology/ OntologyCheckGates.java, OntologyPartOutcome.java, OntologySettled.java, OntologyShapeCardinalityRules.java, OntologyShapeCheckFacts.java, OntologyShapeValueRules.java, OntologyRecordMapping.java
- 쓰는 스키마 (4): schema:api/data/ ontologyShapeChecks.json; schema:entity/data/ ontologyProperty.json, ontologyShape.json; schema:type/ ontologyShapeConstraint.json

## OntologyShapeCheckFacts.java
- 이 파일을 씀 (7): service:ontology/ OntologyCheckGates.java, OntologyPartOutcome.java, OntologyShapeCardinalityRules.java, OntologyShapeCheckAnswer.java, OntologyShapeCheckCompiler.java, OntologyShapeCheckReader.java, OntologyShapeValueRules.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ OntologyConceptBindingDAO.java; service:ontology/ OntologyRecordMapping.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyProperty.json; schema:type/ ontologyConceptBindings.json

## OntologyShapeCheckReader.java
- 이 파일을 씀 (2): service:ontology/ OntologyCheckReconciler.java, OntologyStatementService.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java; service:ontology/ OntologyBindingAccess.java, OntologyConceptBindingService.java, OntologyConceptQueryService.java, OntologyMappingReader.java, OntologyRecordMapping.java, OntologyShapeCheckAnswer.java, OntologyShapeCheckFacts.java, OntologyVersion.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (5): schema:entity/data/ ontologyConcept.json, ontologyProperty.json, ontologyShape.json; schema:type/ ontologyConceptBindings.json, ontologyShapeConstraint.json

## OntologyShapeCheckSql.java
- 이 파일을 씀 (1): service:ontology/ OntologyShapeCheckAnswer.java
- 이 파일이 씀 (7): service:ontology/ OntologyCheckProbe.java, OntologyConceptSqlGenerator.java, OntologyRecordMapping.java, OntologySelectText.java; service:ontology/sql/ TypedStatement.java, SqlEngineFamily.java, TypedRowFilter.java

## OntologyShapeRules.java
- 이 파일을 씀 (4): service:jdbi3/ OntologyShapeRepository.java; service:ontology/ NativeOntologyChanges.java, OntologyStructureValidator.java; service:resources/ontology/ OntologyShapeResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:ontology/ OntologyReleaseManifest.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/data/ ontologyShape.json; schema:type/ ontologyProfileViolation.json, ontologyShapeConstraint.json

## OntologyShapeValueRules.java
- 이 파일을 씀 (1): service:ontology/ OntologyShapeCheckCompiler.java
- 이 파일이 씀 (11): service:exception/ BadRequestException.java; service:ontology/ OntologyCheckGates.java, OntologyCheckProbe.java, OntologyHeldDatatypes.java, OntologyPartOutcome.java, OntologyPortablePattern.java, OntologySettled.java, OntologyShapeCheckFacts.java, OntologyRecordMapping.java; service:ontology/sql/ TypedValue.java, TypedValues.java
- 쓰는 스키마 (5): schema:api/data/ ontologyShapeChecks.json; schema:api/services/ createDatabaseService.json; schema:entity/data/ table.json; schema:type/ ontologyExpression.json, ontologyShapeConstraint.json

## OntologyStatementMasks.java
- 이 파일을 씀 (3): service:ontology/ OntologyConceptSqlGenerator.java, OntologyStatementProjection.java, OntologyStatementService.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyRecordMapping.java
- 쓰는 스키마 (1): schema:api/data/ ontologyStatementPlan.json

## OntologyStatementProjection.java
- 이 파일을 씀 (1): service:ontology/ OntologyConceptSqlGenerator.java
- 이 파일이 씀 (3): service:ontology/ OntologyRecordMapping.java, OntologyStatementMasks.java; service:ontology/sql/ TypedStatement.java
- 쓰는 스키마 (1): schema:api/data/ ontologyStatementPlan.json

## OntologyStatementService.java
- 이 파일을 씀 (2): service:ontology/ OntologyTableMappings.java; service:resources/ontology/ OntologyConceptResource.java
- 이 파일이 씀 (24): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java; service:ontology/ OntologyBindingAccess.java, OntologyCheckProposals.java, OntologyConceptBindingService.java, OntologyConceptSqlGenerator.java, OntologyMappingReader.java, OntologyRecordMapping.java, OntologyRelationPath.java, OntologyShapeCheckAnswer.java, OntologyShapeCheckReader.java, OntologyStatementMasks.java, OntologyVersion.java; service:ontology/sql/ FinishedStatement.java, SqlEngineFamily.java; service:security/ Authorizer.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (12): schema:api/data/ ontologyAggregateStatementRequest.json, ontologyExpandStatementRequest.json, ontologyFindStatementRequest.json, ontologyOpenStatementRequest.json, ontologyShapeChecks.json, ontologyStatementPlan.json; schema:entity/data/ ontologyConcept.json, ontologyProperty.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, ontologyConceptBindings.json, ontologyReleaseMember.json

## OntologyStructureValidator.java
- 이 파일을 씀 (8): service:jdbi3/ OntologyConceptRepository.java, OntologyWorkingModel.java; service:ontology/ OntologyReleaseActivation.java, OntologyReleaseCapture.java, OntologyReleaseStructure.java, OntologyReleaseValidationService.java; service:rdf/ NativeOntologyRdfImporter.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ OntologyValidationException.java; service:ontology/ OntologyClassHierarchy.java, OntologyDisjointnessClashes.java, OntologyPropertyHierarchy.java, OntologyReferences.java, OntologyReleaseReader.java, OntologyShapeRules.java, OwlProfileGuard.java; service:rdf/ OwlEntityDeclarations.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java
- 쓰는 스키마 (13): schema:api/data/ ontologyConceptDeleteImpact.json, ontologyProfileReport.json, ontologyReleaseStructureReport.json; schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, ontologyRelease.json, ontologyShape.json; schema:type/ entityReference.json, ontologyProfileViolation.json, ontologyReference.json, ontologyReleaseMember.json

## OntologyTableBindingChecks.java
- 이 파일을 씀 (4): service:ontology/ OntologyBoundTables.java, OntologyCheckGates.java, OntologyConceptBindingService.java, OntologyRecordMapping.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:jdbi3/ OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java; service:ontology/ OntologyBindingAccess.java, OntologyBindingRules.java, OntologyConceptBindingService.java; service:ontology/sql/ TypedRowFilter.java, TypedValues.java
- 쓰는 스키마 (4): schema:entity/data/ ontologyConcept.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ ontologyConceptBindings.json

## OntologyTableMapping.java
- 이 파일을 씀 (2): service:ontology/ OntologyTableMappingRules.java, OntologyTableMappings.java
- 이 파일이 씀 (1): service:ontology/sql/ TypedRowFilter.java
- 쓰는 스키마 (3): schema:api/data/ ontologyStatementPlan.json; schema:entity/data/ table.json; schema:type/ ontologyConceptBindings.json

## OntologyTableMappingRules.java
- 이 파일을 씀 (1): service:ontology/ OntologyTableMappings.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:jdbi3/ OntologyConceptBindingDAO.java; service:ontology/ OntologyBindingRules.java, OntologyClassHierarchy.java, OntologyTableMapping.java; service:ontology/sql/ TypedValues.java
- 쓰는 스키마 (5): schema:api/data/ ontologyStatementPlan.json; schema:entity/data/ ontologyConcept.json, ontologyProperty.json, table.json; schema:type/ ontologyConceptBindings.json

## OntologyTableMappings.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java; service:ontology/ OntologyBindingAccess.java, OntologyConceptBindingService.java, OntologyMappingReader.java, OntologyRecordMapping.java, OntologyStatementService.java, OntologyTableMapping.java, OntologyTableMappingRules.java, OntologyVersion.java; service:security/ Authorizer.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (7): schema:api/data/ ontologyStatementPlan.json; schema:entity/data/ ontology.json, ontologyConcept.json, ontologyProperty.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, ontologyConceptBindings.json

## OntologyUnpublishedChanges.java
- 이 파일을 씀 (1): service:ontology/ OntologyPublicationStatusResolver.java
- 이 파일이 씀 (8): service:jdbi3/ CollectionDAO.java, EntityDAO.java, OntologyReleaseDAO.java; service:ontology/ OntologyDefinitionStatusResolver.java, OntologyReleaseComparison.java, OntologyReleaseMemberQuery.java, OntologyReleaseReader.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (2): schema:type/ include.json, ontologyReleaseMember.json

## OntologyVersion.java
- 이 파일을 씀 (4): service:ontology/ OntologyCheckReconciler.java, OntologyShapeCheckReader.java, OntologyStatementService.java, OntologyTableMappings.java
- 이 파일이 씀 (12): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, EntityDAO.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java; service:ontology/ OntologyBindingAccess.java, OntologyClassHierarchy.java, OntologyConceptBindingService.java, OntologyRecordMapping.java, OntologyReleaseReader.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (9): schema:api/data/ ontologyStatementPlan.json; schema:entity/data/ ontologyConcept.json, ontologyProperty.json, ontologyRelease.json, ontologyShape.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, ontologyReleaseMember.json, ontologyState.json

## OntologyWorkingSnapshot.java
- 이 파일을 씀 (9): service:ontology/ OntologyChangeApplicationService.java, OntologyDraftQuery.java, OntologyPackInstallJobHandler.java, OntologyPackInstallations.java, OntologyPackSampler.java, OntologyReleaseCapture.java, OntologyReleaseComparison.java; service:rdf/ NativeOntologyRdfImporter.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (13): service:/ Entity.java; service:exception/ BadRequestException.java, PreconditionFailedException.java; service:jdbi3/ ListFilter.java, OntologyEntityRepository.java, OntologyRepository.java, OntologyStateDAO.java, EntityRepository.java; service:ontology/ OntologyReleaseContent.java, OntologyReleaseManifest.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (4): schema:entity/data/ ontology.json; schema:type/ include.json, ontologyReleaseMember.json, ontologyState.json

## OntologyWriteClosureLimits.java
- 이 파일을 씀 (4): service:jdbi3/ OntologyConceptBindingStore.java, OntologyConceptRepository.java, OntologyPropertyRepository.java, OntologyWorkingModel.java

## OpenMetadataOntologyAiCatalog.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyAiResource.java
- 이 파일이 씀 (5): service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, RelationshipTypeRepository.java, EntityRepository.java; service:ontology/ OntologyAiCatalog.java
- 쓰는 스키마 (4): schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json; schema:type/ include.json

## OwlDatatypeSupport.java
- 이 파일을 씀 (7): service:glossary/ GlossaryTermPropertyValues.java; service:ontology/ OntologyClassHierarchy.java, OntologyColumnTypeFit.java, OntologyPropertyRules.java, OwlProfileGuard.java; service:rdf/ NativeOntologyRdfReader.java, OwlEntityDeclarations.java
- 쓰는 스키마 (1): schema:type/ ontologyExpression.json

## OwlProfileGuard.java
- 이 파일을 씀 (4): service:jdbi3/ OntologyAxiomRepository.java; service:ontology/ NativeOntologyCsvReader.java, OntologyPropertyHierarchy.java, OntologyStructureValidator.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyExpressionShape.java, OwlDatatypeSupport.java; service:rdf/ OwlEntityDeclarations.java, OwlSyntaxDocumentReader.java
- 쓰는 스키마 (6): schema:api/data/ ontologyProfileReport.json; schema:entity/data/ ontologyAxiom.json, ontologyProperty.json, relationshipType.json; schema:type/ ontologyExpression.json, ontologyProfileViolation.json

## RdfBlankNodeCanonicalizer.java
- 이 파일을 씀 (3): service:ontology/ OntologyAnnexService.java; service:rdf/ GlossaryRdfImporter.java, RdfEntityDiffService.java

## RelationshipTypeGraphValidator.java
- 이 파일을 씀 (1): service:jdbi3/ RelationshipTypeRepository.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (2): schema:entity/data/ relationshipType.json; schema:type/ entityReference.json

## RelationshipTypeIds.java
- 이 파일을 씀 (4): service:jdbi3/ CoreRelationshipDAOs.java; service:ontology/ LegacyRelationshipTypeMapper.java; service:rdf/ GlossaryRdfImporter.java; service:resources/ontology/ RelationshipTypeSeedLoader.java
- 이 파일이 씀 (1): service:/ Entity.java

## RelationshipTypeReferenceNames.java
- 이 파일을 씀 (4): service:jdbi3/ RelationshipTypeReferenceGuard.java, RelationshipTypeRepository.java; service:ontology/ LegacyRelationshipTypeMapper.java, RelationshipTypeResolver.java
- 이 파일이 씀 (3): service:/ Entity.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ relationshipType.json; schema:type/ entityReference.json

## RelationshipTypeReferences.java
- 이 파일을 씀 (2): service:jdbi3/ RelationshipTypeReferenceGuard.java; service:rdf/ GlossaryRdfImporter.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ relationshipType.json; schema:type/ entityReference.json

## RelationshipTypeResolver.java
- 이 파일을 씀 (10): service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, RelationshipTypeRepository.java; service:ontology/ OntologyBulkServiceFactory.java, OntologyPatternInstantiationService.java, OntologyRelationshipRetypePlanner.java; service:rdf/ GlossaryOntologyExporter.java, GlossaryRdfImporter.java, RdfRepository.java; service:resources/ontology/ OntologyPatternResource.java
- 이 파일이 씀 (8): service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, EntityDAO.java, RdfInfraDAOs.java; service:ontology/ RelationshipTypeReferenceNames.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/data/ relationshipType.json; schema:type/ entityReference.json, include.json

## RelationshipTypeValidator.java
- 이 파일을 씀 (1): service:jdbi3/ RelationshipTypeRepository.java
- 쓰는 스키마 (2): schema:entity/data/ relationshipType.json; schema:type/ entityReference.json

## RepositoryOntologyBulkTermCatalog.java
- 이 파일을 씀 (1): service:ontology/ OntologyBulkServiceFactory.java
- 이 파일이 씀 (5): service:jdbi3/ GlossaryTermRepository.java, ListFilter.java, EntityRepository.java; service:ontology/ OntologyBulkTermCatalog.java; service:util/ EntityUtil.java
- 쓰는 스키마 (3): schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ include.json

## TableProfileFacts.java
- 이 파일을 씀 (1): service:ontology/ NativeOntologyDataGraphService.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## TermRelationMutator.java
- 이 파일을 씀 (1): service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java, EntityNotFoundException.java
- 쓰는 스키마 (3): schema:api/data/ updateTermRelation.json; schema:entity/data/ glossaryTerm.json; schema:type/ termRelation.json
