# openmetadata-service/src/main/java/org/openmetadata/service/rdf/rebuild

RDF 온라인 재구축. RdfDatasetManager 가 데이터셋 세대와 전환을 관리하고, RdfRebuildStore 와 RdfMutation 이 변경을 기록하며 RdfLiveWritePause 가 쓰기를 일시 중지한다.

## RdfDatasetManager.java
- 이 파일을 씀 (4): service:apps/bundles/rdf/ RdfIndexApp.java; service:rdf/ RdfRepository.java; service:rdf/rebuild/ RdfLiveWritePause.java, RebuildingRdfStorage.java
- 이 파일이 씀 (9): service:rdf/ RdfDatasetNames.java; service:rdf/rebuild/ RdfMutation.java, RdfRebuildStore.java, RdfWriteDelivery.java, RebuildingRdfStorage.java, ReleaseGraphs.java; service:rdf/storage/ CompactionResult.java, RdfStorageInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## RdfLiveWritePause.java
- 이 파일을 씀 (3): service:rdf/ RdfLiveWriteStore.java, RdfRepository.java; service:rdf/rebuild/ RdfRebuildStore.java
- 이 파일이 씀 (6): service:apps/bundles/rdf/ RdfReindexRunLock.java; service:jdbi3/ RdfInfraDAOs.java; service:rdf/ RdfBackgroundScheduler.java; service:rdf/rebuild/ RdfDatasetManager.java, RdfWriteDelivery.java; service:rdf/storage/ RdfStorageMaintenanceException.java

## RdfMutation.java
- 이 파일을 씀 (2): service:rdf/rebuild/ RdfDatasetManager.java, RebuildingRdfStorage.java
- 이 파일이 씀 (5): service:rdf/ RdfWriteMode.java; service:rdf/rebuild/ ReleaseGraphs.java; service:rdf/storage/ RdfEntityWriteStrategy.java, RdfPayloadTooLargeException.java, RdfStorageInterface.java

## RdfRebuildStore.java
- 이 파일을 씀 (2): service:rdf/ RdfRepository.java; service:rdf/rebuild/ RdfDatasetManager.java
- 이 파일이 씀 (3): service:rdf/rebuild/ RdfLiveWritePause.java, RdfWriteDelivery.java; service:rdf/storage/ RdfWriteOutcomeUnknownException.java

## RdfWriteDelivery.java
- 이 파일을 씀 (6): service:rdf/ RdfRepository.java, RdfUpdater.java; service:rdf/rebuild/ RdfDatasetManager.java, RdfLiveWritePause.java, RdfRebuildStore.java, RebuildingRdfStorage.java

## RebuildingRdfStorage.java
- 이 파일을 씀 (1): service:rdf/rebuild/ RdfDatasetManager.java
- 이 파일이 씀 (9): service:rdf/ RdfWriteMode.java; service:rdf/rebuild/ RdfDatasetManager.java, RdfMutation.java, RdfWriteDelivery.java; service:rdf/storage/ CompactionResult.java, ForwardingRdfStorage.java, RdfEntityWriteResult.java, RdfEntityWriteStrategy.java, RdfStorageInterface.java

## ReleaseGraphs.java
- 이 파일을 씀 (2): service:rdf/rebuild/ RdfDatasetManager.java, RdfMutation.java
