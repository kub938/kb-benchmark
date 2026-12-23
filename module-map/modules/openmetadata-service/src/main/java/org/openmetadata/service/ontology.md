# openmetadata-service/src/main/java/org/openmetadata/service/ontology

온톨로지 기능 서비스. 네이티브 온톨로지 CSV 와 RDF 읽기, 쓰기, 변경 집합 적용, 개념 바인딩, 릴리스, 대량 편집, 팩 설치, AI 제안 서비스와 관계 유형 검증을 담는다.

## LegacyRelationshipTypeMapper.java
- 이 파일을 씀 (3): service:migration/utils/v210/ OntologyMigration.java; service:ontology/ LegacyRelationshipTypeSynchronizer.java; service:resources/system/ SystemResource.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ RelationshipTypeIds.java, RelationshipTypeReferenceNames.java
- 쓰는 스키마 (6): schema:configuration/ glossaryTermRelationSettings.json; schema:entity/data/ relationshipType.json; schema:type/ basic.json, entityReference.json, semanticReference.json, status.json

## LegacyRelationshipTypeSynchronizer.java
- 이 파일을 씀 (1): service:resources/system/ SystemResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ RelationshipTypeRepository.java, EntityRepository.java; service:ontology/ LegacyRelationshipTypeMapper.java
- 쓰는 스키마 (3): schema:configuration/ glossaryTermRelationSettings.json; schema:entity/data/ relationshipType.json; schema:type/ include.json

## LlmOntologyAiCompletionGateway.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyAiResource.java
- 이 파일이 씀 (3): service:llm/ LLMCompletionClient.java; service:ontology/ OntologyAiCompletionGateway.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## NativeOntologyChangeExecutor.java
- 이 파일을 씀 (2): service:ontology/ OntologyChangeApplicationService.java, OntologyChangeOperationExecutor.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ OntologyEntityRepository.java, OntologyRepository.java, EntityRepository.java; service:ontology/ NativeOntologyChanges.java, OntologyChangeOperationExecutor.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/data/ ontologyAxiom.json, ontologyChangeSet.json, ontologyConcept.json, ontologyProperty.json; schema:type/ entityRelationship.json, include.json, ontologyChangeOperation.json

## NativeOntologyChanges.java
- 이 파일을 씀 (5): service:ontology/ NativeOntologyChangeExecutor.java, OntologyChangePreflight.java, OntologyChangeSetValidator.java, OntologyPackInstallations.java; service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:ontology/ OntologyChangePreflight.java, OntologyChangeSetValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyChangeSet.json; schema:type/ ontologyChangeOperation.json

## NativeOntologyCsvCells.java
- 이 파일을 씀 (2): service:ontology/ NativeOntologyCsvReader.java, NativeOntologyCsvWriter.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:ontology/ NativeOntologyCsvCodec.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ conceptMapping.json, ontologyExpression.json

## NativeOntologyCsvCodec.java
- 이 파일을 씀 (6): service:ontology/ NativeOntologyCsvCells.java, NativeOntologyCsvReader.java, NativeOntologyCsvWriter.java, OntologyFormatDetector.java; service:rdf/ NativeOntologyRdfImporter.java, OntologyReleaseExporter.java
- 이 파일이 씀 (3): service:ontology/ NativeOntologyCsvReader.java, NativeOntologyCsvWriter.java, NativeOntologyDocument.java

## NativeOntologyCsvReader.java
- 이 파일을 씀 (2): service:ontology/ NativeOntologyCsvCodec.java, NativeOntologyCsvWriter.java
- 이 파일이 씀 (7): service:exception/ BadRequestException.java; service:ontology/ NativeOntologyCsvCells.java, NativeOntologyCsvCodec.java, NativeOntologyDocument.java, OwlProfileGuard.java; service:rdf/ OwlEntityDeclarations.java, SafeRdfModelParser.java
- 쓰는 스키마 (7): schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, relationshipType.json; schema:type/ conceptMapping.json, ontologyConceptType.json, ontologyExpression.json

