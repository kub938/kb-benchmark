# openmetadata-service/src/main/java/org/openmetadata/service/resources/rdf

RDF 지식 그래프 REST API. RdfResource 가 엔티티 RDF 변환, 그래프 탐색, SPARQL 질의를 처리하고 RdfSqlResource 가 SQL 을 SPARQL 로 번역해 실행한다.

## RdfResource.java
- 이 파일이 씀 (7): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:rdf/ RdfRepository.java; service:rdf/semantic/ SemanticSearchEngine.java; service:resources/ Collection.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:api/rdf/ sparqlQuery.json
- API (1): ui:rest/ rdfAPI.ts

## RdfSqlResource.java
- 이 파일이 씀 (4): service:/ OpenMetadataApplicationConfig.java; service:rdf/sql2sparql/ SqlToSparqlService.java; service:resources/ Collection.java; service:security/ Authorizer.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json
