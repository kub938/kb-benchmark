# openmetadata-service/src/main/java/org/openmetadata/service/rdf

RDF 와 온톨로지 변환 및 SPARQL 계층. GlossaryOntologyExporter, GlossaryOntologyModelBuilder, RelationshipTypeRdfWriter, OwlEntityDeclarations 가 용어집과 관계 타입을 OWL 로 내보내고, RdfRepository 와 RdfSparqlService 가 SPARQL 질의를 실행한다.

## AssertedGraphTrackingRdfStorage.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java
- 이 파일이 씀 (6): service:rdf/ AssertedOnlyQueries.java, RdfWriteMode.java; service:rdf/storage/ ForwardingRdfStorage.java, RdfEntityWriteResult.java, RdfEntityWriteStrategy.java, RdfStorageInterface.java

## AssertedOnlyQueries.java
- 이 파일을 씀 (2): service:rdf/ AssertedGraphTrackingRdfStorage.java, RdfRepository.java
- 이 파일이 씀 (1): service:rdf/storage/ ChunkedGraphReplace.java

## BoundAssetLinks.java
- 이 파일을 씀 (2): service:ontology/ OntologyBoundAssetLinks.java; service:rdf/ OntologyReleaseExporter.java
- 쓰는 스키마 (1): schema:entity/data/ ontologyConcept.json

## DatabaseRdfQualityEvidenceSource.java
- 이 파일을 씀 (1): service:rdf/ RdfQualityEvidence.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityDAO.java, EntityProfileRepository.java, TimeSeriesDAOs.java; service:rdf/ RdfQualityEvidenceSource.java; service:util/ EntityUtil.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/data/ table.json; schema:tests/ basic.json, testCaseResolutionStatus.json; schema:type/ entityProfile.json, include.json, tagLabel.json

## GlossaryOntologyExporter.java
- 이 파일을 씀 (4): service:rdf/ GlossaryRdfImporter.java, OntologySparqlQueryService.java, RdfRepository.java; service:resources/glossary/ GlossaryResource.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java, GlossaryRepository.java, ListFilter.java, RdfInfraDAOs.java; service:ontology/ RelationshipTypeResolver.java; service:rdf/ GlossaryOntologyModelBuilder.java, GlossaryOntologySource.java, GlossaryTermClassIri.java, RdfGraphSerializer.java, RdfSerializationFormat.java
- 쓰는 스키마 (4): schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ include.json, termRelation.json

## GlossaryOntologyModelBuilder.java
- 설명: 용어집 모델 빌더. 용어 계층, 매핑, 용어 관계를 쓰고 addRelationshipTypes 에서 isRelevant(사용된 타입이거나 domain/range 에 용어 IRI 가 있는 타입)를 통과한 관계 타입에 RelationshipTypeRdfWriter.write 를 호출한다. GlossaryOntologyExporter 가 build 를 부른다.
- 이 파일을 씀 (2): service:rdf/ GlossaryOntologyExporter.java, GlossaryTermProjection.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ GlossaryOntologySource.java, GlossaryTermProjection.java, OntologyRdfVocabulary.java, OwlEntityDeclarations.java, RelationshipTypeRdfWriter.java
- 쓰는 스키마 (6): schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json; schema:type/ conceptMapping.json, entityReference.json, termRelation.json

## GlossaryOntologySource.java
- 이 파일을 씀 (2): service:rdf/ GlossaryOntologyExporter.java, GlossaryOntologyModelBuilder.java
- 쓰는 스키마 (3): schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json

## GlossaryRdfImporter.java
- 이 파일을 씀 (2): service:ontology/ OntologyPackInstaller.java; service:resources/glossary/ GlossaryResource.java
- 이 파일이 씀 (26): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java, PreconditionFailedException.java; service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, RelationshipTypeRepository.java, TypeRepository.java, EntityRepository.java; service:monitoring/ OntologyMetrics.java; service:ontology/ OntologyAnnexService.java, OntologyChangeEventPublisher.java, RdfBlankNodeCanonicalizer.java, RelationshipTypeIds.java, RelationshipTypeReferences.java, RelationshipTypeResolver.java; service:rdf/ GlossaryOntologyExporter.java, RdfRepository.java, RdfShaclReportMapper.java, RdfShaclValidator.java, SafeJsonLdModelParser.java, SoftDeletedRelationTypes.java; service:util/ FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (17): schema:api/configuration/ rdfConfiguration.json; schema:api/data/ ontologyImportResult.json; schema:entity/ type.json; schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json; schema:type/ basic.json, changeEventType.json, conceptMapping.json, customProperty.json, entityReference.json, include.json, ontologyAnnexRevision.json, rdfValidationReport.json, semanticReference.json, status.json, termRelation.json

## GlossaryTermClassIri.java
- 이 파일을 씀 (2): service:rdf/ GlossaryOntologyExporter.java, GlossaryTermProjection.java
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## GlossaryTermProjection.java
- 이 파일을 씀 (1): service:rdf/ GlossaryOntologyModelBuilder.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ GlossaryOntologyModelBuilder.java, GlossaryTermClassIri.java
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:type/ status.json

