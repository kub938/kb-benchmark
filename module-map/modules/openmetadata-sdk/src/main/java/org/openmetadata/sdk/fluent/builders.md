# openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders

엔티티 생성용 fluent builder. TableBuilder, DatabaseBuilder, TestCaseBuilder, PipelineBuilder 등이 name, description 을 받아 build, create, createOrUpdate 를 한다.

## ChartBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/data/ createChart.json; schema:entity/data/ chart.json

## ClassificationBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/classification/ createClassification.json; schema:entity/classification/ classification.json

## ColumnBuilder.java
- 이 파일을 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ TableBuilder.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/wrappers/ FluentTable.java
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ tagLabel.json

## ContainerBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/data/ createContainer.json; schema:entity/data/ container.json

## DashboardBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/data/ createDashboard.json; schema:entity/data/ dashboard.json

## DashboardDataModelBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/data/ createDashboardDataModel.json; schema:entity/data/ dashboardDataModel.json

## DashboardServiceBuilder.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ DashboardServices.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/services/ createDashboardService.json; schema:entity/services/ dashboardService.json

## DataProductBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/domains/ createDataProduct.json; schema:entity/domains/ dataProduct.json

## DatabaseBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (4): schema:api/data/ createDatabase.json; schema:entity/data/ database.json; schema:entity/services/ databaseService.json; schema:type/ entityReference.json

## DatabaseSchemaBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (4): schema:api/data/ createDatabaseSchema.json; schema:entity/data/ database.json, databaseSchema.json; schema:type/ entityReference.json

## DatabaseServiceBuilder.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ DatabaseServices.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (7): schema:api/services/ createDatabaseService.json; schema:entity/services/ databaseService.json; schema:entity/services/connections/database/ bigQueryConnection.json, mysqlConnection.json, postgresConnection.json, redshiftConnection.json, snowflakeConnection.json

## DomainBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/domains/ createDomain.json; schema:entity/domains/ domain.json

## GlossaryBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/data/ createGlossary.json; schema:entity/data/ glossary.json

## GlossaryTermBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/data/ createGlossaryTerm.json; schema:entity/data/ glossaryTerm.json

## MessagingServiceBuilder.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ MessagingServices.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/services/ createMessagingService.json; schema:entity/services/ messagingService.json

## MetricBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/data/ createMetric.json; schema:entity/data/ metric.json

## MlModelBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/data/ createMlModel.json; schema:entity/data/ mlmodel.json

## MlModelServiceBuilder.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ MlModelServices.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/services/ createMlModelService.json; schema:entity/services/ mlmodelService.json

## PipelineBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (5): schema:api/data/ createPipeline.json; schema:entity/data/ pipeline.json; schema:entity/services/ pipelineService.json; schema:type/ entityReference.json, lifeCycle.json

## PipelineServiceBuilder.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ PipelineServices.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/services/ createPipelineService.json; schema:entity/services/ pipelineService.json

## QueryBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/data/ createQuery.json; schema:entity/data/ query.json

## SearchIndexBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/data/ createSearchIndex.json; schema:entity/data/ searchIndex.json

## StorageServiceBuilder.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ StorageServices.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/services/ createStorageService.json; schema:entity/services/ storageService.json

## StoredProcedureBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/data/ createStoredProcedure.json; schema:entity/data/ storedProcedure.json

## TableBuilder.java
- 이 파일이 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ ColumnBuilder.java
- 쓰는 스키마 (6): schema:api/data/ createTable.json; schema:entity/data/ databaseSchema.json, table.json; schema:entity/teams/ user.json; schema:type/ entityReference.json, tagLabel.json

## TagBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/classification/ createTag.json; schema:entity/classification/ tag.json

## TeamBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/teams/ createTeam.json; schema:entity/teams/ team.json

## TestCaseBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (4): schema:api/tests/ createTestCase.json; schema:entity/data/ table.json; schema:tests/ testCase.json; schema:type/ entityReference.json

## TestDefinitionBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/tests/ createTestDefinition.json; schema:tests/ testDefinition.json

## TestSuiteBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/tests/ createTestSuite.json; schema:tests/ testSuite.json

## TopicBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/data/ createTopic.json; schema:entity/data/ topic.json

## UserBuilder.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/teams/ createUser.json; schema:entity/teams/ user.json
