# openmetadata-service/src/main/java/org/openmetadata/service/rdf

RDF 지식 그래프 연동. RdfRepository, RdfUpdater 실시간 쓰기, 용어집 OWL/SKOS 내보내기·가져오기, SPARQL 질의 서비스와 검증, SHACL 검증, 저장된 SPARQL 쿼리를 다룬다.

## AssertedGraphTrackingRdfStorage.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java
- 이 파일이 씀 (4): service:rdf/ AssertedOnlyQueries.java, RdfWriteMode.java; service:rdf/storage/ ForwardingRdfStorage.java, RdfStorageInterface.java

## AssertedOnlyQueries.java
- 이 파일을 씀 (2): service:rdf/ AssertedGraphTrackingRdfStorage.java, RdfRepository.java

## GlossaryOntologyExporter.java
- 이 파일을 씀 (4): service:rdf/ GlossaryRdfImporter.java, OntologySparqlQueryService.java, RdfRepository.java; service:resources/glossary/ GlossaryResource.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java, GlossaryRepository.java, ListFilter.java, RdfInfraDAOs.java; service:ontology/ RelationshipTypeResolver.java; service:rdf/ GlossaryOntologyModelBuilder.java, GlossaryOntologySource.java, GlossaryTermClassIri.java, RdfGraphSerializer.java, RdfSerializationFormat.java
- 쓰는 스키마 (5): schema:entity/data/ glossary.json, glossaryTerm.json, ontologyAxiom.json; schema:type/ include.json, termRelation.json

## GlossaryOntologyModelBuilder.java
- 이 파일을 씀 (2): service:rdf/ GlossaryOntologyExporter.java, GlossaryTermProjection.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ GlossaryOntologySource.java, GlossaryTermProjection.java, OntologyExpressionRdfWriter.java, OwlEntityDeclarations.java, RelationshipTypeRdfWriter.java; service:rdf/translator/ RdfRealizationMapper.java
- 쓰는 스키마 (8): schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json; schema:type/ assetRealization.json, conceptMapping.json, entityReference.json, ontologyConfiguration.json, termRelation.json

## GlossaryOntologySource.java
- 이 파일을 씀 (2): service:rdf/ GlossaryOntologyExporter.java, GlossaryOntologyModelBuilder.java
- 쓰는 스키마 (4): schema:entity/data/ glossary.json, glossaryTerm.json, ontologyAxiom.json, relationshipType.json

## GlossaryRdfImporter.java
- 이 파일을 씀 (2): service:ontology/ OntologyPackInstaller.java; service:resources/glossary/ GlossaryResource.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, RelationshipTypeRepository.java, EntityRepository.java; service:monitoring/ OntologyMetrics.java; service:ontology/ OntologyAnnexService.java, OntologyChangeEventPublisher.java, RdfBlankNodeCanonicalizer.java, RelationshipTypeIds.java, RelationshipTypeResolver.java; service:rdf/ GlossaryOntologyExporter.java, RdfRepository.java, RdfShaclReportMapper.java, RdfShaclValidator.java, SafeJsonLdModelParser.java; service:util/ FullyQualifiedName.java, RestUtil.java
- 쓰는 스키마 (17): schema:api/configuration/ rdfConfiguration.json; schema:api/data/ ontologyImportResult.json; schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json; schema:type/ basic.json, changeEventType.json, conceptMapping.json, entityReference.json, include.json, ontologyAnnexRevision.json, ontologyAttribute.json, ontologyConceptType.json, rdfValidationReport.json, semanticReference.json, status.json, termRelation.json

## GlossaryTermClassIri.java
- 이 파일을 씀 (2): service:rdf/ GlossaryOntologyExporter.java, GlossaryTermProjection.java
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## GlossaryTermProjection.java
- 이 파일을 씀 (1): service:rdf/ GlossaryOntologyModelBuilder.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ GlossaryOntologyModelBuilder.java, GlossaryTermClassIri.java, OwlEntityDeclarations.java
- 쓰는 스키마 (4): schema:entity/data/ glossaryTerm.json; schema:type/ ontologyAttribute.json, ontologyConceptType.json, status.json

## OntologyDocument.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ OntologyDescribeTool.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (1): service:rdf/ RdfSerializationFormat.java

