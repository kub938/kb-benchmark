# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/rdf

RDF 전체 재색인 앱. RdfIndexApp 이 엔티티를 읽어 RdfBatchProcessor 로 변환해 저장하고, RdfReindexRunLock 과 RdfIndexRunRecovery 가 중복 실행과 중단된 실행을 다룬다. RdfInferenceApp 은 추론 결과를 만든다.

## RdfAutoTune.java
- 이 파일을 씀 (1): service:apps/bundles/rdf/ RdfIndexApp.java
- 이 파일이 씀 (1): service:rdf/ RdfRepository.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## RdfBatchProcessor.java
- 이 파일을 씀 (3): service:apps/bundles/rdf/ RdfIndexApp.java, RdfReindexer.java; service:apps/bundles/rdf/sink/ RdfBulkSink.java
- 이 파일이 씀 (10): service:apps/bundles/rdf/ RdfIndexingRunContext.java; service:jdbi3/ CollectionDAO.java, CoreRelationshipDAOs.java; service:rdf/ RdfEntityLiveness.java, RdfRelationshipScope.java, RdfRepository.java; service:rdf/storage/ RdfStorageInterface.java, RdfStorageMaintenanceException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ glossaryTerm.json; schema:type/ entityLineage.json, entityRelationship.json, termRelation.json

## RdfIndexApp.java
- 이 파일을 씀 (2): service:apps/bundles/rdf/ RdfIndexRunRecovery.java, RdfInitialIndexRun.java
- 이 파일이 씀 (28): service:/ Entity.java; service:apps/ AbstractNativeApplication.java; service:apps/bundles/rdf/ RdfAutoTune.java, RdfBatchProcessor.java, RdfIndexingRunContext.java, RdfReindexAdmissionGuard.java, RdfReindexRunLock.java, RdfReindexer.java; service:apps/bundles/rdf/sink/ RdfBulkSink.java; service:apps/bundles/searchIndex/distributed/ ServerIdentityResolver.java; service:apps/scheduler/ AppScheduler.java, OmAppJobListener.java; service:exception/ AppException.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java; service:monitoring/ OntologyMetrics.java; service:rdf/ RdfBackgroundScheduler.java, RdfExcludedEntities.java, RdfProjectionHealth.java, RdfProjectionStateResolver.java, RdfRepository.java, RdfUpdater.java; service:rdf/rebuild/ RdfDatasetManager.java; service:rdf/storage/ CompactionResult.java, RdfStorageLowDiskException.java; service:search/ SearchRepository.java; service:socket/ WebSocketManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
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

## RdfInitialIndexRun.java
- 이 파일을 씀 (1): service:resources/apps/ AppResource.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:apps/ ApplicationHandler.java; service:apps/bundles/rdf/ RdfIndexApp.java; service:jdbi3/ CollectionDAO.java, TimeSeriesDAOs.java; service:rdf/ RdfRepository.java; service:search/ SearchRepository.java
- 쓰는 스키마 (2): schema:entity/applications/ app.json, appExtension.json

## RdfReindexAdmissionGuard.java
- 이 파일을 씀 (1): service:apps/bundles/rdf/ RdfIndexApp.java
- 이 파일이 씀 (6): service:/ Entity.java; service:apps/bundles/searchIndex/distributed/ IndexJobStatus.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ AppRepository.java, CollectionDAO.java, SearchReindexDAOs.java
- 쓰는 스키마 (2): schema:entity/applications/ app.json, appRunRecord.json

## RdfReindexRunLock.java
- 이 파일을 씀 (5): service:apps/bundles/rdf/ RdfIndexApp.java, RdfIndexRunRecovery.java; service:rdf/inference/ InferenceRunLock.java; service:rdf/maintenance/ RdfStorageMaintenanceService.java; service:rdf/rebuild/ RdfLiveWritePause.java
- 이 파일이 씀 (1): service:jdbi3/ RdfInfraDAOs.java

## RdfReindexer.java
- 이 파일을 씀 (1): service:apps/bundles/rdf/ RdfIndexApp.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/rdf/ RdfBatchProcessor.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:rdf/ RdfIndexingFields.java, RdfQualityEvidence.java; service:util/ EntityUtil.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (3): schema:system/ entityError.json, eventPublisherJob.json; schema:type/ include.json
