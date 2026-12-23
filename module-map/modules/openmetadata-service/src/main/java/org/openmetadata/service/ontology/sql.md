# openmetadata-service/src/main/java/org/openmetadata/service/ontology/sql

온톨로지 바인딩용 SQL 생성 보조. TypedStatement 와 TypedValues 가 값과 SQL 문을 분리하고, SqlEngineFamily 가 DB 엔진별 이름과 인용 방식을 처리한다.

## BoundStatement.java
- 이 파일을 씀 (1): service:ontology/sql/ SqlEngineFamily.java
- 이 파일이 씀 (1): service:ontology/sql/ TypedValue.java

## FinishedStatement.java
- 이 파일을 씀 (4): service:ontology/ OntologyStatementService.java, OntologyConceptSqlGenerator.java, OntologyShapeCheckAnswer.java; service:ontology/sql/ SqlEngineFamily.java

## OntologySqlReservedWords.java
- 이 파일을 씀 (1): service:ontology/sql/ SqlEngineFamily.java

## ParsedValue.java
- 이 파일을 씀 (4): service:ontology/sql/ SqlEngineFamily.java, TypedStatement.java, TypedValue.java, TypedValues.java

## SqlEngineFamily.java
- 이 파일을 씀 (7): service:ontology/ OntologyCheckGates.java, OntologyCheckProbe.java, OntologyConceptSqlGenerator.java, OntologyHeldDatatypes.java, OntologyShapeCheckAnswer.java, OntologyShapeCheckSql.java, OntologyStatementService.java
- 이 파일이 씀 (8): service:exception/ BadRequestException.java; service:ontology/sql/ BoundStatement.java, FinishedStatement.java, OntologySqlReservedWords.java, ParsedValue.java, TypedStatement.java, TypedValue.java, TypedValues.java
- 쓰는 스키마 (2): schema:api/data/ ontologyConceptQuery.json; schema:entity/data/ table.json

## TypedRowFilter.java
- 이 파일을 씀 (8): service:ontology/ OntologyCheckGates.java, OntologyCheckProbe.java, OntologyConceptSqlGenerator.java, OntologyRecordMapping.java, OntologyTableBindingChecks.java, OntologyTableMapping.java, OntologyShapeCheckSql.java; service:ontology/sql/ TypedValues.java
- 이 파일이 씀 (2): service:ontology/sql/ TypedStatement.java, TypedValue.java
- 쓰는 스키마 (1): schema:type/ ontologyConceptBindings.json

## TypedStatement.java
- 이 파일을 씀 (6): service:ontology/ OntologyConceptSqlGenerator.java, OntologySelectText.java, OntologyShapeCheckSql.java, OntologyStatementProjection.java; service:ontology/sql/ SqlEngineFamily.java, TypedRowFilter.java
- 이 파일이 씀 (4): service:exception/ BadRequestException.java; service:ontology/sql/ ParsedValue.java, TypedValue.java, TypedValues.java

## TypedValue.java
- 이 파일을 씀 (8): service:ontology/ OntologyCheckProbe.java, OntologyConceptSqlGenerator.java, OntologyShapeValueRules.java; service:ontology/sql/ BoundStatement.java, SqlEngineFamily.java, TypedRowFilter.java, TypedStatement.java, TypedValues.java
- 이 파일이 씀 (1): service:ontology/sql/ ParsedValue.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## TypedValues.java
- 이 파일을 씀 (7): service:ontology/ OntologyBindingRules.java, OntologyConceptSqlGenerator.java, OntologyShapeValueRules.java, OntologyTableBindingChecks.java, OntologyTableMappingRules.java; service:ontology/sql/ SqlEngineFamily.java, TypedStatement.java
- 이 파일이 씀 (4): service:exception/ BadRequestException.java; service:ontology/sql/ ParsedValue.java, TypedRowFilter.java, TypedValue.java
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ ontologyConceptBindings.json
