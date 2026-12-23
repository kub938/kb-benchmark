# openmetadata-service/src/main/java/org/openmetadata/service/rdf/rebuild

RDF 저장소 온라인 재구축. RdfDatasetManager 가 데이터셋 전환을, RdfRebuildStore 가 변경 저널과 잠금을, RebuildingRdfStorage 가 재구축 중 쓰기를 가로채 기록한다.

## RdfDatasetManager.java
- 이 파일을 씀 (3): service:apps/bundles/rdf/ RdfIndexApp.java; service:rdf/ RdfRepository.java; service:rdf/rebuild/ RebuildingRdfStorage.java
- 이 파일이 씀 (6): service:rdf/ RdfDatasetNames.java; service:rdf/rebuild/ RdfMutation.java, RdfRebuildStore.java, RebuildingRdfStorage.java; service:rdf/storage/ RdfStorageInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## RdfMutation.java
- 이 파일을 씀 (3): service:rdf/ OntologyActiveGraph.java; service:rdf/rebuild/ RdfDatasetManager.java, RebuildingRdfStorage.java
- 이 파일이 씀 (3): service:rdf/ RdfWriteMode.java; service:rdf/storage/ RdfPayloadTooLargeException.java, RdfStorageInterface.java

## RdfRebuildStore.java
- 이 파일을 씀 (2): service:rdf/ RdfRepository.java; service:rdf/rebuild/ RdfDatasetManager.java
- 이 파일이 씀 (1): service:rdf/storage/ RdfWriteOutcomeUnknownException.java

## RebuildingRdfStorage.java
- 이 파일을 씀 (1): service:rdf/rebuild/ RdfDatasetManager.java
- 이 파일이 씀 (5): service:rdf/ RdfWriteMode.java; service:rdf/rebuild/ RdfDatasetManager.java, RdfMutation.java; service:rdf/storage/ ForwardingRdfStorage.java, RdfStorageInterface.java