## NativeOntologyCsvWriter.java
- 이 파일을 씀 (1): service:ontology/ NativeOntologyCsvCodec.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ NativeOntologyCsvCells.java, NativeOntologyCsvCodec.java, NativeOntologyCsvReader.java, NativeOntologyDocument.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java
- 쓰는 스키마 (5): schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, relationshipType.json; schema:type/ ontologyExpression.json

## NativeOntologyDataGraphPager.java
- 이 파일을 씀 (2): service:ontology/ NativeOntologyTopologyCursorCodec.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (14): service:/ Entity.java; service:exception/ BadRequestException.java, PreconditionFailedException.java; service:jdbi3/ CollectionDAO.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java, OntologyDAO.java, OntologyReferenceDAO.java; service:ontology/ NativeOntologyDataGraphService.java, NativeOntologyPrefixLineage.java, NativeOntologyTopologyCursorCodec.java, OntologyConceptBindingService.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/data/ nativeOntologyDataGraphPage.json, nativeOntologyDataGraphPageRequest.json; schema:entity/data/ ontologyAxiom.json, ontologyConcept.json; schema:type/ entityReference.json

## NativeOntologyDataGraphService.java
- 이 파일을 씀 (3): service:ontology/ NativeOntologyDataGraphPager.java, NativeOntologyPrefixLineage.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ CollectionDAO.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java, OntologyConceptRepository.java, OntologyReferenceDAO.java; service:ontology/ OntologyConceptBindingService.java; service:security/ Authorizer.java, DefaultAuthorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ SubjectContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (11): schema:api/data/ nativeOntologyAssetCluster.json, nativeOntologyDataGraph.json; schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json; schema:type/ entityLineage.json, entityReference.json, entityRelationship.json, include.json, ontologyExpression.json, paging.json

## NativeOntologyDocument.java
- 이 파일을 씀 (8): service:jdbi3/ OntologyWorkingModel.java; service:ontology/ NativeOntologyCsvCodec.java, NativeOntologyCsvReader.java, NativeOntologyCsvWriter.java, OntologyPackModels.java; service:rdf/ NativeOntologyRdfImporter.java, NativeOntologyRdfReader.java, OntologyReleaseExporter.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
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

## OntologyBindingGraphLinks.java
- 이 파일을 씀 (1): service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (6): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:ontology/ OntologyConceptBindingService.java; service:rdf/ RdfGraphService.java; service:security/ AuthorizationException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, ontologyConceptBindings.json

## OntologyBindingRules.java
- 이 파일을 씀 (4): service:ontology/ OntologyConceptBindingService.java, OntologyConceptQueryService.java; service:rdf/translator/ RdfConceptBindingMapper.java; service:search/ OntologyTermSearch.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:util/ ChildFieldResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ FieldInterface.java
- 쓰는 스키마 (4): schema:entity/data/ ontologyConcept.json, ontologyProperty.json, table.json; schema:type/ ontologyConceptBindings.json

## OntologyBoundAssetLinks.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyReleaseResource.java
- 이 파일이 씀 (5): service:exception/ BadRequestException.java, EntityNotFoundException.java; service:ontology/ OntologyConceptBindingService.java; service:rdf/ BoundAssetLinks.java; service:security/ AuthorizationException.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyConcept.json; schema:type/ ontologyConceptBindingsResponse.json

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
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jobs/ BackgroundJobTypes.java, JobDAO.java; service:ontology/ OntologyBulkExecutionService.java, OntologyBulkJobCancelledException.java, OntologyBulkJobHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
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
- 이 파일을 씀 (3): service:ontology/ OntologyPackInstallJobHandler.java, OntologyPackSliceApplier.java; service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, OntologyAxiomRepository.java, OntologyChangeSetRepository.java, OntologyConceptRepository.java, OntologyPropertyRepository.java, OntologyRepository.java; service:ontology/ NativeOntologyChangeExecutor.java, OntologyChangeEventPublisher.java, OntologyChangeOperationExecutor.java, OntologyChangePreflight.java, OntologyPackCatalog.java, OntologyPackInstallJobManager.java, OntologyPackInstallations.java, OntologyWorkingSnapshot.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (7): schema:entity/data/ ontologyChangeSet.json, ontologyConcept.json; schema:type/ changeEventType.json, entityReference.json, include.json, ontologyChangeApplicationResult.json, ontologyChangeOperation.json