## KnowledgeGraphAccess.java
- 이 파일을 씀 (5): service:jdbi3/ SystemRepository.java; service:rdf/ RdfProjectionStateResolver.java; service:rdf/storage/ AccessFilterExactness.java, JenaFusekiStorage.java, RdfStorageInterface.java
- 이 파일이 씀 (4): service:rdf/ RdfRepository.java; service:rdf/storage/ RdfPolicyFilterUnavailableException.java; service:security/listaccess/ AccessScope.java; service:security/policyenforcement/ PolicyEnforcement.java
- 쓰는 스키마 (3): schema:api/configuration/ rdfConfiguration.json; schema:configuration/ rbacPreferences.json; schema:system/ validationResponse.json

## NativeOntologyRdfImporter.java
- 이 파일을 씀 (5): service:ontology/ OntologyPackInstallJobHandler.java, OntologyPackInstallations.java, OntologyPackModels.java, OntologyPackSampler.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:ontology/ NativeOntologyCsvCodec.java, NativeOntologyDocument.java, OntologyDisjointnessClashes.java, OntologyFormatDetector.java, OntologyPropertyRules.java, OntologyStructureValidator.java, OntologyWorkingSnapshot.java; service:rdf/ NativeOntologyRdfReader.java, OwlEntityDeclarations.java, OwlSyntaxDocumentReader.java, RdfSerializationFormat.java, RdfSkipLedger.java, SafeRdfModelParser.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (16): schema:api/data/ createOntologyChangeSet.json, nativeOntologyImportItem.json, nativeOntologyImportPreview.json, nativeOntologyImportSummary.json, previewNativeOntologyImport.json; schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json; schema:type/ conceptMapping.json, entityReference.json, ontologyChangeOperation.json, ontologyExpression.json, ontologyReleaseMember.json, ontologyState.json, termRelation.json

## NativeOntologyRdfReader.java
- 이 파일을 씀 (1): service:rdf/ NativeOntologyRdfImporter.java
- 이 파일이 씀 (14): service:exception/ BadRequestException.java; service:ontology/ NativeOntologyDocument.java, OntologyClassHierarchy.java, OntologyPropertyRules.java, OwlDatatypeSupport.java; service:rdf/ OntologyExpressionRdfReader.java, OntologyFunctionalAxioms.java, OntologyRdfVocabulary.java, OntologyTextAnnotations.java, OwlEntityDeclarations.java, OwlSyntaxDocumentReader.java, RdfSkipLedger.java, RdfSourceNormalizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:api/data/ nativeOntologyImportSummary.json; schema:entity/data/ ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, relationshipType.json; schema:type/ conceptMapping.json, ontologyConceptType.json, ontologyExpression.json, ontologyTextAnnotation.json

## NativeOntologyValidation.java
- 이 파일을 씀 (1): service:ontology/ OntologyReleaseValidationService.java
- 이 파일이 씀 (5): service:ontology/ OntologyReleaseReader.java; service:rdf/ OntologyReleaseProjection.java, RdfShaclReportMapper.java, RdfShaclValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (6): schema:api/data/ ontologyReleaseValidation.json; schema:entity/data/ ontologyConcept.json, ontologyProperty.json, ontologyRelease.json; schema:type/ ontologyConceptType.json, ontologyReleaseMember.json

## OntologyActiveGraph.java
- 이 파일을 씀 (4): service:ontology/ OntologyReleaseActivation.java, OntologyReleaseQuery.java; service:rdf/ RdfProjectionLoaders.java, RdfRepository.java
- 이 파일이 씀 (7): service:exception/ BadRequestException.java; service:jdbi3/ CollectionDAO.java; service:ontology/ OntologyReleaseReader.java; service:rdf/ OntologyReleaseProjection.java, RdfLiveWriteStore.java; service:rdf/storage/ RdfStorageInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/data/ ontologyRelease.json; schema:type/ include.json, ontologyReleaseMember.json

## OntologyDocument.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ OntologyDescribeTool.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (2): service:rdf/ OntologyTermEntry.java, RdfSerializationFormat.java

## OntologyExportFormat.java
- 이 파일을 씀 (3): service:rdf/ OntologyReleaseExporter.java; service:resources/ontology/ OntologyReleaseResource.java, OntologyResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ RdfSerializationFormat.java
- 쓰는 스키마 (1): schema:type/ nativeOntologyExportFormat.json

## OntologyExpressionRdfReader.java
- 이 파일을 씀 (1): service:rdf/ NativeOntologyRdfReader.java
- 이 파일이 씀 (1): service:exception/ BadRequestException.java
- 쓰는 스키마 (1): schema:type/ ontologyExpression.json

## OntologyExpressionRdfWriter.java
- 이 파일을 씀 (2): service:rdf/ OntologyPropertyRdfWriter.java, OntologyReleaseProjection.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ OwlEntityDeclarations.java, OwlSyntaxDocumentReader.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyAxiom.json; schema:type/ ontologyExpression.json

