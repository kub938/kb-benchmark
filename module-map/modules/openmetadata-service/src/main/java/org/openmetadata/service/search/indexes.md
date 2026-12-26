# openmetadata-service/src/main/java/org/openmetadata/service/search/indexes

엔티티를 검색 문서로 바꾸는 인덱스 클래스 모음. TableIndex, DashboardIndex, GlossaryTermIndex 등이 buildSearchIndexDocInternal 로 문서를 만들고 LineageIndex, DocBuildContext, AIContextIndex 가 공통 필드를 더한다.

## AIContextIndex.java
- 이 파일을 씀 (2): service:search/indexes/ SearchIndex.java, TableIndex.java
- 이 파일이 씀 (3): service:aicontext/ AIContextBuilder.java; service:search/indexes/ SearchIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## AIGovernanceIndexProjection.java
- 이 파일을 씀 (3): service:search/indexes/ AiApplicationIndex.java, LlmModelIndex.java, McpServerIndex.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## APICollectionIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/indexes/ TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/data/ apiCollection.json

## APIEndpointIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (6): service:/ Entity.java; service:search/indexes/ DataAssetIndex.java, SchemaFieldFlattener.java, SearchIndex.java, TaggableIndex.java; service:search/models/ FlattenSchemaField.java
- 쓰는 스키마 (2): schema:entity/data/ apiEndpoint.json; schema:type/ tagLabel.json

## APIServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java

## AggregatedCostAnalysisReportDataIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/indexes/ SearchIndex.java
- 쓰는 스키마 (1): schema:analytics/ reportData.json

## AiApplicationIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/indexes/ AIGovernanceIndexProjection.java, LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/ai/ aiApplication.json

## AiFrameworkControlIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/indexes/ TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/ai/ aiFrameworkControl.json

## AiGovernanceFrameworkIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/indexes/ TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/ai/ aiGovernanceFramework.json

## AiGovernancePolicyIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/ai/ aiGovernancePolicy.json

## AiSkillIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/ai/ aiSkill.json

## AuditReportIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/indexes/ TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/ai/ auditReport.json

## ChartIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/data/ chart.json

## ClassificationIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/indexes/ SearchIndex.java
- 쓰는 스키마 (1): schema:entity/classification/ classification.json

## ColumnIndex.java
- 이 파일을 씀 (5): service:search/indexes/ ContainerIndex.java, DashboardDataModelIndex.java, FileIndex.java, TableIndex.java, WorksheetIndex.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/ SearchFieldLimits.java; service:search/indexes/ SearchIndex.java; service:search/models/ FlattenColumn.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ColumnsEntityInterface.java, EntityInterface.java
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ tagLabel.json

## ColumnSearchIndex.java
- 이 파일을 씀 (4): service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, OpenSearchBulkSink.java; service:search/ SearchRepository.java; service:search/indexes/ TableIndex.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:search/ ParseTags.java, SearchFieldLimits.java, SearchIndexUtils.java; service:search/indexes/ SearchIndex.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ tagLabel.json

## ContainerIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (7): service:/ Entity.java; service:search/ EntityBuilderConstant.java, SearchIndexUtils.java; service:search/indexes/ ColumnIndex.java, DataAssetIndex.java, SearchIndex.java; service:search/models/ FlattenColumn.java
- 쓰는 스키마 (2): schema:entity/data/ container.json; schema:type/ tagLabel.json

## ContextFileIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ MemoryExtractionState.java; service:jdbi3/ ContextFileRepository.java; service:search/indexes/ ContextMemoryIndex.java, SearchIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/data/ contextFile.json

## ContextMemoryIndex.java
- 이 파일을 씀 (16): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java; service:context/center/ SemanticMemoryDuplicateFinder.java; service:search/ SearchIndexFactory.java, SearchRepository.java; service:search/elasticsearch/ ElasticSearchSearchManager.java, ElasticSearchSourceBuilderFactory.java; service:search/indexes/ ContextFileIndex.java; service:search/opensearch/ OpenSearchSearchManager.java, OpenSearchSourceBuilderFactory.java; service:search/security/ ContextMemorySearchVisibility.java; service:search/vector/ AbstractVectorIndexService.java, ChunkSetStore.java, VectorDocBuilder.java, VectorMemoryAdmission.java, VectorSearchMemoryAccess.java, VectorSearchQueryBuilder.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ MemorySourceDisclosure.java; service:jdbi3/ ContextMemoryRepository.java; service:search/indexes/ SearchIndex.java, TaggableIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ entityReference.json

## DashboardDataModelIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (7): service:/ Entity.java; service:search/ EntityBuilderConstant.java, SearchIndexUtils.java; service:search/indexes/ ColumnIndex.java, DataAssetIndex.java, SearchIndex.java; service:search/models/ FlattenColumn.java
- 쓰는 스키마 (2): schema:entity/data/ dashboardDataModel.json; schema:type/ tagLabel.json

## DashboardIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ DataAssetIndex.java, SearchIndex.java
- 쓰는 스키마 (1): schema:entity/data/ dashboard.json

## DashboardServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/services/ dashboardService.json

## DataAssetIndex.java
- 이 파일을 씀 (14): service:search/indexes/ APIEndpointIndex.java, ContainerIndex.java, DashboardDataModelIndex.java, DashboardIndex.java, DirectoryIndex.java, FileIndex.java, MlModelIndex.java, PipelineIndex.java, SearchEntityIndex.java, SpreadsheetIndex.java, StoredProcedureIndex.java, TableIndex.java, TopicIndex.java, WorksheetIndex.java
- 이 파일이 씀 (3): service:search/indexes/ LineageIndex.java, ServiceBackedIndex.java, TaggableIndex.java

## DataContractIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/indexes/ SearchIndex.java
- 쓰는 스키마 (1): schema:entity/data/ dataContract.json

## DataProductIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/indexes/ LineageIndex.java, SearchIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/domains/ dataProduct.json

## DatabaseIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ TaggableIndex.java, SearchIndex.java
- 쓰는 스키마 (1): schema:entity/data/ database.json

## DatabaseSchemaIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ TaggableIndex.java, SearchIndex.java
- 쓰는 스키마 (1): schema:entity/data/ databaseSchema.json

## DatabaseServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/services/ databaseService.json

## DirectoryIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ DataAssetIndex.java, SearchIndex.java
- 쓰는 스키마 (1): schema:entity/data/ directory.json

## DocBuildContext.java
- 이 파일을 씀 (10): service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, OpenSearchBulkSink.java; service:search/ SearchRepository.java; service:search/indexes/ LineageIndex.java, OntologyTermIndex.java, SearchIndex.java, ServiceBackedIndex.java, TestCaseIndex.java, TestSuiteIndex.java; service:workflows/searchIndex/ ReindexingUtil.java
- 쓰는 스키마 (2): schema:api/lineage/ esLineageData.json; schema:type/ basic.json

## DomainIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/indexes/ LineageIndex.java, SearchIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/domains/ domain.json

## DriveServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (5): service:/ Entity.java; service:search/indexes/ LineageIndex.java, SearchIndex.java, ServiceBackedIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/services/ driveService.json

## EntityReportDataIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ SearchIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:analytics/ reportData.json

## FileIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (5): service:/ Entity.java; service:search/indexes/ ColumnIndex.java, DataAssetIndex.java, SearchIndex.java; service:search/models/ FlattenColumn.java
- 쓰는 스키마 (2): schema:entity/data/ file.json; schema:type/ tagLabel.json

## FolderIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ SearchIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/data/ folder.json

## GlossaryIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/indexes/ TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/data/ glossary.json

## GlossaryTermIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ SearchIndex.java, TaggableIndex.java
- 쓰는 스키마 (3): schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ include.json

## IngestionPipelineIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (5): service:/ Entity.java; service:search/indexes/ SearchIndex.java, ServiceBackedIndex.java, TaggableIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## LineageIndex.java
- 이 파일을 씀 (25): service:search/indexes/ APIServiceIndex.java, AiApplicationIndex.java, AiGovernancePolicyIndex.java, AiSkillIndex.java, ChartIndex.java, DashboardServiceIndex.java, DataAssetIndex.java, DataProductIndex.java, DatabaseServiceIndex.java, DomainIndex.java, DriveServiceIndex.java, LlmModelIndex.java, LlmServiceIndex.java, McpServerIndex.java, McpServiceIndex.java, MessagingServiceIndex.java, MetadataServiceIndex.java, MetricIndex.java, MlModelServiceIndex.java, PipelineServiceIndex.java, PromptTemplateIndex.java, SearchIndex.java, SearchServiceIndex.java, SecurityServiceIndex.java, StorageServiceIndex.java
- 이 파일이 씀 (3): service:search/indexes/ DocBuildContext.java, SearchIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:api/lineage/ esLineageData.json

## LlmModelIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (6): service:/ Entity.java; service:search/indexes/ AIGovernanceIndexProjection.java, LineageIndex.java, ServiceBackedIndex.java, TaggableIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/ai/ llmModel.json

## LlmServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/services/ llmService.json

## McpExecutionIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/indexes/ SearchIndex.java
- 쓰는 스키마 (3): schema:entity/ai/ mcpExecution.json, mcpServer.json; schema:type/ include.json

## McpServerIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (6): service:/ Entity.java; service:search/indexes/ AIGovernanceIndexProjection.java, LineageIndex.java, TaggableIndex.java; service:secrets/masker/ McpServerMasker.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/ai/ mcpServer.json

## McpServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/services/ mcpService.json

## MessagingServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/services/ messagingService.json

## MetadataServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/services/ metadataService.json

## MetricGroupIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ SearchIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/data/ metricGroup.json

## MetricIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java, SearchIndex.java
- 쓰는 스키마 (1): schema:entity/data/ metric.json

## MlModelIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ DataAssetIndex.java, SearchIndex.java
- 쓰는 스키마 (1): schema:entity/data/ mlmodel.json

## MlModelServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/services/ mlmodelService.json

## OntologyTermIndex.java
- 이 파일을 씀 (5): service:search/ OntologyChunkIndex.java, OntologyTermBulkWrite.java, OntologyTermSearch.java, SearchIndexFactory.java; service:search/vector/ VectorEmbeddingHandler.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/ OntologyTermSearch.java; service:search/indexes/ DocBuildContext.java, SearchIndex.java; service:search/vector/ VectorDocBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ OntologyEntityInterface.java
- 쓰는 스키마 (2): schema:entity/data/ ontologyConcept.json, ontologyProperty.json

## PageIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (4): service:jdbi3/ KnowledgePageRepository.java; service:search/indexes/ SearchIndex.java, TaggableIndex.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (1): schema:entity/data/ page.json

## PipelineExecutionIndex.java
- 이 파일을 씀 (4): service:jdbi3/ PipelineRepository.java, TableRepository.java; service:search/ SearchIndexFactory.java, SearchRepository.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/ ParseTags.java; service:search/indexes/ SearchIndex.java; service:util/ PipelineStatusUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/data/ pipeline.json; schema:type/ entityReference.json, include.json

## PipelineIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ DataAssetIndex.java, SearchIndex.java
- 쓰는 스키마 (1): schema:entity/data/ pipeline.json

## PipelineServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/services/ pipelineService.json

## PromptTemplateIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/ai/ promptTemplate.json

## QueryCostRecordIndex.java
- 이 파일을 씀 (2): service:search/ SearchIndexFactory.java, SearchRepository.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:search/ ParseTags.java; service:search/indexes/ SearchIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ query.json, queryCostRecord.json; schema:type/ entityReference.json, include.json

## QueryIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/ EntityBuilderConstant.java; service:search/indexes/ SearchIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/data/ query.json

## RawCostAnalysisReportDataIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ SearchIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:analytics/ reportData.json

## RelationshipTypeIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/indexes/ SearchIndex.java
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## ReportDataIndexes.java
- 이 파일이 씀 (2): service:search/indexes/ SearchIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:analytics/ reportData.json

## SchemaFieldFlattener.java
- 이 파일을 씀 (2): service:search/indexes/ APIEndpointIndex.java, TopicIndex.java
- 이 파일이 씀 (3): service:search/ SearchFieldLimits.java; service:search/models/ FlattenSchemaField.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (2): schema:type/ schema.json, tagLabel.json

## SearchEntityIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ DataAssetIndex.java, SearchIndex.java

