# openmetadata-service/src/main/java/org/openmetadata/service/rdf/storage

RDF 저장소 구현. JenaFusekiStorage 와 QLeverStorage 가 엔티티와 관계를 쓰고 SPARQL 을 실행하며, RdfEntityWritePlanner 가 차이만 쓸 계획을 세우고 FusekiCompaction 이 압축한다.

## ChunkedGraphReplace.java
- 이 파일을 씀 (2): service:rdf/ AssertedOnlyQueries.java; service:rdf/storage/ JenaFusekiStorage.java
- 이 파일이 씀 (1): service:rdf/storage/ RdfPayloadTooLargeException.java

## CompactionResult.java
- 이 파일을 씀 (9): service:apps/bundles/rdf/ RdfIndexApp.java; service:rdf/ RdfRepository.java; service:rdf/maintenance/ RdfStorageMaintenanceService.java; service:rdf/rebuild/ RdfDatasetManager.java, RebuildingRdfStorage.java; service:rdf/storage/ ForwardingRdfStorage.java, FusekiCompaction.java, JenaFusekiStorage.java, RdfStorageInterface.java

## ForwardingRdfStorage.java
- 이 파일을 씀 (3): service:rdf/ AssertedGraphTrackingRdfStorage.java; service:rdf/rebuild/ RebuildingRdfStorage.java; service:rdf/storage/ InferenceInvalidatingRdfStorage.java
- 이 파일이 씀 (7): service:rdf/ RdfWriteMode.java; service:rdf/storage/ CompactionResult.java, RdfEntityWriteResult.java, RdfEntityWriteStrategy.java, RdfStorageInterface.java, StorageFacts.java; service:security/listaccess/ AccessScope.java

## FusekiCompaction.java
- 이 파일을 씀 (1): service:rdf/storage/ JenaFusekiStorage.java
- 이 파일이 씀 (3): service:rdf/storage/ CompactionResult.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## FusekiWriteCapabilities.java
- 이 파일을 씀 (1): service:rdf/storage/ JenaFusekiStorage.java
- 이 파일이 씀 (1): service:rdf/storage/ RdfStorageUnsupportedException.java

## InferenceInvalidatingRdfStorage.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java
- 이 파일이 씀 (6): service:rdf/ RdfWriteMode.java; service:rdf/inference/ InferenceDirtyMarker.java; service:rdf/storage/ ForwardingRdfStorage.java, RdfEntityWriteResult.java, RdfEntityWriteStrategy.java, RdfStorageInterface.java

## JenaFusekiStorage.java
- 이 파일을 씀 (6): service:rdf/agent/ AgentSparqlFailures.java; service:rdf/storage/ QLeverStorage.java, RdfEntityScope.java, RdfEntityWritePlanner.java, RdfStorageFactory.java, RdfWriteRetry.java
- 이 파일이 씀 (30): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:monitoring/ OntologyMetrics.java; service:rdf/ KnowledgeGraphAccess.java, RdfGraphSerializer.java, RdfRepository.java, RdfSerializationFormat.java, RdfWriteMode.java, UnsupportedRdfSerializationException.java; service:rdf/storage/ ChunkedGraphReplace.java, CompactionResult.java, FusekiCompaction.java, FusekiWriteCapabilities.java, RdfEntityScope.java, RdfEntityWritePlanner.java, RdfEntityWriteResult.java, RdfEntityWriteStrategy.java, RdfStorageCircuitOpenException.java, RdfStorageInterface.java, RdfStorageLowDiskException.java, RdfStorageMaintenanceException.java, RdfStorageUnsupportedException.java, RdfWriteOutcomeUnknownException.java, RdfWriteRetry.java, SerializedRdfPayload.java, StorageFacts.java, UnionDefaultGraphProbe.java; service:security/listaccess/ AccessScope.java, ListAccess.java, PushdownPlan.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/configuration/ rdfConfiguration.json; schema:entity/policies/accessControl/ resourceDescriptor.json

## QLeverStorage.java
- 이 파일이 씀 (4): service:rdf/storage/ JenaFusekiStorage.java, RdfEntityWriteResult.java, RdfEntityWriteStrategy.java, RdfStorageInterface.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## RdfEntityDifference.java
- 이 파일을 씀 (1): service:rdf/storage/ RdfEntityWritePlanner.java

## RdfEntityScope.java
- 이 파일을 씀 (2): service:rdf/storage/ JenaFusekiStorage.java, RdfEntityWritePlanner.java
- 이 파일이 씀 (4): service:rdf/ RdfOwnedResources.java, RdfRepository.java; service:rdf/storage/ JenaFusekiStorage.java; service:rdf/translator/ RdfPropertyMapper.java

## RdfEntityWritePlanner.java
- 이 파일을 씀 (1): service:rdf/storage/ JenaFusekiStorage.java
- 이 파일이 씀 (5): service:rdf/storage/ JenaFusekiStorage.java, RdfEntityDifference.java, RdfEntityScope.java, RdfEntityWriteResult.java, RdfEntityWriteStrategy.java