## OntologyFunctionalAxioms.java
- 이 파일을 씀 (2): service:rdf/ NativeOntologyRdfReader.java, OntologyReleaseProjection.java
- 이 파일이 씀 (1): service:rdf/ OwlSyntaxDocumentReader.java
- 쓰는 스키마 (1): schema:entity/data/ ontologyAxiom.json

## OntologyLoader.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java
- 이 파일이 씀 (1): service:rdf/ RdfRepository.java

## OntologyPropertyRdfWriter.java
- 이 파일을 씀 (1): service:rdf/ OntologyReleaseProjection.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ OntologyExpressionRdfWriter.java, OntologyRdfVocabulary.java, OwlEntityDeclarations.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyProperty.json; schema:type/ ontologyExpression.json

## OntologyRdfVocabulary.java
- 이 파일을 씀 (10): service:rdf/ GlossaryOntologyModelBuilder.java, NativeOntologyRdfReader.java, OntologyPropertyRdfWriter.java, OntologyReleaseExporter.java, OntologyReleaseProjection.java, OntologySkosProjection.java, OwlEntityDeclarations.java, RdfColumnTags.java, RdfSourceNormalizer.java, RelationshipTypeRdfWriter.java
- 쓰는 스키마 (2): schema:entity/data/ relationshipType.json; schema:type/ conceptMapping.json

## OntologyReleaseExporter.java
- 이 파일을 씀 (2): service:resources/ontology/ OntologyReleaseResource.java, OntologyResource.java
- 이 파일이 씀 (16): service:exception/ BadRequestException.java; service:jdbi3/ OntologyReleaseRepository.java; service:ontology/ NativeOntologyCsvCodec.java, NativeOntologyDocument.java, OntologyReleaseReader.java; service:rdf/ BoundAssetLinks.java, OntologyExportFormat.java, OntologyRdfVocabulary.java, OntologyReleaseProjection.java, OntologyShaclWriter.java, OntologySkosProjection.java, OwlEntityDeclarations.java, RdfGraphSerializer.java, RdfSerializationFormat.java, UnsupportedRdfSerializationException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java
- 쓰는 스키마 (8): schema:api/data/ ontologyReleaseExportOptions.json; schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, ontologyRelease.json, ontologyShape.json; schema:type/ ontologyReleaseMember.json

## OntologyReleaseProjection.java
- 이 파일을 씀 (5): service:ontology/ OntologyDraftQuery.java, OntologyReleaseQuery.java; service:rdf/ NativeOntologyValidation.java, OntologyActiveGraph.java, OntologyReleaseExporter.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:ontology/ OntologyReleaseManifest.java, OntologyReleaseReader.java; service:rdf/ OntologyExpressionRdfWriter.java, OntologyFunctionalAxioms.java, OntologyPropertyRdfWriter.java, OntologyRdfVocabulary.java, OntologyTextAnnotations.java, OwlEntityDeclarations.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java
- 쓰는 스키마 (8): schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json, ontologyRelease.json, ontologyShape.json; schema:type/ ontologyConceptType.json, ontologyReleaseMember.json

## OntologyShaclReader.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyShapeResource.java
- 이 파일이 씀 (5): service:exception/ BadRequestException.java; service:rdf/ OntologyShaclVocabulary.java, RdfSerializationFormat.java, SafeRdfModelParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:api/data/ ontologyShapeImportResult.json; schema:entity/data/ ontologyShape.json; schema:type/ ontologyExpression.json, ontologyShapeConstraint.json

## OntologyShaclVocabulary.java
- 이 파일을 씀 (2): service:rdf/ OntologyShaclReader.java, OntologyShaclWriter.java

## OntologyShaclWriter.java
- 이 파일을 씀 (1): service:rdf/ OntologyReleaseExporter.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ OntologyShaclVocabulary.java
- 쓰는 스키마 (4): schema:entity/data/ ontology.json, ontologyShape.json; schema:type/ ontologyExpression.json, ontologyShapeConstraint.json

## OntologySkosProjection.java
- 이 파일을 씀 (1): service:rdf/ OntologyReleaseExporter.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ BadRequestException.java; service:ontology/ OntologyClassHierarchy.java, OntologyReleaseManifest.java, OntologyReleaseReader.java; service:rdf/ OntologyRdfVocabulary.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyDefinition.java, EntityInterface.java
- 쓰는 스키마 (6): schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyRelease.json; schema:type/ ontologyReleaseMember.json, ontologyTextAnnotation.json

## OntologySparqlQueryService.java
- 이 파일을 씀 (4): service:ontology/ OntologyDraftQuery.java, OntologyReleaseQuery.java; service:rdf/ OntologySparqlWorker.java; service:resources/glossary/ GlossaryResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ GlossaryOntologyExporter.java, OntologySparqlQueryValidator.java, OntologySparqlWorker.java, RdfGraphSerializer.java, RdfSerializationFormat.java, SparqlQueryExecutionGuard.java, SparqlQueryLimits.java; service:rdf/federation/ SparqlFederationGuard.java
- 쓰는 스키마 (1): schema:api/rdf/ sparqlQuery.json