## OntologyExpressionRdfWriter.java
- 이 파일을 씀 (1): service:rdf/ GlossaryOntologyModelBuilder.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ OwlEntityDeclarations.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyAxiom.json; schema:type/ ontologyExpression.json

## OntologyLoader.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java
- 이 파일이 씀 (1): service:rdf/ RdfRepository.java

## OntologySparqlQueryService.java
- 이 파일을 씀 (1): service:resources/glossary/ GlossaryResource.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ GlossaryOntologyExporter.java, OntologySparqlQueryValidator.java, RdfGraphSerializer.java, RdfSerializationFormat.java, SparqlQueryLimits.java; service:rdf/federation/ SparqlFederationGuard.java
- 쓰는 스키마 (1): schema:api/rdf/ sparqlQuery.json

## OntologySparqlQueryValidator.java
- 이 파일을 씀 (3): service:ontology/ OntologyAiService.java; service:rdf/ OntologySparqlQueryService.java; service:resources/ontology/ OntologyAiResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:monitoring/ OntologyMetrics.java; service:rdf/ SparqlQueryLimits.java; service:rdf/federation/ SparqlFederationGuard.java

## OpenMetadataSavedSparqlQueryDocumentRepository.java
- 이 파일을 씀 (1): service:rdf/ SavedSparqlQueryStore.java
- 이 파일이 씀 (3): service:jdbi3/ DocumentRepository.java, EntityRepository.java; service:rdf/ SavedSparqlQueryDocumentRepository.java
- 쓰는 스키마 (2): schema:entity/docStore/ document.json; schema:type/ include.json

## OwlEntityDeclarations.java
- 이 파일을 씀 (4): service:rdf/ GlossaryOntologyModelBuilder.java, GlossaryTermProjection.java, OntologyExpressionRdfWriter.java, RelationshipTypeRdfWriter.java

## RdfBackgroundScheduler.java
- 이 파일을 씀 (5): service:/ OpenMetadataApplication.java; service:apps/bundles/rdf/ RdfIndexApp.java, RdfIndexRunRecovery.java; service:rdf/ RdfLiveWriter.java; service:rdf/inference/ InferenceRunLock.java

## RdfDatasetNames.java
- 이 파일을 씀 (2): service:rdf/ RdfRepository.java; service:rdf/rebuild/ RdfDatasetManager.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## RdfEntityDiffService.java
- 이 파일을 씀 (1): service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:ontology/ RdfBlankNodeCanonicalizer.java; service:rdf/ RdfEntityTypeValidator.java; service:rdf/translator/ JsonLdTranslator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/data/ rdfEntityDiff.json; schema:type/ rdfStatement.json

## RdfEntityTypeValidator.java
- 이 파일을 씀 (5): service:rdf/ RdfEntityDiffService.java, RdfGraphService.java, RdfRepository.java; service:resources/rdf/ LodResource.java, RdfResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java

## RdfExcludedEntities.java
- 이 파일을 씀 (4): service:apps/bundles/rdf/ RdfBatchProcessor.java, RdfIndexApp.java; service:rdf/ RdfUpdater.java; service:resources/rdf/ RdfReindexResource.java

## RdfGraphSerializer.java
- 이 파일을 씀 (4): service:rdf/ GlossaryOntologyExporter.java, OntologySparqlQueryService.java, RdfValidationService.java; service:rdf/storage/ JenaFusekiStorage.java
- 이 파일이 씀 (2): service:rdf/ RdfSerializationFormat.java, UnsupportedRdfSerializationException.java

## RdfGraphService.java
- 이 파일을 씀 (1): service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:rdf/ RdfEntityTypeValidator.java, RdfRepository.java, RdfSerializationFormat.java

## RdfIndexingFields.java
- 이 파일을 씀 (2): service:apps/bundles/rdf/ RdfReindexer.java; service:rdf/ RdfProjectionLoaders.java
- 이 파일이 씀 (3): service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:rdf/translator/ RdfPropertyMapper.java

## RdfIriValidator.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ OntologyDescribeTool.java; service:rdf/ RdfValidationService.java; service:rdf/insights/ CentralityComputation.java, CommunityComputation.java

## RdfLineage.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java

## RdfLiveWrite.java
- 이 파일을 씀 (2): service:rdf/ RdfLiveWriter.java, RdfUpdater.java
- 이 파일이 씀 (4): service:/ Entity.java; service:rdf/ RdfRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, entityRelationship.json