## RdfEntityWriteResult.java
- 이 파일을 씀 (8): service:rdf/ AssertedGraphTrackingRdfStorage.java; service:rdf/rebuild/ RebuildingRdfStorage.java; service:rdf/storage/ ForwardingRdfStorage.java, InferenceInvalidatingRdfStorage.java, JenaFusekiStorage.java, QLeverStorage.java, RdfEntityWritePlanner.java, RdfStorageInterface.java

## RdfEntityWriteStrategy.java
- 이 파일을 씀 (9): service:rdf/ AssertedGraphTrackingRdfStorage.java; service:rdf/rebuild/ RdfMutation.java, RebuildingRdfStorage.java; service:rdf/storage/ ForwardingRdfStorage.java, InferenceInvalidatingRdfStorage.java, JenaFusekiStorage.java, QLeverStorage.java, RdfEntityWritePlanner.java, RdfStorageInterface.java

## RdfPayloadTooLargeException.java
- 이 파일을 씀 (3): service:rdf/rebuild/ RdfMutation.java; service:rdf/storage/ ChunkedGraphReplace.java, SerializedRdfPayload.java

## RdfStorageCircuitOpenException.java
- 이 파일을 씀 (3): service:rdf/agent/ AgentSparqlFailures.java; service:rdf/storage/ JenaFusekiStorage.java, RdfWriteRetry.java

## RdfStorageFactory.java
- 이 파일을 씀 (2): service:rdf/ RdfRepository.java; service:rdf/sql2sparql/ SqlToSparqlService.java
- 이 파일이 씀 (2): service:rdf/storage/ JenaFusekiStorage.java, RdfStorageInterface.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## RdfStorageInterface.java
- 이 파일을 씀 (15): service:apps/bundles/rdf/ RdfBatchProcessor.java; service:apps/bundles/rdf/sink/ RdfBulkSink.java; service:rdf/ AssertedGraphTrackingRdfStorage.java, OntologyActiveGraph.java, RdfRepository.java; service:rdf/rebuild/ RdfDatasetManager.java, RdfMutation.java, RebuildingRdfStorage.java; service:rdf/sql2sparql/ SqlToSparqlService.java; service:rdf/storage/ ForwardingRdfStorage.java, InferenceInvalidatingRdfStorage.java, JenaFusekiStorage.java, QLeverStorage.java, RdfStorageFactory.java, SerializedRdfPayload.java
- 이 파일이 씀 (8): service:rdf/ KnowledgeGraphAccess.java, RdfWriteMode.java; service:rdf/storage/ CompactionResult.java, RdfEntityWriteResult.java, RdfEntityWriteStrategy.java, RdfStorageUnsupportedException.java, StorageFacts.java; service:security/listaccess/ AccessScope.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## RdfStorageLowDiskException.java
- 이 파일을 씀 (3): service:apps/bundles/rdf/ RdfIndexApp.java; service:rdf/storage/ JenaFusekiStorage.java, RdfStorageMaintenanceException.java
- 이 파일이 씀 (1): service:rdf/storage/ RdfStorageMaintenanceException.java

## RdfStorageMaintenanceException.java
- 이 파일을 씀 (7): service:apps/bundles/rdf/ RdfBatchProcessor.java; service:exception/ RdfStorageMaintenanceExceptionMapper.java; service:rdf/ RdfLiveWriteStore.java, RdfRepository.java; service:rdf/rebuild/ RdfLiveWritePause.java; service:rdf/storage/ JenaFusekiStorage.java, RdfStorageLowDiskException.java
- 이 파일이 씀 (1): service:rdf/storage/ RdfStorageLowDiskException.java

## RdfStorageUnsupportedException.java
- 이 파일을 씀 (5): service:rdf/ RdfLiveWriteStore.java, RdfRepository.java; service:rdf/storage/ FusekiWriteCapabilities.java, JenaFusekiStorage.java, RdfStorageInterface.java

## RdfWriteOutcomeUnknownException.java
- 이 파일을 씀 (3): service:rdf/rebuild/ RdfRebuildStore.java; service:rdf/storage/ JenaFusekiStorage.java, RdfWriteRetry.java

## RdfWriteRetry.java
- 이 파일을 씀 (1): service:rdf/storage/ JenaFusekiStorage.java
- 이 파일이 씀 (3): service:rdf/storage/ JenaFusekiStorage.java, RdfStorageCircuitOpenException.java, RdfWriteOutcomeUnknownException.java

## SerializedRdfPayload.java
- 이 파일을 씀 (1): service:rdf/storage/ JenaFusekiStorage.java
- 이 파일이 씀 (2): service:rdf/storage/ RdfPayloadTooLargeException.java, RdfStorageInterface.java

## StorageFacts.java
- 이 파일을 씀 (5): service:rdf/ RdfRepository.java; service:rdf/maintenance/ RdfStorageMaintenanceService.java; service:rdf/storage/ ForwardingRdfStorage.java, JenaFusekiStorage.java, RdfStorageInterface.java

## UnionDefaultGraphProbe.java
- 이 파일을 씀 (1): service:rdf/storage/ JenaFusekiStorage.java
