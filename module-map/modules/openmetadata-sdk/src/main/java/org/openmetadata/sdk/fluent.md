# openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent

SDK 의 엔티티별 유창한 API. Tables, Databases, Glossaries, Domains, DataContracts, Pages, Apps 등이 create, find, list, update, delete 와 CSV 내보내기를 제공한다.

## AIApplications.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ai/ AIApplicationService.java
- 쓰는 스키마 (3): schema:api/ai/ createAIApplication.json; schema:entity/ai/ aiApplication.json; schema:type/ entityReference.json

## AIGovernancePolicies.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/governance/ AIGovernancePolicyService.java
- 쓰는 스키마 (3): schema:api/ai/ createAIGovernancePolicy.json; schema:entity/ai/ aiGovernancePolicy.json; schema:type/ entityReference.json

## Announcements.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java
- 쓰는 스키마 (3): schema:api/feed/ createAnnouncement.json; schema:entity/feed/ announcement.json; schema:type/ entityHistory.json

## Apps.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpMethod.java, HttpClient.java
- 쓰는 스키마 (3): schema:entity/applications/ app.json, createAppRequest.json; schema:type/ entityReference.json

## Charts.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ ChartService.java
- 쓰는 스키마 (2): schema:api/data/ createChart.json; schema:entity/data/ chart.json

## Classifications.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/classification/ ClassificationService.java
- 쓰는 스키마 (2): schema:api/classification/ createClassification.json; schema:entity/classification/ classification.json

## Columns.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ tagLabel.json

## Containers.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/storages/ ContainerService.java
- 쓰는 스키마 (3): schema:api/data/ createContainer.json; schema:entity/data/ container.json; schema:type/ entityReference.json

## ContextFiles.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/drives/ ContextFileService.java
- 쓰는 스키마 (3): schema:api/data/ createContextFile.json; schema:entity/data/ contextFile.json; schema:type/ entityReference.json

## CustomProperties.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Glossaries.java, Tables.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, table.json

## DashboardDataModels.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ DashboardDataModelService.java
- 쓰는 스키마 (3): schema:api/data/ createDashboardDataModel.json; schema:entity/data/ dashboardDataModel.json, table.json

## DashboardServices.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ DashboardServiceBuilder.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/request/ DeleteRequest.java
- 쓰는 스키마 (2): schema:api/services/ createDashboardService.json; schema:entity/services/ dashboardService.json

## Dashboards.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createDashboard.json; schema:entity/data/ dashboard.json

## DataContracts.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/datacontracts/ DataContractService.java
- 쓰는 스키마 (8): schema:api/data/ createDataContract.json; schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/ dataContractResult.json; schema:type/ basic.json, contractExecutionStatus.json, entityReference.json, status.json

## DataProducts.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/domains/ DataProductService.java
- 쓰는 스키마 (2): schema:api/domains/ createDataProduct.json; schema:entity/domains/ dataProduct.json

## DatabaseSchemas.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections/ DatabaseSchemaCollection.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/databases/ DatabaseSchemaService.java
- 쓰는 스키마 (4): schema:api/data/ createDatabaseSchema.json; schema:entity/data/ databaseSchema.json; schema:type/ entityReference.json, tagLabel.json

## DatabaseServices.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ DatabaseServiceBuilder.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/request/ DeleteRequest.java
- 쓰는 스키마 (7): schema:api/services/ createDatabaseService.json; schema:entity/services/ databaseService.json; schema:entity/services/connections/database/ bigQueryConnection.json, mysqlConnection.json, postgresConnection.json, redshiftConnection.json, snowflakeConnection.json

## Databases.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/examples/ PureFluentAPIExample.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections/ DatabaseCollection.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (4): schema:api/data/ createDatabase.json; schema:entity/data/ database.json; schema:type/ entityReference.json, tagLabel.json

## Directories.java
- 이 파일이 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (3): schema:api/data/ createDirectory.json; schema:entity/data/ directory.json; schema:type/ entityReference.json

## Domains.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/domains/ DomainService.java
- 쓰는 스키마 (2): schema:api/domains/ createDomain.json; schema:entity/domains/ domain.json

## Files.java
- 이 파일을 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Glossaries.java, Metrics.java, StoredProcedures.java, Tables.java
- 이 파일이 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (4): schema:api/data/ createFile.json; schema:entity/data/ file.json, table.json; schema:type/ entityReference.json

## Folders.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/drives/ FolderService.java
- 쓰는 스키마 (3): schema:api/data/ createFolder.json; schema:entity/data/ folder.json; schema:type/ entityReference.json

## Glossaries.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ CustomProperties.java
- 이 파일이 씀 (9): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Files.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections/ GlossaryCollection.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/glossary/ GlossaryService.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/websocket/ WebSocketManager.java
- 쓰는 스키마 (4): schema:api/data/ createGlossary.json; schema:entity/data/ glossary.json; schema:type/ basic.json, csvImportResult.json

## GlossaryRelationTypes.java
- 이 파일이 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/system/ SystemSettingsService.java
- 쓰는 스키마 (2): schema:configuration/ glossaryTermRelationSettings.json; schema:type/ relationshipTypeUsage.json

## GlossaryTerms.java
- 이 파일이 씀 (8): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections/ GlossaryTermCollection.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/request/ BulkCreateRequest.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/glossary/ GlossaryTermService.java
- 쓰는 스키마 (4): schema:api/data/ createGlossaryTerm.json, glossaryTermRelationGraph.json; schema:entity/data/ glossaryTerm.json; schema:type/ tagLabel.json