## OntologySparqlQueryValidator.java
- 이 파일을 씀 (3): service:ontology/ OntologyAiService.java; service:rdf/ OntologySparqlQueryService.java; service:resources/ontology/ OntologyAiResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:monitoring/ OntologyMetrics.java; service:rdf/ SparqlQueryLimits.java; service:rdf/federation/ SparqlFederationGuard.java

## OntologySparqlWorker.java
- 이 파일을 씀 (1): service:rdf/ OntologySparqlQueryService.java
- 이 파일이 씀 (4): service:rdf/ OntologySparqlQueryService.java, SparqlQueryExecutionGuard.java, SparqlQueryLimits.java, UnsupportedRdfSerializationException.java
- 쓰는 스키마 (1): schema:api/rdf/ sparqlQuery.json

## OntologyTermEntry.java
- 이 파일을 씀 (1): service:rdf/ OntologyDocument.java

## OntologyTextAnnotations.java
- 이 파일을 씀 (2): service:rdf/ NativeOntologyRdfReader.java, OntologyReleaseProjection.java
- 쓰는 스키마 (1): schema:type/ ontologyTextAnnotation.json

## OpenMetadataSavedSparqlQueryDocumentRepository.java
- 이 파일을 씀 (1): service:rdf/ SavedSparqlQueryStore.java
- 이 파일이 씀 (4): service:jdbi3/ DocumentRepository.java, EntityRepository.java; service:rdf/ SavedSparqlQueryDocumentRepository.java; service:security/ ImpersonationContext.java
- 쓰는 스키마 (2): schema:entity/docStore/ document.json; schema:type/ include.json

## OwlEntityDeclarations.java
- 설명: OWL 2 선언 유틸리티. declare 는 RDF, RDFS, OWL, XSD(isBuiltIn)이면 선언을 건너뛰고 SKOS 는 SKOS 참조 종류를 따른다. isReservedVocabulary 는 isBuiltIn 에 SKOS 를 더한다. RelationshipTypeRdfWriter, GlossaryOntologyModelBuilder, OntologyPropertyRdfWriter 가 사용한다.
- 이 파일을 씀 (15): service:jdbi3/ OntologyPropertyRepository.java; service:ontology/ NativeOntologyCsvReader.java, OntologyChangePreflight.java, OntologyClassHierarchy.java, OntologyDraftPreflight.java, OntologyStructureValidator.java, OwlProfileGuard.java; service:rdf/ GlossaryOntologyModelBuilder.java, NativeOntologyRdfImporter.java, NativeOntologyRdfReader.java, OntologyExpressionRdfWriter.java, OntologyPropertyRdfWriter.java, OntologyReleaseExporter.java, OntologyReleaseProjection.java, RelationshipTypeRdfWriter.java
- 이 파일이 씀 (2): service:ontology/ OwlDatatypeSupport.java; service:rdf/ OntologyRdfVocabulary.java

## OwlSyntaxDocumentReader.java
- 이 파일을 씀 (8): service:ontology/ NativeOntologyDocument.java, OntologyClassHierarchy.java, OntologyReferences.java, OwlProfileGuard.java; service:rdf/ NativeOntologyRdfImporter.java, NativeOntologyRdfReader.java, OntologyExpressionRdfWriter.java, OntologyFunctionalAxioms.java
- 이 파일이 씀 (2): service:exception/ BadRequestException.java; service:rdf/ SafeRdfModelParser.java
- 쓰는 스키마 (2): schema:api/data/ previewNativeOntologyImport.json; schema:entity/data/ ontologyAxiom.json

## RdfBackgroundScheduler.java
- 이 파일을 씀 (7): service:/ OpenMetadataApplication.java; service:apps/bundles/rdf/ RdfIndexApp.java, RdfIndexRunRecovery.java; service:rdf/ RdfLiveWriter.java; service:rdf/inference/ InferenceRunLock.java; service:rdf/maintenance/ RdfStorageMaintenanceService.java; service:rdf/rebuild/ RdfLiveWritePause.java

## RdfColumnTags.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java
- 이 파일이 씀 (1): service:rdf/ OntologyRdfVocabulary.java

## RdfDatasetNames.java
- 이 파일을 씀 (2): service:rdf/ RdfRepository.java; service:rdf/rebuild/ RdfDatasetManager.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## RdfDisabledMark.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:rdf/ RdfLiveWriteStore.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## RdfEntityDiffService.java
- 이 파일을 씀 (1): service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:ontology/ RdfBlankNodeCanonicalizer.java; service:rdf/ RdfEntityTypeValidator.java; service:rdf/translator/ JsonLdTranslator.java, LiveTagLookup.java, ReferenceScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/data/ rdfEntityDiff.json; schema:type/ rdfStatement.json