## OntologyChangeEventPublisher.java
- 이 파일을 씀 (3): service:jdbi3/ RelationshipTypeRepository.java; service:ontology/ OntologyChangeApplicationService.java; service:rdf/ GlossaryRdfImporter.java
- 이 파일이 씀 (3): service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, changeEventType.json

## OntologyChangeOperationExecutor.java
- 이 파일을 씀 (2): service:ontology/ NativeOntologyChangeExecutor.java, OntologyChangeApplicationService.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, EntityRepository.java; service:ontology/ NativeOntologyChangeExecutor.java; service:security/ ImpersonationContext.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:entity/data/ glossary.json, glossaryTerm.json, ontologyChangeSet.json; schema:type/ conceptMapping.json, entityReference.json, include.json, ontologyChangeOperation.json, ontologyRelationship.json, termRelation.json

## OntologyChangePreflight.java
- 이 파일을 씀 (2): service:ontology/ NativeOntologyChanges.java, OntologyChangeApplicationService.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:ontology/ NativeOntologyChanges.java, OntologyClassHierarchy.java; service:rdf/ OwlEntityDeclarations.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (8): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/data/ glossaryTerm.json, ontologyChangeSet.json, ontologyProperty.json; schema:type/ entityReference.json, ontologyChangeOperation.json, ontologyRelationship.json

## OntologyChangeSetValidator.java
- 이 파일을 씀 (3): service:jdbi3/ OntologyChangeSetRepository.java; service:ontology/ NativeOntologyChanges.java; service:resources/ontology/ OntologyChangeSetResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ NativeOntologyChanges.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyChangeSet.json; schema:type/ ontologyChangeOperation.json

## OntologyClassHierarchy.java
- 이 파일을 씀 (11): service:jdbi3/ OntologyConceptBindingStore.java, OntologyConceptRepository.java, OntologyWorkingModel.java; service:ontology/ OntologyChangePreflight.java, OntologyConceptChanges.java, OntologyDisjointnessClashes.java, OntologyPropertyHierarchy.java, OntologyReferences.java, OntologyReleaseValidationService.java, OntologyStructureValidator.java; service:rdf/ OntologySkosProjection.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OwlDatatypeSupport.java; service:rdf/ OwlEntityDeclarations.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (7): schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json; schema:type/ conceptMapping.json, ontologyConceptType.json, ontologyExpression.json, ontologyProfileViolation.json

## OntologyConceptBindingService.java
- 이 파일을 씀 (11): service:ontology/ NativeOntologyDataGraphPager.java, NativeOntologyDataGraphService.java, NativeOntologyPrefixLineage.java, OntologyBindingGraphLinks.java, OntologyBoundAssetLinks.java, OntologyConceptQueryService.java, OntologyReleaseValidationService.java; service:resources/ontology/ OntologyConceptResource.java, OntologyReleaseResource.java, OntologyResource.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java; service:ontology/ OntologyBindingRules.java; service:rdf/ RdfUpdater.java; service:search/ OntologyTermSearch.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ BulkFieldHydrator.java, OperationContext.java, ResourceContext.java; service:util/ EntityUtil.java, FreshReadScope.java, FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (10): schema:api/data/ updateOntologyConceptBinding.json; schema:entity/data/ ontologyConcept.json, ontologyProperty.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, include.json, ontologyAssetConceptLinks.json, ontologyConceptBindings.json, ontologyConceptBindingsResponse.json

