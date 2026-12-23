# openmetadata-service/src/main/java/org/openmetadata/service/rdf

RDF 지식 그래프 핵심 모듈. RdfRepository 가 저장소와 온톨로지를 관리하고 RdfUpdater 가 엔티티 변경을 반영하며, GlossaryRdfImporter 가 OWL/SKOS 온톨로지를 용어집으로 가져온다.

## GlossaryRdfImporter.java
- 이 파일을 씀 (1): service:resources/glossary/ GlossaryResource.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java, TypeRepository.java, EntityRepository.java; service:rdf/ OntologyImportResult.java; service:resources/settings/ SettingsCache.java; service:util/ FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:configuration/ glossaryTermRelationSettings.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:settings/ settings.json; schema:type/ customProperty.json, entityReference.json, include.json, termRelation.json

## OntologyImportResult.java
- 이 파일을 씀 (2): service:rdf/ GlossaryRdfImporter.java; service:resources/glossary/ GlossaryResource.java

## OntologyLoader.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java
- 이 파일이 씀 (1): service:rdf/ RdfRepository.java

## RdfExcludedEntities.java
- 이 파일을 씀 (3): service:apps/bundles/rdf/ RdfBatchProcessor.java, RdfIndexApp.java; service:rdf/ RdfUpdater.java

## RdfIndexingFields.java
- 이 파일을 씀 (2): service:apps/bundles/rdf/ RdfIndexApp.java; service:apps/bundles/rdf/distributed/ RdfPartitionWorker.java
- 이 파일이 씀 (3): service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:rdf/translator/ RdfPropertyMapper.java

## RdfRepository.java
- 이 파일을 씀 (10): service:apps/bundles/rdf/ RdfBatchProcessor.java, RdfIndexApp.java; service:apps/bundles/rdf/distributed/ DistributedRdfIndexExecutor.java, RdfDistributedJobParticipant.java; service:jdbi3/ PipelineRepository.java; service:rdf/ OntologyLoader.java, RdfTagUpdater.java, RdfUpdater.java; service:rdf/semantic/ SemanticSearchEngine.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ GlossaryTermRepository.java, ListFilter.java, EntityRepository.java; service:rdf/ OntologyLoader.java, RdfUtils.java, RdfWriteMode.java; service:rdf/reasoning/ InferenceEngine.java; service:rdf/storage/ RdfStorageFactory.java, RdfStorageInterface.java; service:rdf/translator/ JsonLdTranslator.java; service:resources/settings/ SettingsCache.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (10): schema:api/configuration/ rdfConfiguration.json; schema:configuration/ glossaryTermRelationSettings.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:settings/ settings.json; schema:type/ entityLineage.json, entityReference.json, entityRelationship.json, include.json, tagLabel.json

## RdfTagUpdater.java
- 이 파일을 씀 (1): service:jdbi3/ EntityRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:rdf/ RdfRepository.java, RdfUpdater.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (3): schema:entity/data/ glossaryTerm.json; schema:type/ include.json, tagLabel.json

## RdfUpdater.java
- 이 파일을 씀 (7): service:/ OpenMetadataApplication.java; service:jdbi3/ EntityRepository.java, GlossaryTermRepository.java, LineageRepository.java, PipelineRepository.java, TestCaseRepository.java; service:rdf/ RdfTagUpdater.java
- 이 파일이 씀 (7): service:/ Entity.java; service:config/ AsyncOperationsConfiguration.java; service:monitoring/ RequestLatencyContext.java; service:rdf/ RdfExcludedEntities.java, RdfRepository.java; service:util/ AsyncService.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:api/configuration/ rdfConfiguration.json; schema:type/ entityReference.json, entityRelationship.json

## RdfUtils.java
- 이 파일을 씀 (3): service:rdf/ RdfRepository.java; service:rdf/translator/ JsonLdTranslator.java, RdfPropertyMapper.java

## RdfWriteMode.java
- 이 파일을 씀 (4): service:apps/bundles/rdf/ RdfIndexingRunContext.java; service:rdf/ RdfRepository.java; service:rdf/storage/ JenaFusekiStorage.java, RdfStorageInterface.java
