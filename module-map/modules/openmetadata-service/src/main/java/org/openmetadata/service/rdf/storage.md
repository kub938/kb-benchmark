# openmetadata-service/src/main/java/org/openmetadata/service/rdf/storage

RDF 저장소 구현. RdfStorageInterface 를 JenaFusekiStorage 와 QLeverStorage 가 구현하고, RdfStorageFactory 가 선택하며 회로 차단 시 RdfStorageCircuitOpenException 을 던진다.

## JenaFusekiStorage.java
- 이 파일을 씀 (2): service:rdf/storage/ QLeverStorage.java, RdfStorageFactory.java
- 이 파일이 씀 (6): service:rdf/ RdfWriteMode.java; service:rdf/storage/ RdfStorageCircuitOpenException.java, RdfStorageInterface.java; service:rdf/translator/ RdfPropertyMapper.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## QLeverStorage.java
- 이 파일이 씀 (2): service:rdf/storage/ JenaFusekiStorage.java, RdfStorageInterface.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## RdfStorageCircuitOpenException.java
- 이 파일을 씀 (1): service:rdf/storage/ JenaFusekiStorage.java

## RdfStorageFactory.java
- 이 파일을 씀 (2): service:rdf/ RdfRepository.java; service:rdf/sql2sparql/ SqlToSparqlService.java
- 이 파일이 씀 (2): service:rdf/storage/ JenaFusekiStorage.java, RdfStorageInterface.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## RdfStorageInterface.java
- 이 파일을 씀 (5): service:rdf/ RdfRepository.java; service:rdf/sql2sparql/ SqlToSparqlService.java; service:rdf/storage/ JenaFusekiStorage.java, QLeverStorage.java, RdfStorageFactory.java
- 이 파일이 씀 (1): service:rdf/ RdfWriteMode.java
