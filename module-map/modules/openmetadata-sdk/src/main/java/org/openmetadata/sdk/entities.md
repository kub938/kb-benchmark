# openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities

SDK 의 엔티티별 정적 래퍼. Table, Dashboard, Database, Glossary, Pipeline, Team, User 등의 create, retrieve, update, delete, list 를 EntityBase 의 기본 클라이언트로 호출한다.

## APICollection.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/apiservice/ APICollectionService.java

## APIEndpoint.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/apiservice/ APIEndpointService.java

## APIService.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/services/ APIServiceService.java

## Bot.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/bots/ BotService.java

## Chart.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (1): schema:api/data/ createChart.json

## Classification.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (1): schema:api/classification/ createClassification.json

## Container.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/storages/ ContainerService.java
- 쓰는 스키마 (1): schema:api/data/ createContainer.json

## Dashboard.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ DashboardService.java
- 쓰는 스키마 (1): schema:api/data/ createDashboard.json

## DashboardDataModel.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (1): schema:api/data/ createDashboardDataModel.json

## DashboardService.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (1): schema:api/services/ createDashboardService.json

## DataProduct.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/domains/ DataProductService.java

## Database.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/databases/ DatabaseService.java
- 쓰는 스키마 (1): schema:api/data/ createDatabase.json

## DatabaseSchema.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/databases/ DatabaseSchemaService.java
- 쓰는 스키마 (1): schema:api/data/ createDatabaseSchema.json

## DatabaseService.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (1): schema:api/services/ createDatabaseService.json

## Domain.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/domains/ DomainService.java
- 쓰는 스키마 (1): schema:api/domains/ createDomain.json

## EntityBase.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java

## EventSubscription.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/events/ EventSubscriptionService.java

## Glossary.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (1): schema:api/data/ createGlossary.json

## GlossaryTerm.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (1): schema:api/data/ createGlossaryTerm.json

## IngestionPipeline.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ingestion/ IngestionPipelineService.java

## MessagingService.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (1): schema:api/services/ createMessagingService.json

## MetadataService.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/services/ MetadataServiceService.java

## Metric.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ MetricService.java

## MlModel.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ MlModelService.java
- 쓰는 스키마 (1): schema:api/data/ createMlModel.json

## MlModelService.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (1): schema:api/services/ createMlModelService.json

## Pipeline.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ PipelineService.java
- 쓰는 스키마 (1): schema:api/data/ createPipeline.json

## PipelineService.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (1): schema:api/services/ createPipelineService.json

## Query.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ QueryService.java
- 쓰는 스키마 (1): schema:api/data/ createQuery.json

## Report.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java

## SearchIndex.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java
- 쓰는 스키마 (1): schema:api/data/ createSearchIndex.json

## SearchService.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/services/ SearchServiceService.java

## StorageService.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (1): schema:api/services/ createStorageService.json

## StoredProcedure.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/databases/ StoredProcedureService.java
- 쓰는 스키마 (1): schema:api/data/ createStoredProcedure.json

## Table.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ TableService.java
- 쓰는 스키마 (1): schema:api/data/ createTable.json

## Tag.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (1): schema:api/classification/ createTag.json

## Team.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/teams/ TeamService.java
- 쓰는 스키마 (1): schema:api/teams/ createTeam.json

## TestCase.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java

## TestDefinition.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java

## TestSuite.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadata.java, OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java

## Topic.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ TopicService.java
- 쓰는 스키마 (1): schema:api/data/ createTopic.json

## User.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/teams/ UserService.java
- 쓰는 스키마 (1): schema:api/teams/ createUser.json