## RdfEntityLiveness.java
- 이 파일을 씀 (7): service:apps/bundles/rdf/ RdfBatchProcessor.java; service:rdf/ RdfLineagePipelines.java, RdfProjectionLoaders.java, RdfRepository.java, RdfRestorePlanner.java, RdfRestoreSources.java, RdfUpdater.java
- 이 파일이 씀 (1): service:/ Entity.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, include.json

## RdfEntityTypeValidator.java
- 이 파일을 씀 (5): service:rdf/ RdfEntityDiffService.java, RdfGraphService.java, RdfRepository.java; service:resources/rdf/ LodResource.java, RdfResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java

## RdfExcludedEntities.java
- 이 파일을 씀 (4): service:apps/bundles/rdf/ RdfIndexApp.java; service:rdf/ RdfRelationshipScope.java, RdfUpdater.java; service:resources/rdf/ RdfReindexResource.java
- 이 파일이 씀 (1): service:/ Entity.java

## RdfGraphSerializer.java
- 이 파일을 씀 (5): service:rdf/ GlossaryOntologyExporter.java, OntologyReleaseExporter.java, OntologySparqlQueryService.java, RdfValidationService.java; service:rdf/storage/ JenaFusekiStorage.java
- 이 파일이 씀 (2): service:rdf/ RdfSerializationFormat.java, UnsupportedRdfSerializationException.java

## RdfGraphService.java
- 이 파일을 씀 (2): service:ontology/ OntologyBindingGraphLinks.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:rdf/ RdfEntityTypeValidator.java, RdfRepository.java, RdfSerializationFormat.java; service:security/listaccess/ AccessScope.java

## RdfIndexingFields.java
- 이 파일을 씀 (3): service:apps/bundles/rdf/ RdfReindexer.java; service:rdf/ RdfProjectionLoaders.java, RdfRepository.java
- 이 파일이 씀 (3): service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:rdf/translator/ RdfPropertyMapper.java

## RdfIriValidator.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ OntologyDescribeTool.java; service:rdf/ RdfValidationService.java; service:rdf/insights/ CentralityComputation.java, CommunityComputation.java

## RdfLineage.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java

## RdfLineagePipelines.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:rdf/ RdfEntityLiveness.java, RdfRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityLineage.json, entityReference.json

## RdfLiveWrite.java
- 이 파일을 씀 (4): service:rdf/ RdfLiveWriteLane.java, RdfLiveWriter.java, RdfRestorePlanner.java, RdfUpdater.java
- 이 파일이 씀 (6): service:/ Entity.java; service:jdbi3/ PipelineRepository.java; service:rdf/ RdfRepository.java, RdfUpdater.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, entityRelationship.json

## RdfLiveWriteLane.java
- 이 파일을 씀 (1): service:rdf/ RdfLiveWriteStore.java
- 이 파일이 씀 (3): service:/ Entity.java; service:rdf/ RdfLiveWrite.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ entityRelationship.json

## RdfLiveWriteStore.java
- 이 파일을 씀 (6): service:rdf/ OntologyActiveGraph.java, RdfDisabledMark.java, RdfLiveWriter.java, RdfProjectionHealth.java, RdfUpdater.java; service:rdf/maintenance/ RdfStorageMaintenanceService.java
- 이 파일이 씀 (5): service:monitoring/ OntologyMetrics.java; service:rdf/ RdfLiveWriteLane.java; service:rdf/rebuild/ RdfLiveWritePause.java; service:rdf/storage/ RdfStorageMaintenanceException.java, RdfStorageUnsupportedException.java

## RdfLiveWriter.java
- 이 파일을 씀 (1): service:rdf/ RdfUpdater.java
- 이 파일이 씀 (9): service:monitoring/ OntologyMetrics.java, RequestLatencyContext.java; service:rdf/ RdfBackgroundScheduler.java, RdfLiveWrite.java, RdfLiveWriteStore.java, RdfProjectionHealth.java; service:util/ PerRequestContextCleaner.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## RdfOwnedResources.java
- 이 파일을 씀 (3): service:rdf/ RdfRepository.java; service:rdf/storage/ RdfEntityScope.java; service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (1): service:rdf/translator/ RdfConceptBindingMapper.java

## RdfProjectionHealth.java
- 이 파일을 씀 (5): service:apps/bundles/rdf/ RdfIndexApp.java; service:rdf/ RdfLiveWriter.java, RdfProjectionStateResolver.java, RdfRepository.java, RdfUpdater.java
- 이 파일이 씀 (1): service:rdf/ RdfLiveWriteStore.java

## RdfProjectionLoaders.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java
- 이 파일이 씀 (12): service:/ Entity.java; service:cache/ EntityCacheBypass.java; service:jdbi3/ CoreRelationshipDAOs.java; service:rdf/ OntologyActiveGraph.java, RdfEntityLiveness.java, RdfIndexingFields.java, RdfQualityEvidence.java, RdfUpdater.java; service:util/ FreshReadScope.java, LikeEscape.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:type/ entityLineage.json, entityReference.json, entityRelationship.json, include.json