## OntologyConceptChanges.java
- 이 파일을 씀 (1): service:ontology/ OntologyReleaseComparison.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyClassHierarchy.java, OntologyReleaseComparison.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (6): schema:api/data/ ontologyReleaseDiff.json, ontologyWorkingDiff.json; schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json; schema:type/ ontologyReleaseMember.json

## OntologyConceptQueryService.java
- 이 파일을 씀 (2): service:ontology/ OntologyConceptSqlGenerator.java; service:resources/ontology/ OntologyConceptResource.java
- 이 파일이 씀 (19): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java, TableRepository.java; service:ontology/ OntologyBindingRules.java, OntologyConceptBindingService.java, OntologyConceptSqlGenerator.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ BulkFieldHydrator.java, OperationContext.java, ResourceContext.java; service:util/ EntityUtil.java, FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (7): schema:api/data/ ontologyConceptQuery.json; schema:entity/data/ ontologyConcept.json, ontologyProperty.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ include.json, ontologyConceptBindings.json

## OntologyConceptSqlGenerator.java
- 이 파일을 씀 (1): service:ontology/ OntologyConceptQueryService.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:ontology/ OntologyConceptQueryService.java, OntologySqlReservedWords.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (2): schema:api/data/ ontologyConceptQuery.json; schema:entity/data/ table.json

## OntologyDecisionNotice.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyReleaseRepository.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ActivityStreamRepository.java
- 쓰는 스키마 (5): schema:entity/activity/ activityEvent.json; schema:entity/data/ ontologyRelease.json; schema:entity/tasks/ task.json; schema:type/ entityReference.json, include.json

## OntologyDefinitionStatusResolver.java
- 이 파일을 씀 (2): service:jdbi3/ OntologyConceptRepository.java; service:ontology/ OntologyUnpublishedChanges.java
- 이 파일이 씀 (8): service:jdbi3/ CollectionDAO.java, OntologyReleaseDAO.java; service:ontology/ OntologyReleaseComparison.java, OntologyReleaseMemberQuery.java, OntologyReleaseReader.java, OntologyReleaseRoles.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java
- 쓰는 스키마 (3): schema:entity/data/ ontologyRelease.json; schema:type/ ontologyDefinitionStatus.json, ontologyReleaseMember.json

## OntologyDisjointnessClashes.java
- 이 파일을 씀 (2): service:ontology/ OntologyStructureValidator.java; service:rdf/ NativeOntologyRdfImporter.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyClassHierarchy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (3): schema:entity/data/ ontologyAxiom.json, ontologyConcept.json; schema:type/ ontologyExpression.json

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

## OntologyImpactService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyImpactResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ GlossaryTermRepository.java, EntityRepository.java; service:security/jwt/ InternalActionTokenSigner.java; service:util/ FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (11): schema:api/data/ deleteOntologyResource.json, ontologyDeleteResult.json, ontologyImpactReport.json; schema:api/tests/ moveGlossaryTermRequest.json; schema:entity/data/ glossaryTerm.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ conceptMapping.json, entityReference.json, entityRelationship.json, include.json, termRelation.json

## OntologyIriMinter.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyEntityRepository.java

## OntologyJson.java
- 이 파일을 씀 (4): service:jdbi3/ OntologyReleaseDAO.java; service:ontology/ OntologyPackSlicePlan.java, OntologyReleaseManifest.java, OntologyReview.java
- 이 파일이 씀 (2): openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## OntologyLayerValidator.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyRepository.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:type/ ontologyConfiguration.json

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
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jobs/ JobDAO.java; service:ontology/ OntologyPackCatalog.java, OntologyPackInstallCancelledException.java, OntologyPackInstallJobHandler.java, OntologyPackInstallations.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:api/data/ ontologyPackInstallJob.json, ontologyPackInstallJobArguments.json, ontologyPackInstallPlan.json, ontologyPackManifest.json; schema:jobs/ backgroundJob.json; schema:type/ ontologyPackModule.json, ontologyPackSource.json