## SearchIndex.java
- 이 파일을 씀 (69): service:/ Entity.java; service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, OpenSearchBulkSink.java, OpenSearchIndexSink.java; service:jdbi3/ TestSuiteRepository.java, PipelineRepository.java; service:resources/search/ SearchResource.java; service:resources/settings/ SettingsCache.java; service:search/ InheritedReferenceListPropagation.java, SearchIndexFactory.java, SearchRepository.java; service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java; service:search/indexes/ AIContextIndex.java, APIEndpointIndex.java, AggregatedCostAnalysisReportDataIndex.java, ClassificationIndex.java, ColumnIndex.java, ColumnSearchIndex.java, ContainerIndex.java, ContextFileIndex.java, ContextMemoryIndex.java, DashboardDataModelIndex.java, DashboardIndex.java, DataContractIndex.java, DataProductIndex.java, DirectoryIndex.java, DomainIndex.java, DriveServiceIndex.java, EntityReportDataIndex.java, FileIndex.java, FolderIndex.java, GlossaryTermIndex.java, IngestionPipelineIndex.java, LineageIndex.java, McpExecutionIndex.java, MetricGroupIndex.java, MlModelIndex.java, OntologyTermIndex.java, PageIndex.java, PipelineExecutionIndex.java, PipelineIndex.java, QueryCostRecordIndex.java, QueryIndex.java, RawCostAnalysisReportDataIndex.java, RelationshipTypeIndex.java, ReportDataIndexes.java, SearchEntityIndex.java, SecurityServiceIndex.java, ServiceBackedIndex.java, SpreadsheetIndex.java, StoredProcedureIndex.java, TableIndex.java, TagIndex.java, TaggableIndex.java, TeamIndex.java, TestCaseIndex.java, TestCaseResolutionStatusIndex.java, TestCaseResultIndex.java, TopicIndex.java, UserIndex.java, WebAnalyticEntityViewReportDataIndex.java, WebAnalyticUserActivityReportDataIndex.java, WorksheetIndex.java, DatabaseIndex.java, DatabaseSchemaIndex.java, MetricIndex.java, TestSuiteIndex.java; service:search/opensearch/ OpenSearchSourceBuilderFactory.java; service:workflows/searchIndex/ ReindexingUtil.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, LineageRepository.java; service:resources/settings/ SettingsCache.java; service:search/ EntityBuilderConstant.java, SearchIndexUtils.java; service:search/indexes/ AIContextIndex.java, DocBuildContext.java, LineageIndex.java, ServiceBackedIndex.java, TaggableIndex.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:api/lineage/ esLineageData.json; schema:entity/data/ table.json; schema:type/ basic.json, changeSummaryMap.json, entityLineage.json, entityReference.json, entityRelationship.json, include.json

## SearchServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/services/ searchService.json

## SecurityServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (5): service:/ Entity.java; service:search/indexes/ LineageIndex.java, SearchIndex.java, ServiceBackedIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/services/ securityService.json

## ServiceBackedIndex.java
- 이 파일을 씀 (6): service:search/indexes/ DataAssetIndex.java, DriveServiceIndex.java, IngestionPipelineIndex.java, LlmModelIndex.java, SearchIndex.java, SecurityServiceIndex.java
- 이 파일이 씀 (6): service:/ Entity.java; service:search/indexes/ DocBuildContext.java, SearchIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:type/ basic.json, entityReference.json, include.json

## SpreadsheetIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ DataAssetIndex.java, SearchIndex.java
- 쓰는 스키마 (1): schema:entity/data/ spreadsheet.json

## StorageServiceIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ LineageIndex.java, TaggableIndex.java
- 쓰는 스키마 (1): schema:entity/services/ storageService.json

## StoredProcedureIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ DataAssetIndex.java, SearchIndex.java
- 쓰는 스키마 (1): schema:entity/data/ storedProcedure.json

## TableIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (8): service:/ Entity.java; service:search/ SearchIndexUtils.java; service:search/indexes/ AIContextIndex.java, ColumnIndex.java, ColumnSearchIndex.java, DataAssetIndex.java, SearchIndex.java; service:search/models/ FlattenColumn.java
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:type/ changeSummaryMap.json, entityHistory.json, tagLabel.json

## TagIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/indexes/ SearchIndex.java
- 쓰는 스키마 (1): schema:entity/classification/ tag.json

## TaggableIndex.java
- 이 파일을 씀 (44): service:search/indexes/ APICollectionIndex.java, APIServiceIndex.java, AiApplicationIndex.java, AiFrameworkControlIndex.java, AiGovernanceFrameworkIndex.java, AiGovernancePolicyIndex.java, AiSkillIndex.java, AuditReportIndex.java, ChartIndex.java, ContextFileIndex.java, ContextMemoryIndex.java, DashboardServiceIndex.java, DataAssetIndex.java, DataProductIndex.java, DatabaseIndex.java, DatabaseSchemaIndex.java, DatabaseServiceIndex.java, DomainIndex.java, DriveServiceIndex.java, FolderIndex.java, GlossaryIndex.java, GlossaryTermIndex.java, IngestionPipelineIndex.java, LlmModelIndex.java, LlmServiceIndex.java, McpServerIndex.java, McpServiceIndex.java, MessagingServiceIndex.java, MetadataServiceIndex.java, MetricGroupIndex.java, MetricIndex.java, MlModelServiceIndex.java, PageIndex.java, PipelineServiceIndex.java, PromptTemplateIndex.java, QueryIndex.java, SearchIndex.java, SearchServiceIndex.java, SecurityServiceIndex.java, StorageServiceIndex.java, TestCaseIndex.java, TestSuiteIndex.java, APIEndpointIndex.java, TopicIndex.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/ ParseTags.java; service:search/indexes/ SearchIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## TeamIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/indexes/ SearchIndex.java
- 쓰는 스키마 (1): schema:entity/teams/ team.json