## RdfProjectionStateResolver.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RdfMcpTool.java; service:apps/bundles/rdf/ RdfIndexApp.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (7): service:/ Entity.java; service:jdbi3/ TimeSeriesDAOs.java; service:rdf/ KnowledgeGraphAccess.java, RdfProjectionHealth.java; service:security/listaccess/ AccessScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:api/rdf/ rdfStatus.json; schema:entity/applications/ appExtension.json, appRunRecord.json; schema:system/ indexingError.json

## RdfQualityEvidence.java
- 이 파일을 씀 (4): service:apps/bundles/rdf/ RdfReindexer.java; service:rdf/ RdfProjectionLoaders.java, RdfRepository.java; service:rdf/translator/ RdfTestResultMapper.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ ColumnUtil.java; service:rdf/ DatabaseRdfQualityEvidenceSource.java, RdfQualityEvidenceSource.java; service:resources/feeds/ MessageParser.java; service:security/mask/ PIIMasker.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/data/ table.json; schema:tests/ basic.json, testCase.json, testCaseResolutionStatus.json; schema:type/ tagLabel.json

## RdfQualityEvidenceSource.java
- 이 파일을 씀 (2): service:rdf/ DatabaseRdfQualityEvidenceSource.java, RdfQualityEvidence.java
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:tests/ basic.json, testCaseResolutionStatus.json; schema:type/ tagLabel.json

## RdfRelationshipScope.java
- 이 파일을 씀 (3): service:apps/bundles/rdf/ RdfBatchProcessor.java; service:rdf/ RdfRestorePlanner.java, RdfRestoreSources.java
- 이 파일이 씀 (3): service:/ Entity.java; service:jdbi3/ CoreRelationshipDAOs.java; service:rdf/ RdfExcludedEntities.java
- 쓰는 스키마 (1): schema:type/ entityRelationship.json

## RdfRepository.java
- 이 파일을 씀 (37): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ EntityNeighborhoodTool.java, FindByTagTool.java, OntologyDescribeTool.java, RdfMcpTool.java, ShaclValidateTool.java, SparqlQueryTool.java; service:apps/bundles/rdf/ RdfAutoTune.java, RdfBatchProcessor.java, RdfIndexApp.java, RdfInitialIndexRun.java; service:apps/bundles/rdf/sink/ RdfBulkSink.java; service:jdbi3/ PipelineRepository.java, SystemRepository.java; service:ontology/ OntologyReleaseQuery.java; service:rdf/ GlossaryRdfImporter.java, KnowledgeGraphAccess.java, OntologyLoader.java, RdfGraphService.java, RdfLineagePipelines.java, RdfLiveWrite.java, RdfSparqlService.java, RdfUpdater.java, RdfValidationService.java; service:rdf/agent/ AgentSparqlService.java; service:rdf/insights/ CentralityComputation.java, CommunityComputation.java, LineagePathFinder.java, RdfInsightsService.java; service:rdf/maintenance/ RdfStorageMaintenanceService.java; service:rdf/semantic/ SemanticSearchEngine.java; service:rdf/storage/ JenaFusekiStorage.java, RdfEntityScope.java; service:resources/ontology/ OntologyReasoningResource.java, OntologyReleaseResource.java, OntologyResource.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (49): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/searchIndex/distributed/ ServerIdentityResolver.java; service:exception/ EntityNotFoundException.java, EntityRelationshipNotFoundException.java; service:jdbi3/ CollectionDAO.java, GlossaryTermRepository.java, ListFilter.java, EntityRepository.java; service:ontology/ RelationshipTypeResolver.java; service:rdf/ AssertedGraphTrackingRdfStorage.java, AssertedOnlyQueries.java, GlossaryOntologyExporter.java, OntologyActiveGraph.java, OntologyLoader.java, RdfColumnTags.java, RdfDatasetNames.java, RdfEntityLiveness.java, RdfEntityTypeValidator.java, RdfIndexingFields.java, RdfLineage.java, RdfLineagePipelines.java, RdfOwnedResources.java, RdfProjectionHealth.java, RdfProjectionLoaders.java, RdfQualityEvidence.java, RdfUtils.java, RdfWriteMode.java, UnsupportedRdfSerializationException.java; service:rdf/inference/ InferenceRuleRepository.java; service:rdf/rebuild/ RdfDatasetManager.java, RdfLiveWritePause.java, RdfRebuildStore.java, RdfWriteDelivery.java; service:rdf/storage/ CompactionResult.java, InferenceInvalidatingRdfStorage.java, RdfStorageFactory.java, RdfStorageInterface.java, RdfStorageMaintenanceException.java, RdfStorageUnsupportedException.java, StorageFacts.java; service:rdf/translator/ ConceptBindingLookup.java, JsonLdTranslator.java, LiveTagLookup.java, ReferenceScope.java; service:security/listaccess/ AccessScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (10): schema:api/configuration/ rdfConfiguration.json; schema:api/rdf/ entityGraph.json; schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json; schema:type/ entityLineage.json, entityReference.json, entityRelationship.json, include.json, tagLabel.json