## OntologyPackInstallations.java
- 이 파일을 씀 (8): service:jdbi3/ OntologyChangeSetRepository.java, OntologyRepository.java; service:ontology/ OntologyChangeApplicationService.java, OntologyPackInstallJobHandler.java, OntologyPackInstallJobManager.java, OntologyPackSlicePlan.java; service:resources/ontology/ OntologyPackResource.java, OntologyResource.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java, PreconditionFailedException.java; service:ontology/ NativeOntologyChanges.java, OntologyPackCatalog.java, OntologyPackContentLoader.java, OntologyPackSlicePlan.java, OntologyWorkingSnapshot.java; service:rdf/ NativeOntologyRdfImporter.java, RdfSerializationFormat.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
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

## OntologyPropertyHierarchy.java
- 이 파일을 씀 (1): service:ontology/ OntologyStructureValidator.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyClassHierarchy.java, OwlProfileGuard.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyProperty.json, relationshipType.json

## OntologyPropertyRules.java
- 이 파일을 씀 (4): service:jdbi3/ OntologyEntityRepository.java, OntologyPropertyRepository.java; service:rdf/ NativeOntologyRdfImporter.java, NativeOntologyRdfReader.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OwlDatatypeSupport.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/data/ ontologyProperty.json, relationshipType.json; schema:type/ ontologyExpression.json

## OntologyPublicationStatusResolver.java
- 이 파일을 씀 (1): service:jdbi3/ OntologyRepository.java
- 이 파일이 씀 (4): service:jdbi3/ CollectionDAO.java, EntityDAO.java; service:ontology/ OntologyReleaseRoles.java, OntologyUnpublishedChanges.java
- 쓰는 스키마 (4): schema:entity/data/ ontology.json, ontologyRelease.json; schema:type/ ontologyPublicationStatus.json, status.json

## OntologyReferences.java
- 이 파일을 씀 (3): service:jdbi3/ OntologyReferenceIndex.java, OntologyWorkingModel.java; service:ontology/ OntologyStructureValidator.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:ontology/ OntologyClassHierarchy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java
- 쓰는 스키마 (6): schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json; schema:type/ ontologyExpression.json, ontologyReference.json

## OntologyRelationshipRetypePlanner.java
- 이 파일을 씀 (2): service:ontology/ OntologyBulkPlanner.java, OntologyBulkServiceFactory.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyBulkPlan.java, OntologyBulkPlanningErrors.java, RelationshipTypeResolver.java
- 쓰는 스키마 (7): schema:api/data/ ontologyBulkRequest.json, ontologyBulkResultArtifact.json; schema:entity/data/ glossaryTerm.json, relationshipType.json; schema:type/ ontologyChangeOperation.json, ontologyRelationship.json, termRelation.json

## OntologyReleaseActivation.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (14): service:/ Entity.java; service:exception/ BadRequestException.java; service:jdbi3/ CollectionDAO.java, OntologyReleaseRepository.java, OntologyRepository.java, EntityRepository.java; service:ontology/ OntologyReleasePublication.java, OntologyReleaseReader.java, OntologyStructureValidator.java; service:rdf/ OntologyActiveGraph.java; service:search/ OntologyTermSearch.java; service:util/ FreshReadScope.java, PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (6): schema:api/data/ activateOntologyRelease.json; schema:entity/data/ ontologyRelease.json; schema:type/ include.json, ontologyReleaseEvent.json, ontologyState.json, status.json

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
- 이 파일이 씀 (2): openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json

## OntologyReleaseHistory.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (5): service:exception/ BadRequestException.java; service:jdbi3/ OntologyReleaseDAO.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (1): schema:entity/data/ ontologyRelease.json

