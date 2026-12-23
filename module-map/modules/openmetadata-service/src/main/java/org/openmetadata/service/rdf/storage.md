# openmetadata-service/src/main/java/org/openmetadata/service/rdf/storage

RDF 저장소 백엔드. JenaFusekiStorage, QLeverStorage 가 RdfStorageInterface 를 구현하고 RdfWriteRetry, SerializedRdfPayload 가 쓰기 재시도와 크기 제한을 처리한다.

## ForwardingRdfStorage.java
- 이 파일을 씀 (3): service:rdf/ AssertedGraphTrackingRdfStorage.java; service:rdf/rebuild/ RebuildingRdfStorage.java; service:rdf/storage/ InferenceInvalidatingRdfStorage.java
- 이 파일이 씀 (2): service:rdf/ RdfWriteMode.java; service:rdf/storage/ RdfStorageInterface.java

## FusekiWriteCapabilities.java
- 이 파일을 씀 (1): service:rdf/storage/ JenaFusekiStorage.java

## InferenceInvalidatingRdfStorage.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java
- 이 파일이 씀 (4): service:rdf/ RdfWriteMode.java; service:rdf/inference/ InferenceDirtyMarker.java; service:rdf/storage/ ForwardingRdfStorage.java, RdfStorageInterface.java

## JenaFusekiStorage.java
- 이 파일을 씀 (4): service:rdf/agent/ AgentSparqlFailures.java; service:rdf/storage/ QLeverStorage.java, RdfStorageFactory.java, RdfWriteRetry.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ RdfGraphSerializer.java, RdfOwnedResources.java, RdfRepository.java, RdfSerializationFormat.java, RdfWriteMode.java, UnsupportedRdfSerializationException.java; service:rdf/storage/ FusekiWriteCapabilities.java, RdfStorageCircuitOpenException.java, RdfStorageInterface.java, RdfWriteOutcomeUnknownException.java, RdfWriteRetry.java, SerializedRdfPayload.java, UnionDefaultGraphProbe.java; service:rdf/translator/ RdfPropertyMapper.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## QLeverStorage.java
- 이 파일이 씀 (2): service:rdf/storage/ JenaFusekiStorage.java, RdfStorageInterface.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## RdfPayloadTooLargeException.java
- 이 파일을 씀 (3): service:rdf/ OntologyActiveGraph.java; service:rdf/rebuild/ RdfMutation.java; service:rdf/storage/ SerializedRdfPayload.java

## RdfStorageCircuitOpenException.java
- 이 파일을 씀 (3): service:rdf/agent/ AgentSparqlFailures.java; service:rdf/storage/ JenaFusekiStorage.java, RdfWriteRetry.java

## RdfStorageFactory.java
- 이 파일을 씀 (2): service:rdf/ RdfRepository.java; service:rdf/sql2sparql/ SqlToSparqlService.java
- 이 파일이 씀 (2): service:rdf/storage/ JenaFusekiStorage.java, RdfStorageInterface.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## RdfStorageInterface.java
- 이 파일을 씀 (15): service:apps/bundles/rdf/ RdfBatchProcessor.java; service:apps/bundles/rdf/sink/ RdfBulkSink.java; service:rdf/ AssertedGraphTrackingRdfStorage.java, OntologyActiveGraph.java, RdfRepository.java; service:rdf/rebuild/ RdfDatasetManager.java, RdfMutation.java, RebuildingRdfStorage.java; service:rdf/sql2sparql/ SqlToSparqlService.java; service:rdf/storage/ ForwardingRdfStorage.java, InferenceInvalidatingRdfStorage.java, JenaFusekiStorage.java, QLeverStorage.java, RdfStorageFactory.java, SerializedRdfPayload.java
- 이 파일이 씀 (1): service:rdf/ RdfWriteMode.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## RdfWriteOutcomeUnknownException.java
- 이 파일을 씀 (4): service:rdf/inference/ InferenceMaterializer.java; service:rdf/rebuild/ RdfRebuildStore.java; service:rdf/storage/ JenaFusekiStorage.java, RdfWriteRetry.java

## RdfWriteRetry.java
- 이 파일을 씀 (1): service:rdf/storage/ JenaFusekiStorage.java
- 이 파일이 씀 (3): service:rdf/storage/ JenaFusekiStorage.java, RdfStorageCircuitOpenException.java, RdfWriteOutcomeUnknownException.java

## SerializedRdfPayload.java
- 이 파일을 씀 (1): service:rdf/storage/ JenaFusekiStorage.java
- 이 파일이 씀 (2): service:rdf/storage/ RdfPayloadTooLargeException.java, RdfStorageInterface.java

## UnionDefaultGraphProbe.java
- 이 파일을 씀 (1): service:rdf/storage/ JenaFusekiStorage.java
