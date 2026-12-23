# openmetadata-service/src/main/java/org/openmetadata/service/rdf/maintenance

RDF 저장소 유지보수. RdfStorageMaintenanceService 가 Fuseki 데이터셋을 일정 주기로 압축하고, 디스크 여유가 부족하면 긴급 압축을 실행한다.

## RdfStorageMaintenanceService.java
- 이 파일을 씀 (1): service:rdf/ RdfUpdater.java
- 이 파일이 씀 (9): service:apps/bundles/rdf/ RdfReindexRunLock.java; service:jdbi3/ RdfInfraDAOs.java; service:monitoring/ OntologyMetrics.java; service:rdf/ RdfBackgroundScheduler.java, RdfLiveWriteStore.java, RdfRepository.java; service:rdf/inference/ InferenceRunLock.java; service:rdf/storage/ CompactionResult.java, StorageFacts.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json
