# openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/databases

SDK 의 데이터베이스 계열 서비스. DatabaseService, DatabaseSchemaService(프로파일러 설정), StoredProcedureService 가 엔티티 호출을 맡는다.

## DatabaseSchemaService.java
- 이 파일을 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ DatabaseSchema.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ DatabaseSchemas.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ DatabaseSchemaBuilder.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createDatabaseSchema.json; schema:entity/data/ databaseSchema.json

## DatabaseService.java
- 이 파일을 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Database.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createDatabase.json; schema:entity/data/ database.json

## StoredProcedureService.java
- 이 파일을 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ StoredProcedure.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ StoredProcedures.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ StoredProcedureBuilder.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createStoredProcedure.json; schema:entity/data/ storedProcedure.json