## OntologyReleaseManifest.java
- 이 파일을 씀 (7): service:jdbi3/ OntologyWorkingModel.java; service:ontology/ OntologyDraftQuery.java, OntologyReleaseCapture.java, OntologyReleaseReader.java, OntologyWorkingSnapshot.java; service:rdf/ OntologyReleaseProjection.java, OntologySkosProjection.java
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
- 이 파일을 씀 (18): service:jdbi3/ OntologyWorkingModel.java; service:ontology/ OntologyDefinitionStatusResolver.java, OntologyReleaseActivation.java, OntologyReleaseCapture.java, OntologyReleaseComparison.java, OntologyReleaseQuery.java, OntologyReleaseStructure.java, OntologyReleaseValidationService.java, OntologyStructureValidator.java, OntologyUnpublishedChanges.java; service:rdf/ NativeOntologyValidation.java, OntologyActiveGraph.java, OntologyReleaseExporter.java, OntologyReleaseProjection.java, OntologySkosProjection.java; service:rdf/translator/ DatabaseConceptBindingLookup.java; service:resources/ontology/ OntologyReleaseResource.java; service:search/ OntologyTermSearch.java
- 이 파일이 씀 (5): service:exception/ BadRequestException.java; service:jdbi3/ CollectionDAO.java; service:ontology/ OntologyReleaseManifest.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, ontologyRelease.json; schema:type/ ontologyReleaseMember.json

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

## OntologySqlReservedWords.java
- 이 파일을 씀 (1): service:ontology/ OntologyConceptSqlGenerator.java

## OntologyStructureValidator.java
- 이 파일을 씀 (8): service:jdbi3/ OntologyConceptRepository.java, OntologyWorkingModel.java; service:ontology/ OntologyReleaseActivation.java, OntologyReleaseCapture.java, OntologyReleaseStructure.java, OntologyReleaseValidationService.java; service:rdf/ NativeOntologyRdfImporter.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ OntologyValidationException.java; service:ontology/ OntologyClassHierarchy.java, OntologyDisjointnessClashes.java, OntologyPropertyHierarchy.java, OntologyReferences.java, OntologyReleaseReader.java, OwlProfileGuard.java; service:rdf/ OwlEntityDeclarations.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java
- 쓰는 스키마 (12): schema:api/data/ ontologyConceptDeleteImpact.json, ontologyProfileReport.json, ontologyReleaseStructureReport.json; schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, ontologyRelease.json; schema:type/ entityReference.json, ontologyProfileViolation.json, ontologyReference.json, ontologyReleaseMember.json

## OntologyUnpublishedChanges.java
- 이 파일을 씀 (1): service:ontology/ OntologyPublicationStatusResolver.java
- 이 파일이 씀 (8): service:jdbi3/ CollectionDAO.java, EntityDAO.java, OntologyReleaseDAO.java; service:ontology/ OntologyDefinitionStatusResolver.java, OntologyReleaseComparison.java, OntologyReleaseMemberQuery.java, OntologyReleaseReader.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (2): schema:type/ include.json, ontologyReleaseMember.json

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
- 이 파일을 씀 (5): service:ontology/ OntologyClassHierarchy.java, OntologyPropertyRules.java, OwlProfileGuard.java; service:rdf/ NativeOntologyRdfReader.java, OwlEntityDeclarations.java
- 쓰는 스키마 (1): schema:type/ ontologyExpression.json

## OwlProfileGuard.java
- 이 파일을 씀 (4): service:jdbi3/ OntologyAxiomRepository.java; service:ontology/ NativeOntologyCsvReader.java, OntologyPropertyHierarchy.java, OntologyStructureValidator.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OntologyExpressionShape.java, OwlDatatypeSupport.java; service:rdf/ OwlEntityDeclarations.java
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

## TermRelationMutator.java
- 이 파일을 씀 (1): service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java, EntityNotFoundException.java
- 쓰는 스키마 (3): schema:api/data/ updateTermRelation.json; schema:entity/data/ glossaryTerm.json; schema:type/ termRelation.json