## TestCaseIndex.java
- 설명: 테스트 케이스를 testCase 인덱스 문서로 만든다. setParentRelationships 가 연결된 테이블에서 domains, certification, dataProducts 를 테스트 케이스에 없을 때 상속해 문서에 넣고, indexDataQualityDimension 이 차원 이름을 키워드 필드로 둔다. TestSuiteIndex.addTestSuiteParentEntityRelations 를 써 테이블을 읽는다.
- 이 파일을 씀 (4): service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java; service:search/ SearchIndexFactory.java; service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java; service:search/opensearch/ OpenSearchSourceBuilderFactory.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ DataQualityDimensionRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java; service:resources/feeds/ MessageParser.java; service:search/ EntityBuilderConstant.java, SearchIndexUtils.java; service:search/indexes/ DocBuildContext.java, SearchIndex.java, TaggableIndex.java, TestSuiteIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (5): schema:tests/ testCase.json, testDefinition.json, testSuite.json; schema:type/ entityReference.json, include.json

## TestCaseResolutionStatusIndex.java
- 이 파일을 씀 (3): service:search/ SearchIndexFactory.java; service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java; service:search/opensearch/ OpenSearchSourceBuilderFactory.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java; service:resources/feeds/ MessageParser.java; service:search/indexes/ SearchIndex.java, TestSuiteIndex.java
- 쓰는 스키마 (7): schema:entity/data/ table.json; schema:tests/ testCase.json, testCaseResolutionStatus.json, testSuite.json; schema:type/ entityReference.json, include.json, tagLabel.json

## TestCaseResultIndex.java
- 설명: 테스트 케이스 결과 한 건을 testCaseResult 인덱스 문서로 만든다. buildSearchIndexDocInternal 이 테스트 케이스를 owners, tags, domains 등으로 읽어 testCase 맵으로 넣고 부모 테이블의 domains 와 parentFields(database, service, certification 등)를 붙이는데, dataProducts 는 읽지도 복사하지도 않는다. TestCaseResultDomains 가 같은 parentFields 로 기존 문서를 재조정한다.
- 이 파일을 씀 (4): service:search/ SearchIndexFactory.java, TestCaseResultDomains.java; service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java; service:search/opensearch/ OpenSearchSourceBuilderFactory.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ DataQualityDimensionRepository.java, EntityRepository.java, TestCaseRepository.java; service:resources/feeds/ MessageParser.java; service:search/ SearchIndexUtils.java; service:search/indexes/ SearchIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/data/ table.json; schema:tests/ basic.json, testCase.json, testDefinition.json; schema:type/ include.json, tagLabel.json

## TestSuiteIndex.java
- 이 파일을 씀 (3): service:search/ SearchIndexFactory.java; service:search/indexes/ TestCaseIndex.java, TestCaseResolutionStatusIndex.java
- 이 파일이 씀 (6): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ TestSuiteRepository.java; service:search/indexes/ DocBuildContext.java, TaggableIndex.java, SearchIndex.java
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:tests/ testSuite.json; schema:type/ entityReference.json, include.json

## TopicIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (9): service:/ Entity.java; service:search/ EntityBuilderConstant.java, SearchIndexUtils.java; service:search/indexes/ DataAssetIndex.java, SchemaFieldFlattener.java, SearchIndex.java, TaggableIndex.java; service:search/models/ FlattenSchemaField.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ topic.json; schema:type/ tagLabel.json

## UserIndex.java
- 이 파일을 씀 (3): service:search/ SearchIndexFactory.java; service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java; service:search/opensearch/ OpenSearchSourceBuilderFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ SearchIndex.java; service:search/security/ FieldVisibility.java
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## WebAnalyticEntityViewReportDataIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ SearchIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:analytics/ reportData.json

## WebAnalyticUserActivityReportDataIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (3): service:/ Entity.java; service:search/indexes/ SearchIndex.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:analytics/ reportData.json

## WorksheetIndex.java
- 이 파일을 씀 (1): service:search/ SearchIndexFactory.java
- 이 파일이 씀 (6): service:/ Entity.java; service:search/ SearchIndexUtils.java; service:search/indexes/ ColumnIndex.java, DataAssetIndex.java, SearchIndex.java; service:search/models/ FlattenColumn.java
- 쓰는 스키마 (2): schema:entity/data/ worksheet.json; schema:type/ tagLabel.json
