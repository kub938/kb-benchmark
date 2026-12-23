# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/rdf

RDF 색인 앱. RdfIndexApp 이 엔티티를 RDF 저장소에 전체 재색인하고 RdfReindexer, RdfBatchProcessor 가 배치 쓰기를, RdfInferenceApp 이 추론 구체화를 맡는다.

## RdfAutoTune.java
- 이 파일을 씀 (1): service:apps/bundles/rdf/ RdfIndexApp.java
- 이 파일이 씀 (1): service:rdf/ RdfRepository.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## RdfBatchProcessor.java
- 이 파일을 씀 (3): service:apps/bundles/rdf/ RdfIndexApp.java, RdfReindexer.java; service:apps/bundles/rdf/sink/ RdfBulkSink.java
- 이 파일이 씀 (9): service:apps/bundles/rdf/ RdfIndexingRunContext.java; service:jdbi3/ CollectionDAO.java, CoreRelationshipDAOs.java; service:rdf/ RdfEntityLiveness.java, RdfRelationshipScope.java, RdfRepository.java; service:rdf/storage/ RdfStorageInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ glossaryTerm.json; schema:type/ entityLineage.json, entityRelationship.json, termRelation.json

## RdfIndexApp.java
- 이 파일을 씀 (1): service:apps/bundles/rdf/ RdfIndexRunRecovery.java
- 이 파일이 씀 (25): service:/ Entity.java; service:apps/ AbstractNativeApplication.java; service:apps/bundles/rdf/ RdfAutoTune.java, RdfBatchProcessor.java, RdfIndexingRunContext.java, RdfReindexAdmissionGuard.java, RdfReindexRunLock.java, RdfReindexer.java; service:apps/bundles/rdf/sink/ RdfBulkSink.java; service:apps/bundles/searchIndex/distributed/ ServerIdentityResolver.java; service:apps/scheduler/ AppScheduler.java, OmAppJobListener.java; service:exception/ AppException.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java; service:monitoring/ OntologyMetrics.java; service:rdf/ RdfBackgroundScheduler.java, RdfExcludedEntities.java, RdfProjectionHealth.java, RdfRepository.java, RdfUpdater.java; service:rdf/rebuild/ RdfDatasetManager.java; service:search/ SearchRepository.java; service:socket/ WebSocketManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/applications/ app.json, appRunRecord.json; schema:system/ eventPublisherJob.json, indexingError.json

## RdfIndexRunRecovery.java
- 이 파일을 씀 (1): service:apps/ ApplicationHandler.java
- 이 파일이 씀 (8): service:/ Entity.java; service:apps/ AppRunInterruption.java; service:apps/bundles/rdf/ RdfIndexApp.java, RdfReindexRunLock.java; service:jdbi3/ CollectionDAO.java, RdfInfraDAOs.java, TimeSeriesDAOs.java; service:rdf/ RdfBackgroundScheduler.java

## RdfIndexingRunContext.java
- 이 파일을 씀 (2): service:apps/bundles/rdf/ RdfBatchProcessor.java, RdfIndexApp.java
- 이 파일이 씀 (1): service:rdf/ RdfWriteMode.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## RdfInferenceApp.java
- 이 파일이 씀 (9): service:apps/ AbstractNativeApplication.java; service:apps/scheduler/ OmAppJobListener.java; service:jdbi3/ CollectionDAO.java; service:rdf/ RdfRepository.java; service:rdf/inference/ InferenceRuleService.java, InferenceRunInProgressException.java, InferenceRunSupersededException.java; service:search/ SearchRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:api/configuration/rdf/ inferenceMaterializationResult.json; schema:entity/applications/ app.json, appRunRecord.json; schema:entity/applications/configuration/internal/ rdfInferenceAppConfig.json; schema:system/ eventPublisherJob.json, indexingError.json

## RdfReindexAdmissionGuard.java
- 이 파일을 씀 (1): service:apps/bundles/rdf/ RdfIndexApp.java
- 이 파일이 씀 (6): service:/ Entity.java; service:apps/bundles/searchIndex/distributed/ IndexJobStatus.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ AppRepository.java, CollectionDAO.java, SearchReindexDAOs.java
- 쓰는 스키마 (2): schema:entity/applications/ app.json, appRunRecord.json

## RdfReindexRunLock.java
- 이 파일을 씀 (3): service:apps/bundles/rdf/ RdfIndexApp.java, RdfIndexRunRecovery.java; service:rdf/inference/ InferenceRunLock.java
- 이 파일이 씀 (1): service:jdbi3/ RdfInfraDAOs.java

## RdfReindexer.java
- 이 파일을 씀 (1): service:apps/bundles/rdf/ RdfIndexApp.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/rdf/ RdfBatchProcessor.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:rdf/ RdfIndexingFields.java; service:util/ EntityUtil.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (3): schema:system/ entityError.json, eventPublisherJob.json; schema:type/ include.json