## LLMServices.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/services/ LLMServiceService.java
- 쓰는 스키마 (3): schema:api/services/ createLLMService.json; schema:entity/services/ llmService.json; schema:type/ entityReference.json

## LineageAPI.java
- 이 파일이 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/lineage/ LineageAPI.java

## McpServers.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ai/ McpServerService.java
- 쓰는 스키마 (3): schema:api/ai/ createMcpServer.json; schema:entity/ai/ mcpServer.json; schema:type/ entityReference.json

## MessagingServices.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ MessagingServiceBuilder.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/request/ DeleteRequest.java
- 쓰는 스키마 (2): schema:api/services/ createMessagingService.json; schema:entity/services/ messagingService.json

## Metrics.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Files.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ MetricService.java
- 쓰는 스키마 (2): schema:api/data/ createMetric.json; schema:entity/data/ metric.json

## MlModelServices.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ MlModelServiceBuilder.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/request/ DeleteRequest.java
- 쓰는 스키마 (2): schema:api/services/ createMlModelService.json; schema:entity/services/ mlmodelService.json

## MlModels.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createMlModel.json; schema:entity/data/ mlmodel.json

## OpenLineage.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpMethod.java, RequestOptions.java

## Pages.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/knowledge/ PageService.java
- 쓰는 스키마 (5): schema:api/ voteRequest.json; schema:api/data/ createPage.json; schema:entity/data/ page.json; schema:type/ changeEvent.json, entityReference.json

## Personas.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/teams/ createPersona.json; schema:entity/teams/ persona.json

## PipelineServices.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ PipelineServiceBuilder.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/request/ DeleteRequest.java
- 쓰는 스키마 (2): schema:api/services/ createPipelineService.json; schema:entity/services/ pipelineService.json

## Pipelines.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListResponse.java, ListParams.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ PipelineService.java
- 쓰는 스키마 (2): schema:api/data/ createPipeline.json; schema:entity/data/ pipeline.json

## PromptTemplates.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ai/ PromptTemplateService.java
- 쓰는 스키마 (3): schema:api/ai/ createPromptTemplate.json; schema:entity/ai/ promptTemplate.json; schema:type/ entityReference.json

## Queries.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ QueryService.java
- 쓰는 스키마 (2): schema:api/data/ createQuery.json; schema:entity/data/ query.json

## Roles.java
- 이 파일이 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 쓰는 스키마 (2): schema:api/teams/ createRole.json; schema:entity/teams/ role.json

## SearchAPI.java
- 이 파일이 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/search/ SearchAPI.java

## SearchIndexes.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ SearchIndexService.java
- 쓰는 스키마 (2): schema:api/data/ createSearchIndex.json; schema:entity/data/ searchIndex.json

## Spreadsheets.java
- 이 파일이 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (3): schema:api/data/ createSpreadsheet.json; schema:entity/data/ spreadsheet.json; schema:type/ entityReference.json

## StorageServices.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ StorageServiceBuilder.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/request/ DeleteRequest.java
- 쓰는 스키마 (2): schema:api/services/ createStorageService.json; schema:entity/services/ storageService.json

## StoredProcedures.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Files.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/databases/ StoredProcedureService.java
- 쓰는 스키마 (2): schema:api/data/ createStoredProcedure.json; schema:entity/data/ storedProcedure.json

## Tables.java
- 이 파일을 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/examples/ PureFluentAPIExample.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ CustomProperties.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/wrappers/ FluentTable.java
- 이 파일이 씀 (8): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Files.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/wrappers/ FluentTable.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ TableService.java
- 쓰는 스키마 (4): schema:api/data/ createTable.json; schema:entity/data/ table.json; schema:tests/ customMetric.json; schema:type/ tagLabel.json

## Tags.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/classification/ TagService.java
- 쓰는 스키마 (2): schema:api/classification/ createTag.json; schema:entity/classification/ tag.json

## TaskFormSchemas.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java
- 쓰는 스키마 (2): schema:entity/feed/ taskFormSchema.json; schema:type/ entityHistory.json

## Tasks.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java
- 쓰는 스키마 (6): schema:api/tasks/ createTask.json, createTaskComment.json, resolveTask.json; schema:entity/tasks/ task.json; schema:type/ dataAccessRequestPayload.json, entityHistory.json

## Teams.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/examples/ PureFluentAPIExample.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections/ TeamCollection.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/teams/ TeamService.java
- 쓰는 스키마 (2): schema:api/teams/ createTeam.json; schema:entity/teams/ team.json

## TestCases.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/request/ BulkCreateRequest.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (4): schema:api/tests/ createTestCase.json; schema:entity/data/ table.json; schema:tests/ testCase.json; schema:type/ entityReference.json

## Topics.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets/ TopicService.java
- 쓰는 스키마 (2): schema:api/data/ createTopic.json; schema:entity/data/ topic.json

## Usage.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpMethod.java, HttpClient.java
- 쓰는 스키마 (2): schema:type/ dailyCount.json, entityUsage.json

## Users.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/examples/ PureFluentAPIExample.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections/ UserCollection.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common/ EntityRestorer.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/teams/ UserService.java
- 쓰는 스키마 (4): schema:api/teams/ createUser.json; schema:auth/ generateToken.json, jwtAuth.json; schema:entity/teams/ user.json

## Worksheets.java
- 이 파일이 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (3): schema:api/data/ createWorksheet.json; schema:entity/data/ worksheet.json; schema:type/ entityReference.json