## RdfLiveWriteStore.java
- 이 파일을 씀 (3): service:rdf/ RdfLiveWriter.java, RdfProjectionHealth.java, RdfUpdater.java
- 이 파일이 씀 (1): service:monitoring/ OntologyMetrics.java

## RdfLiveWriter.java
- 이 파일을 씀 (1): service:rdf/ RdfUpdater.java
- 이 파일이 씀 (8): service:monitoring/ OntologyMetrics.java, RequestLatencyContext.java; service:rdf/ RdfBackgroundScheduler.java, RdfLiveWrite.java, RdfLiveWriteStore.java, RdfProjectionHealth.java; service:util/ PerRequestContextCleaner.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## RdfOwnedResources.java
- 이 파일을 씀 (2): service:rdf/ RdfRepository.java; service:rdf/storage/ JenaFusekiStorage.java

## RdfProjectionHealth.java
- 이 파일을 씀 (5): service:apps/bundles/rdf/ RdfIndexApp.java; service:rdf/ RdfLiveWriter.java, RdfProjectionStateResolver.java, RdfRepository.java, RdfUpdater.java
- 이 파일이 씀 (1): service:rdf/ RdfLiveWriteStore.java

## RdfProjectionLoaders.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java
- 이 파일이 씀 (5): service:/ Entity.java; service:jdbi3/ CoreRelationshipDAOs.java; service:rdf/ RdfIndexingFields.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:type/ entityLineage.json, entityRelationship.json, include.json

## RdfProjectionStateResolver.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RdfMcpTool.java, SparqlQueryTool.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ TimeSeriesDAOs.java; service:rdf/ RdfProjectionHealth.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:api/rdf/ rdfStatus.json; schema:entity/applications/ appExtension.json, appRunRecord.json

## RdfRepository.java
- 이 파일을 씀 (31): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ EntityNeighborhoodTool.java, FindByTagTool.java, OntologyDescribeTool.java, RdfMcpTool.java, ShaclValidateTool.java, SparqlQueryTool.java; service:apps/bundles/rdf/ RdfAutoTune.java, RdfBatchProcessor.java, RdfIndexApp.java, RdfInferenceApp.java; service:apps/bundles/rdf/sink/ RdfBulkSink.java; service:jdbi3/ PipelineRepository.java; service:rdf/ GlossaryRdfImporter.java, OntologyLoader.java, RdfGraphService.java, RdfLiveWrite.java, RdfSparqlService.java, RdfUpdater.java, RdfValidationService.java; service:rdf/agent/ AgentSparqlService.java; service:rdf/inference/ InferenceGraphStore.java, InferenceRuleService.java; service:rdf/insights/ CentralityComputation.java, CommunityComputation.java, LineagePathFinder.java, RdfInsightsService.java; service:rdf/semantic/ SemanticSearchEngine.java; service:rdf/storage/ JenaFusekiStorage.java; service:resources/ontology/ OntologyReasoningResource.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (31): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, GlossaryTermRepository.java, ListFilter.java, EntityRepository.java; service:ontology/ RelationshipTypeResolver.java; service:rdf/ AssertedGraphTrackingRdfStorage.java, AssertedOnlyQueries.java, GlossaryOntologyExporter.java, OntologyLoader.java, RdfDatasetNames.java, RdfEntityTypeValidator.java, RdfLineage.java, RdfOwnedResources.java, RdfProjectionHealth.java, RdfProjectionLoaders.java, RdfUtils.java, RdfWriteMode.java, UnsupportedRdfSerializationException.java; service:rdf/inference/ InferenceRuleRepository.java; service:rdf/rebuild/ RdfDatasetManager.java, RdfRebuildStore.java; service:rdf/storage/ InferenceInvalidatingRdfStorage.java, RdfStorageFactory.java, RdfStorageInterface.java; service:rdf/translator/ JsonLdTranslator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:api/configuration/ rdfConfiguration.json; schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json; schema:type/ entityLineage.json, entityReference.json, entityRelationship.json, include.json, tagLabel.json