## RdfRestorePlanner.java
- 이 파일을 씀 (2): service:rdf/ RdfRestoreSources.java, RdfUpdater.java
- 이 파일이 씀 (5): service:/ Entity.java; service:jdbi3/ CoreRelationshipDAOs.java; service:rdf/ RdfEntityLiveness.java, RdfLiveWrite.java, RdfRelationshipScope.java

## RdfRestoreSources.java
- 이 파일을 씀 (1): service:rdf/ RdfUpdater.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ CollectionDAO.java, CoreRelationshipDAOs.java, EntityDAO.java; service:rdf/ RdfEntityLiveness.java, RdfRelationshipScope.java, RdfRestorePlanner.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (4): schema:entity/data/ glossaryTerm.json; schema:type/ entityReference.json, include.json, termRelation.json

## RdfSerializationFormat.java
- 이 파일을 씀 (18): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ OntologyDescribeTool.java; service:ontology/ OntologyPackInstallations.java, OntologyPackModels.java; service:rdf/ GlossaryOntologyExporter.java, NativeOntologyRdfImporter.java, OntologyDocument.java, OntologyExportFormat.java, OntologyReleaseExporter.java, OntologyShaclReader.java, OntologySparqlQueryService.java, RdfGraphSerializer.java, RdfGraphService.java, RdfValidationService.java, SafeRdfModelParser.java, UnsupportedRdfSerializationException.java; service:rdf/storage/ JenaFusekiStorage.java; service:resources/glossary/ GlossaryResource.java; service:resources/rdf/ LodResource.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## RdfShaclReportMapper.java
- 이 파일을 씀 (2): service:rdf/ GlossaryRdfImporter.java, NativeOntologyValidation.java
- 쓰는 스키마 (2): schema:api/data/ ontologyReleaseValidation.json; schema:type/ rdfValidationReport.json

## RdfShaclValidator.java
- 이 파일을 씀 (3): service:rdf/ GlossaryRdfImporter.java, NativeOntologyValidation.java, RdfValidationService.java

## RdfSkipLedger.java
- 이 파일을 씀 (3): service:rdf/ NativeOntologyRdfImporter.java, NativeOntologyRdfReader.java, RdfSourceNormalizer.java
- 쓰는 스키마 (1): schema:api/data/ nativeOntologyImportSummary.json

## RdfSourceNormalizer.java
- 이 파일을 씀 (1): service:rdf/ NativeOntologyRdfReader.java
- 이 파일이 씀 (2): service:rdf/ OntologyRdfVocabulary.java, RdfSkipLedger.java
- 쓰는 스키마 (1): schema:api/data/ nativeOntologyImportSummary.json

## RdfSparqlService.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SparqlQueryTool.java; service:rdf/agent/ AgentSparqlService.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ RdfRepository.java, RdfUpdater.java, SparqlQueryLimits.java; service:rdf/federation/ SparqlFederationGuard.java; service:rdf/storage/ AccessFilterExactness.java, SparqlReadResult.java; service:security/listaccess/ AccessScope.java

## RdfTagUpdater.java
- 이 파일을 씀 (1): service:jdbi3/ EntityRepository.java

## RdfUpdater.java
- 이 파일을 씀 (19): service:/ OpenMetadataApplication.java; service:apps/bundles/rdf/ RdfIndexApp.java; service:jdbi3/ EntityProfileRepository.java, EntityRepository.java, GlossaryTermPropertyPurge.java, GlossaryTermRepository.java, LineageRepository.java, MetricGroupRepository.java, OntologyConceptRepository.java, OntologyWorkingState.java, PipelineRepository.java, TableRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java; service:ontology/ OntologyConceptBindingService.java; service:rdf/ RdfLiveWrite.java, RdfProjectionLoaders.java, RdfSparqlService.java; service:resources/ontology/ OntologyResource.java
- 이 파일이 씀 (19): service:/ Entity.java; service:apps/bundles/searchIndex/distributed/ ServerIdentityResolver.java; service:config/ AsyncOperationsConfiguration.java; service:jdbi3/ CollectionDAO.java; service:rdf/ RdfEntityLiveness.java, RdfExcludedEntities.java, RdfLiveWrite.java, RdfLiveWriteStore.java, RdfLiveWriter.java, RdfProjectionHealth.java, RdfRepository.java, RdfRestorePlanner.java, RdfRestoreSources.java; service:rdf/maintenance/ RdfStorageMaintenanceService.java; service:rdf/rebuild/ RdfWriteDelivery.java; service:util/ AsyncService.java, PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:api/configuration/ rdfConfiguration.json; schema:type/ entityReference.json, entityRelationship.json

## RdfUtils.java
- 이 파일을 씀 (7): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ FindByTagTool.java; service:rdf/ RdfRepository.java; service:rdf/translator/ JsonLdTranslator.java, RdfConceptBindingMapper.java, RdfPropertyMapper.java, RdfTableKeyMapper.java, RdfTestResultMapper.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## RdfValidationService.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ ShaclValidateTool.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ RdfGraphSerializer.java, RdfIriValidator.java, RdfRepository.java, RdfSerializationFormat.java, RdfShaclValidator.java, SparqlQueryLimits.java; service:security/listaccess/ AccessScope.java

