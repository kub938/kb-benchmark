# openmetadata-service/src/main/java/org/openmetadata/service/rdf/sql2sparql

SQL 을 SPARQL 로 바꾸는 모듈. SqlToSparqlTranslator 가 SQL 을 파싱하고 SparqlBuilder 가 쿼리를 만들며, SqlMappingContext 가 테이블과 컬럼 매핑을 갖고 SqlToSparqlService 가 실행한다.

## SparqlBuilder.java
- 이 파일을 씀 (1): service:rdf/sql2sparql/ SqlToSparqlTranslator.java
- 이 파일이 씀 (2): service:exception/ BadRequestException.java; service:rdf/sql2sparql/ SqlMappingContext.java

## SqlMappingContext.java
- 이 파일을 씀 (3): service:rdf/sql2sparql/ SparqlBuilder.java, SqlToSparqlService.java, SqlToSparqlTranslator.java

## SqlToSparqlService.java
- 이 파일을 씀 (1): service:resources/rdf/ RdfSqlResource.java
- 이 파일이 씀 (5): service:rdf/sql2sparql/ SqlMappingContext.java, SqlToSparqlTranslator.java; service:rdf/storage/ RdfStorageFactory.java, RdfStorageInterface.java; service:security/listaccess/ AccessScope.java
- 쓰는 스키마 (1): schema:api/configuration/ rdfConfiguration.json

## SqlToSparqlTranslator.java
- 이 파일을 씀 (1): service:rdf/sql2sparql/ SqlToSparqlService.java
- 이 파일이 씀 (3): service:exception/ BadRequestException.java; service:rdf/sql2sparql/ SparqlBuilder.java, SqlMappingContext.java