## RdfSerializationFormat.java
- 이 파일을 씀 (11): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ OntologyDescribeTool.java; service:rdf/ GlossaryOntologyExporter.java, OntologyDocument.java, OntologySparqlQueryService.java, RdfGraphSerializer.java, RdfGraphService.java, RdfValidationService.java, UnsupportedRdfSerializationException.java; service:rdf/storage/ JenaFusekiStorage.java; service:resources/glossary/ GlossaryResource.java; service:resources/rdf/ LodResource.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## RdfShaclReportMapper.java
- 이 파일을 씀 (1): service:rdf/ GlossaryRdfImporter.java
- 쓰는 스키마 (1): schema:type/ rdfValidationReport.json

## RdfShaclValidator.java
- 이 파일을 씀 (2): service:rdf/ GlossaryRdfImporter.java, RdfValidationService.java

## RdfSparqlService.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SparqlQueryTool.java; service:rdf/agent/ AgentSparqlService.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ RdfRepository.java, RdfUpdater.java, SparqlQueryLimits.java; service:rdf/federation/ SparqlFederationGuard.java

## RdfTagUpdater.java
- 이 파일을 씀 (1): service:jdbi3/ EntityRepository.java

## RdfUpdater.java
- 이 파일을 씀 (11): service:/ OpenMetadataApplication.java; service:apps/bundles/rdf/ RdfIndexApp.java; service:jdbi3/ EntityRepository.java, GlossaryTermRepository.java, LineageRepository.java, MetricGroupRepository.java, PipelineRepository.java, TableRepository.java, TestCaseRepository.java; service:rdf/ RdfSparqlService.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (11): service:/ Entity.java; service:config/ AsyncOperationsConfiguration.java; service:rdf/ RdfExcludedEntities.java, RdfLiveWrite.java, RdfLiveWriteStore.java, RdfLiveWriter.java, RdfProjectionHealth.java, RdfRepository.java; service:util/ AsyncService.java, PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:api/configuration/ rdfConfiguration.json; schema:type/ entityReference.json, entityRelationship.json

## RdfUtils.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ FindByTagTool.java; service:rdf/ RdfRepository.java; service:rdf/translator/ JsonLdTranslator.java, RdfPropertyMapper.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## RdfValidationService.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ ShaclValidateTool.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ RdfGraphSerializer.java, RdfIriValidator.java, RdfRepository.java, RdfSerializationFormat.java, RdfShaclValidator.java, SparqlQueryLimits.java

## RdfWriteMode.java
- 이 파일을 씀 (9): service:apps/bundles/rdf/ RdfIndexingRunContext.java; service:rdf/ AssertedGraphTrackingRdfStorage.java, RdfRepository.java; service:rdf/rebuild/ RdfMutation.java, RebuildingRdfStorage.java; service:rdf/storage/ ForwardingRdfStorage.java, InferenceInvalidatingRdfStorage.java, JenaFusekiStorage.java, RdfStorageInterface.java

## RelationshipTypeRdfWriter.java
- 이 파일을 씀 (1): service:rdf/ GlossaryOntologyModelBuilder.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ OwlEntityDeclarations.java
- 쓰는 스키마 (4): schema:entity/data/ relationshipType.json; schema:type/ entityReference.json, semanticReference.json, status.json

## SafeJsonLdModelParser.java
- 이 파일을 씀 (1): service:rdf/ GlossaryRdfImporter.java
- 이 파일이 씀 (1): service:exception/ BadRequestException.java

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

## SparqlQueryExecutionGuard.java
- 이 파일을 씀 (6): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ RdfMcpTool.java, SparqlQueryTool.java; service:rdf/agent/ AgentSparqlFailures.java, AgentSparqlService.java; service:resources/glossary/ GlossaryResource.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (1): service:rdf/ SparqlQueryLimits.java

## SparqlQueryLimits.java
- 이 파일을 씀 (9): service:rdf/ OntologySparqlQueryService.java, OntologySparqlQueryValidator.java, RdfSparqlService.java, RdfValidationService.java, SparqlQueryExecutionGuard.java; service:rdf/agent/ AgentSparqlFailures.java, AgentSparqlQueryValidator.java, AgentSparqlResultMapper.java, AgentSparqlService.java

## SparqlTermFormatter.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SparqlResultSet.java

## UnsupportedRdfSerializationException.java
- 이 파일을 씀 (3): service:rdf/ RdfGraphSerializer.java, RdfRepository.java; service:rdf/storage/ JenaFusekiStorage.java
- 이 파일이 씀 (1): service:rdf/ RdfSerializationFormat.java