## RdfWriteMode.java
- 이 파일을 씀 (9): service:apps/bundles/rdf/ RdfIndexingRunContext.java; service:rdf/ AssertedGraphTrackingRdfStorage.java, RdfRepository.java; service:rdf/rebuild/ RdfMutation.java, RebuildingRdfStorage.java; service:rdf/storage/ ForwardingRdfStorage.java, InferenceInvalidatingRdfStorage.java, JenaFusekiStorage.java, RdfStorageInterface.java

## RelationshipTypeRdfWriter.java
- 설명: 관계 타입을 OWL object property 로 투영한다. write 가 예약 어휘 술어는 선언만 하고, writeObjectProperty 가 label, characteristics, domain, range, disjoint, inverse, chain 을 쓴다. inverse, chain, disjoint 는 isReservedVocabulary 로 거르지만 addClassReferences 는 domain/range 의 예약 IRI 를 거르지 않는다. GlossaryOntologyModelBuilder.addRelationshipTypes 가 호출하고 OwlEntityDeclarations 를 쓴다.
- 이 파일을 씀 (1): service:rdf/ GlossaryOntologyModelBuilder.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ OntologyRdfVocabulary.java, OwlEntityDeclarations.java
- 쓰는 스키마 (4): schema:entity/data/ relationshipType.json; schema:type/ entityReference.json, semanticReference.json, status.json

## SafeJsonLdModelParser.java
- 이 파일을 씀 (2): service:rdf/ GlossaryRdfImporter.java, SafeRdfModelParser.java
- 이 파일이 씀 (1): service:exception/ BadRequestException.java

## SafeRdfModelParser.java
- 이 파일을 씀 (5): service:ontology/ NativeOntologyCsvReader.java, OntologyPackModels.java; service:rdf/ NativeOntologyRdfImporter.java, OntologyShaclReader.java, OwlSyntaxDocumentReader.java
- 이 파일이 씀 (3): service:exception/ BadRequestException.java; service:rdf/ RdfSerializationFormat.java, SafeJsonLdModelParser.java

## SavedSparqlQueryDocumentCodec.java
- 이 파일을 씀 (1): service:rdf/ SavedSparqlQueryStore.java
- 이 파일이 씀 (3): service:docstore/ PrivateDocumentType.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/rdf/ savedSparqlQueries.json; schema:entity/docStore/ document.json

## SavedSparqlQueryDocumentRepository.java
- 이 파일을 씀 (2): service:rdf/ OpenMetadataSavedSparqlQueryDocumentRepository.java, SavedSparqlQueryStore.java
- 쓰는 스키마 (1): schema:entity/docStore/ document.json

## SavedSparqlQueryService.java
- 이 파일을 씀 (1): service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ SavedSparqlQueryStore.java
- 쓰는 스키마 (2): schema:api/rdf/ savedSparqlQueries.json, savedSparqlQuery.json

## SavedSparqlQueryStore.java
- 이 파일을 씀 (2): service:rdf/ SavedSparqlQueryService.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (4): service:jdbi3/ DocumentRepository.java; service:rdf/ OpenMetadataSavedSparqlQueryDocumentRepository.java, SavedSparqlQueryDocumentCodec.java, SavedSparqlQueryDocumentRepository.java
- 쓰는 스키마 (2): schema:api/rdf/ savedSparqlQueries.json; schema:entity/docStore/ document.json

## SoftDeletedRelationTypes.java
- 이 파일을 씀 (1): service:rdf/ GlossaryRdfImporter.java
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## SparqlQueryExecutionGuard.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RdfMcpTool.java, SparqlQueryTool.java; service:ontology/ OntologyReleaseQuery.java; service:rdf/ OntologySparqlQueryService.java, OntologySparqlWorker.java; service:rdf/agent/ AgentSparqlFailures.java, AgentSparqlService.java; service:resources/glossary/ GlossaryResource.java; service:resources/ontology/ OntologyResource.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (1): service:rdf/ SparqlQueryLimits.java

## SparqlQueryLimits.java
- 이 파일을 씀 (11): service:ontology/ OntologyReleaseQuery.java; service:rdf/ OntologySparqlQueryService.java, OntologySparqlQueryValidator.java, OntologySparqlWorker.java, RdfSparqlService.java, RdfValidationService.java, SparqlQueryExecutionGuard.java; service:rdf/agent/ AgentSparqlFailures.java, AgentSparqlQueryValidator.java, AgentSparqlResultMapper.java, AgentSparqlService.java

## SparqlTermFormatter.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SparqlResultSet.java

## UnsupportedRdfSerializationException.java
- 이 파일을 씀 (5): service:rdf/ OntologyReleaseExporter.java, OntologySparqlWorker.java, RdfGraphSerializer.java, RdfRepository.java; service:rdf/storage/ JenaFusekiStorage.java
- 이 파일이 씀 (1): service:rdf/ RdfSerializationFormat.java
