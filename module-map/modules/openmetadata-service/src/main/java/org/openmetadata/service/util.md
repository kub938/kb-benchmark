# openmetadata-service/src/main/java/org/openmetadata/service/util

서버 공통 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, JsonPatchUtils, DescriptionSanitizer, 고아 데이터 정리, CSV 가져오기·내보내기 메시지 모델을 담는다.

## ActivityStreamPartitionManager.java
- 이 파일이 씀 (3): service:/ Entity.java, OpenMetadataApplicationConfigHolder.java; service:jdbi3/locator/ ConnectionType.java

## AppMarketPlaceUtil.java
- 이 파일을 씀 (2): service:resources/apps/ AppMarketPlaceResource.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (10): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ AppMarketPlaceRepository.java, AppRepository.java, EntityRepository.java, PolicyRepository.java, RoleRepository.java, TeamRepository.java; service:resources/apps/ AppMarketPlaceMapper.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/applications/marketplace/ appMarketPlaceDefinition.json, createAppMarketPlaceDefinitionReq.json; schema:entity/teams/ role.json; schema:type/ entityReference.json, include.json

## AsciiTable.java
- 이 파일을 씀 (3): service:migration/api/ MigrationWorkflow.java; service:util/ OpenMetadataOperations.java; service:util/dbtune/ DbTuneReport.java

## AsyncService.java
- 이 파일을 씀 (18): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:/ OpenMetadataApplication.java; service:attachments/ AzureAssetService.java, InMemoryAssetService.java, S3AssetService.java; service:audit/ AuditLogRepository.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:jdbi3/ TableRepository.java, TestCaseRepository.java, TestSuiteRepository.java, UserRepository.java; service:rdf/ RdfUpdater.java; service:resources/ EntityResource.java; service:resources/ai/ AuditPackGenerator.java; service:resources/apps/ AppResource.java; service:resources/columns/ ColumnResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/search/ SearchResource.java
- 이 파일이 씀 (2): service:config/ AsyncOperationsConfiguration.java; service:util/ BoundedAsyncExecutor.java

## AuthenticationMechanismBuilder.java
- 이 파일을 씀 (2): service:secrets/ SecretsManager.java; service:secrets/masker/ PasswordEntityMasker.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverterFactory.java, ClassConverter.java
- 쓰는 스키마 (3): schema:auth/ jwtAuth.json, ssoAuth.json; schema:entity/teams/ user.json

## AwsCredentialsUtil.java
- 이 파일을 씀 (3): service:llm/ BedrockCompletionClient.java; service:search/opensearch/ OpenSearchClient.java; service:search/vector/client/ BedrockEmbeddingClient.java
- 쓰는 스키마 (1): schema:security/credentials/ awsBaseConfig.json

## AzureTokenProvider.java

## BoundedAsyncExecutor.java
- 이 파일을 씀 (1): service:util/ AsyncService.java

## BulkAssetsOperationMessage.java
- 이 파일을 씀 (1): service:util/ WebsocketNotificationHandler.java
- 쓰는 스키마 (1): schema:type/ bulkOperationResult.json

## BulkAssetsOperationResponse.java
- 이 파일을 씀 (1): service:resources/ EntityResource.java

## CSVExportMessage.java
- 이 파일을 씀 (2): service:csv/ CsvImportExportJobHandler.java; service:util/ WebsocketNotificationHandler.java

## CSVExportResponse.java
- 이 파일을 씀 (12): service:resources/ EntityResource.java; service:resources/audit/ AuditLogResource.java; service:resources/databases/ DatabaseResource.java, DatabaseSchemaResource.java; service:resources/glossary/ GlossaryResource.java; service:resources/lineage/ LineageResource.java; service:resources/metrics/ MetricResource.java; service:resources/search/ SearchResource.java; service:resources/services/database/ DatabaseServiceResource.java; service:resources/services/security/ SecurityServiceResource.java; service:resources/teams/ TeamResource.java, UserResource.java

## CSVImportMessage.java
- 이 파일을 씀 (2): service:csv/ CsvImportExportJobHandler.java; service:util/ WebsocketNotificationHandler.java
- 쓰는 스키마 (1): schema:type/ csvImportResult.json

## CSVImportResponse.java
- 이 파일을 씀 (2): service:resources/ EntityResource.java; service:resources/columns/ ColumnResource.java

## ClasspathScanIndex.java
- 이 파일을 씀 (2): service:/ Entity.java; service:resources/ CollectionRegistry.java
- 이 파일이 씀 (3): service:jdbi3/ Repository.java; service:resources/ Collection.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ Function.java

## CustomParameterNameProvider.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## DIContainer.java
- 이 파일을 씀 (4): service:apps/bundles/changeEvent/ AbstractEventConsumer.java, AlertPublisher.java; service:audit/ AuditLogConsumer.java; service:events/scheduled/ EventSubscriptionScheduler.java

## DataInsightFormulaEvaluator.java
- 이 파일을 씀 (2): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchDynamicChartAggregatorInterface.java; service:search/opensearch/dataInsightAggregator/ OpenSearchDynamicChartAggregatorInterface.java
- 이 파일이 씀 (1): service:jdbi3/ DataInsightSystemChartRepository.java

## DeleteEntityMessage.java
- 이 파일을 씀 (1): service:util/ WebsocketNotificationHandler.java

## DeleteEntityResponse.java
- 이 파일을 씀 (3): service:jdbi3/ TestSuiteRepository.java; service:resources/ EntityResource.java; service:resources/apps/ AppResource.java

## DescriptionSanitizer.java
- 이 파일을 씀 (1): service:aicontext/ PromptText.java

## DurationUtil.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/ CreateTask.java

## EntityETag.java
- 이 파일을 씀 (3): service:jdbi3/ EntityRepository.java; service:resources/filters/ ETagResponseFilter.java; service:util/ RestUtil.java
- 이 파일이 씀 (4): service:exception/ PreconditionFailedException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## EntityFieldUtils.java
- 이 파일을 씀 (5): service:governance/workflows/elements/nodes/automatedTask/impl/ SetEntityAttributeImpl.java; service:jdbi3/ EntityRepository.java, GlossaryRepository.java, MetricRepository.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (6): service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:resources/tags/ TagLabelUtil.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (11): schema:entity/classification/ tag.json; schema:entity/data/ glossaryTerm.json; schema:entity/teams/ team.json, user.json; schema:type/ assetCertification.json, changeEvent.json, changeEventType.json, entityReference.json, include.json, status.json, tagLabel.json

## EntityHierarchyList.java
- 이 파일을 씀 (1): service:resources/domains/ DomainResource.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (1): schema:type/ entityHierarchy.json

## EntityRelationshipCleanup.java
- 이 파일을 씀 (2): service:util/ EntityRelationshipCleanupUtil.java, OpenMetadataOperations.java
- 이 파일이 씀 (11): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, EntityTimeSeriesRepository.java, FeedRepository.java; service:util/ OpenMetadataOperations.java; service:util/relationshipcleanup/ BatchEntityExistenceResolver.java, DefaultRelationshipValidator.java, LineageRelationshipValidator.java, RelationshipValidator.java
- 쓰는 스키마 (1): schema:type/ entityRelationship.json

## EntityRelationshipCleanupUtil.java
- 이 파일을 씀 (2): service:apps/bundles/dataRetention/ DataRetention.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (3): service:jdbi3/ CollectionDAO.java; service:util/ EntityRelationshipCleanup.java, ServiceHierarchyCleanup.java

## EntityUtil.java
- 이 파일을 씀 (231): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:/ Entity.java, TypeRegistry.java; service:apps/bundles/dataContracts/ DataContractValidationApp.java; service:apps/bundles/insights/workflows/webAnalytics/processors/ WebAnalyticsUserActivityProcessor.java; service:cache/ BundleWarmupBatcher.java; service:context/ DefaultContextEntityPromptLoader.java; service:csv/ BulkImportVersioning.java; service:events/subscription/ AlertsRuleEvaluator.java; service:formatter/decorators/ EmailMessageDecorator.java, FeedMessageDecorator.java, GChatMessageDecorator.java, MSTeamsMessageDecorator.java, MessageDecorator.java, SlackMessageDecorator.java; service:formatter/util/ FormatterUtil.java; service:governance/workflows/ WorkflowFailureListener.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ RunIngestionPipelineImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppImpl.java; service:governance/workflows/elements/nodes/userTask/impl/ SetApprovalAssigneesImpl.java; service:jdbi3/ AIApplicationRepository.java, AIFrameworkControlRepository.java, AIGovernanceFrameworkRepository.java, AIGovernancePolicyRepository.java, APICollectionRepository.java, APIEndpointRepository.java, AnnouncementRepository.java, AppMarketPlaceRepository.java, AppRepository.java, AuditReportRepository.java, BotRepository.java, ChartRepository.java, ClassificationRepository.java, CollectionDAO.java, ContainerRepository.java, ContextFileContentRepository.java, ContextFileRepository.java, ContextMemoryRepository.java, DashboardDataModelRepository.java, DashboardRepository.java, DataContractRepository.java, DataInsightChartRepository.java, DataInsightSystemChartRepository.java, DataProductRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, DirectoryRepository.java, DocumentRepository.java, DomainRepository.java, DriveServiceRepository.java, EntityProfileRepository.java, EntityRelationshipRepository.java, EntityRepository.java, EntityTimeSeriesRepository.java, EventSubscriptionRepository.java, FeedRepository.java, FileRepository.java, FolderRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, IngestionPipelineRepository.java, IntakeFormRepository.java, KnowledgePageRepository.java, KpiRepository.java, LLMModelRepository.java, LearningResourceRepository.java, ListFilter.java, McpServerRepository.java, MetricRepository.java, MlModelRepository.java, NotificationTemplateRepository.java, PersonaRepository.java, PipelineRepository.java, PolicyRepository.java, PromptTemplateRepository.java, QueryRepository.java, ReadPlanner.java, RecognizerFeedbackRepository.java, ReportRepository.java, RoleRepository.java, SearchIndexRepository.java, SecurityServiceRepository.java, ServiceEntityRepository.java, ServicesOverviewRepository.java, SpreadsheetRepository.java, StoredProcedureRepository.java, SystemRepository.java, TableRepository.java, TagRepository.java, TaskFormSchemaRepository.java, TaskRepository.java, TeamRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestCaseResultRepository.java, TestConnectionDefinitionRepository.java, TestDefinitionRepository.java, TestSuiteRepository.java, TopicRepository.java, TypeRepository.java, UsageRepository.java, UserRepository.java, WebAnalyticEventRepository.java, WorkflowDefinitionRepository.java, WorkflowRepository.java, WorksheetRepository.java; service:lineage/ LineageHydrator.java; service:mapper/ EntityMapper.java; service:migration/api/ MigrationProcessImpl.java, MigrationWorkflow.java; service:migration/utils/ FlywayMigrationFile.java, LongStatementsUtil.java, MigrationFile.java, SearchSettingsMergeUtil.java; service:migration/utils/V112/ MigrationUtil.java; service:migration/utils/V114/ MigrationUtil.java; service:migration/utils/V117/ MigrationUtil.java; service:migration/utils/v110/ MigrationUtil.java; service:migration/utils/v1102/ MigrationUtil.java; service:migration/utils/v1105/ MigrationUtil.java; service:migration/utils/v1110/ MigrationUtil.java; service:migration/utils/v1122/ MigrationUtil.java; service:migration/utils/v1125/ MigrationUtil.java; service:migration/utils/v1130/ MigrationUtil.java; service:migration/utils/v1131/ MigrationUtil.java; service:migration/utils/v1133/ MigrationUtil.java; service:migration/utils/v170/ MigrationUtil.java; service:migration/utils/v171/ MigrationUtil.java; service:migration/utils/v190/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:monitoring/ UserMetricsServlet.java; service:notifications/template/handlebars/helpers/ BuildEntityUrlHelper.java; service:resources/ EntityResource.java, EntityTimeSeriesResource.java; service:resources/ai/ AIApplicationMapper.java, AIFrameworkControlMapper.java, AIGovernanceFrameworkMapper.java, AuditPackGenerator.java, AuditReportMapper.java, DashboardRollup.java, FrameworkCoverageComputer.java, GovernanceActivity.java, LLMModelMapper.java, McpServerMapper.java, PolicyEvaluator.java; service:resources/apis/ APICollectionMapper.java, APIEndpointMapper.java; service:resources/apps/ AppMapper.java, AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/bots/ BotMapper.java; service:resources/charts/ ChartMapper.java; service:resources/context/ ContextMemoryResource.java; service:resources/dashboards/ DashboardMapper.java; service:resources/data/ DataContractMapper.java, DataContractResource.java; service:resources/databases/ DatabaseMapper.java, DatabaseSchemaMapper.java, StoredProcedureMapper.java, TableMapper.java; service:resources/datainsight/system/ DataInsightSystemChartResource.java; service:resources/datamodels/ DashboardDataModelMapper.java; service:resources/domains/ DataProductMapper.java, DomainMapper.java, DomainResource.java; service:resources/dqtests/ TestCaseMapper.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java, TestSuiteResource.java; service:resources/drive/ ContextFileMapper.java, ContextFileResource.java, FolderMapper.java; service:resources/drives/ DirectoryMapper.java, FileMapper.java, SpreadsheetMapper.java, WorksheetMapper.java; service:resources/events/subscription/ EventSubscriptionResource.java; service:resources/feeds/ AnnouncementResource.java, FeedResource.java, FeedUtil.java; service:resources/glossary/ GlossaryTermMapper.java, GlossaryTermResource.java; service:resources/governance/ WorkflowDefinitionResource.java; service:resources/knowledge/ KnowledgePageResource.java; service:resources/kpi/ KpiMapper.java; service:resources/metrics/ MetricMapper.java; service:resources/mlmodels/ MlModelMapper.java; service:resources/permissions/ PermissionsResource.java; service:resources/pipelines/ PipelineMapper.java, PipelineResource.java; service:resources/query/ QueryMapper.java, QueryResource.java; service:resources/reports/ ReportResource.java; service:resources/searchindex/ SearchIndexMapper.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/settings/ SettingsCache.java; service:resources/storages/ ContainerMapper.java; service:resources/system/ SystemResource.java; service:resources/tags/ TagLabelUtil.java, TagMapper.java, TagResource.java; service:resources/tasks/ TaskResource.java; service:resources/teams/ PersonaMapper.java, RoleMapper.java, RoleResource.java, TeamMapper.java, UserMapper.java, UserResource.java; service:resources/topics/ TopicMapper.java; service:resources/types/ TypeResource.java; service:search/ SearchRepository.java; service:secrets/ SecretsManagerUpdateService.java; service:security/auth/ BasicAuthenticator.java, BotTokenCache.java, UserTokenCache.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ CreateResourceContext.java, PolicyConditionUpdater.java, ResourceContext.java, TestCaseResourceContext.java; service:util/ EntityFieldUtils.java, FlowableCleanup.java, FullyQualifiedName.java, OpenMetadataConnectionBuilder.java, OpenMetadataOperations.java, OrphanTestCaseCleanup.java, RequestEntityCache.java, SchemaFieldExtractor.java, UserUtil.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, ListFilter.java, RoleRepository.java; service:resources/feeds/ MessageParser.java; service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ ResourceContext.java, SubjectContext.java; service:util/ FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, FieldInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (28): schema:entity/classification/ tag.json; schema:entity/data/ apiEndpoint.json, container.json, glossaryTerm.json, mlmodel.json, pipeline.json, searchIndex.json, table.json, topic.json; schema:entity/feed/ thread.json; schema:entity/policies/accessControl/ resourceDescriptor.json, rule.json; schema:type/ aiContext.json, auditLog.json, basic.json, bulkTaskOperationResult.json, changeEvent.json, customProperty.json, entityHistory.json, entityReference.json, entityUsage.json, glossaryApprovalPayload.json, include.json, ownerConfig.json, profile.json, schema.json, tagLabel.json, usageDetails.json

## EntityWithType.java
- 이 파일을 씀 (1): service:jdbi3/ DataProductRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## FeedUtils.java
- 이 파일을 씀 (1): service:formatter/decorators/ MessageDecorator.java
- 이 파일이 씀 (6): service:/ Entity.java; service:events/subscription/ AlertsRuleEvaluator.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/util/ FormatterUtil.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:entity/feed/ entityInfo.json, thread.json; schema:type/ changeEvent.json, entityReference.json

## FieldPathUtils.java
- 이 파일을 씀 (1): service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (4): service:jdbi3/ EntityRepository.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ changeSummaryMap.json

## FlowableCleanup.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (8): service:/ Entity.java; service:governance/workflows/ WorkflowHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:jdbi3/ WorkflowDefinitionRepository.java, EntityRepository.java, ListFilter.java; service:util/ EntityUtil.java, OpenMetadataOperations.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowDefinition.json

## FreshReadScope.java
- 이 파일을 씀 (2): service:governance/workflows/ WorkflowHandler.java; service:jdbi3/ EntityRepository.java

## FullyQualifiedName.java
- 이 파일을 씀 (134): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateTagTool.java, GetCompanyContextTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:/ Entity.java, TypeRegistry.java; service:aicontext/ PersonaContextBuilder.java; service:apps/ AbstractNativeApplication.java; service:apps/bundles/rdf/distributed/ DistributedRdfIndexCoordinator.java; service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java; service:apps/bundles/searchIndex/distributed/ PartitionCalculator.java; service:audit/ AuditLogRepository.java; service:cache/ BundleWarmupBatcher.java, CacheKeys.java; service:csv/ CsvImportExportJobHandler.java; service:events/subscription/ AlertsRuleEvaluator.java; service:formatter/util/ FormatterUtil.java; service:governance/workflows/elements/nodes/userTask/impl/ SetApprovalAssigneesImpl.java; service:jdbi3/ AIFrameworkControlRepository.java, APICollectionRepository.java, APIEndpointRepository.java, ActivityStreamRepository.java, AnnouncementRepository.java, ChangeSummarizer.java, ChartRepository.java, ClassificationRepository.java, CollectionDAO.java, ColumnRepository.java, ColumnUtil.java, ContainerRepository.java, ContextFileContentRepository.java, ContextFileRepository.java, ContextMemoryRepository.java, DashboardDataModelRepository.java, DashboardRepository.java, DataInsightSystemChartRepository.java, DataProductRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, DirectoryRepository.java, DomainRepository.java, DriveServiceRepository.java, EntityDAO.java, EntityRepository.java, FeedRepository.java, FileRepository.java, FolderRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, IngestionPipelineRepository.java, KnowledgePageRepository.java, LLMModelRepository.java, LearningResourceRepository.java, LineageRepository.java, ListFilter.java, McpServerRepository.java, MetricRepository.java, MlModelRepository.java, PipelineRepository.java, QueryRepository.java, SearchIndexRepository.java, SecurityServiceRepository.java, ServiceHealthProvider.java, SpreadsheetRepository.java, StoredProcedureRepository.java, TableRepository.java, TagRepository.java, TaskFormSchemaRepository.java, TaskRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestSuiteRepository.java, TopicRepository.java, UserRepository.java, WebAnalyticEventRepository.java, WorkflowInstanceStateRepository.java, WorksheetRepository.java; service:jobs/ GenericBackgroundWorker.java; service:migration/utils/ PiiRecognizerMigrationUtil.java; service:migration/utils/V114/ MigrationUtil.java; service:migration/utils/v110/ MigrationUtil.java; service:migration/utils/v111/ MigrationUtilV111.java; service:migration/utils/v1112/ MigrationUtil.java; service:migration/utils/v1120/ MigrationUtil.java; service:migration/utils/v11210/ MigrationUtil.java; service:migration/utils/v1125/ MigrationUtil.java; service:migration/utils/v1130/ MigrationUtil.java; service:migration/utils/v1131/ MigrationUtil.java; service:migration/utils/v160/ MigrationUtil.java; service:migration/utils/v170/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:monitoring/ IngestionProgressTracker.java; service:rdf/ GlossaryRdfImporter.java, RdfTagUpdater.java; service:rdf/translator/ RdfPropertyMapper.java; service:resources/ai/ FrameworkSeedLoader.java; service:resources/databases/ TableResource.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java, TestCaseResource.java, TestSuiteResource.java; service:resources/entityProfiles/ EntityProfileResource.java; service:resources/feeds/ MessageParser.java; service:resources/governance/ WorkflowInstanceResource.java; service:resources/tags/ TagLabelUtil.java; service:search/ SearchRepository.java, SearchUtils.java; service:search/elasticsearch/ ESEntityRelationshipGraphBuilder.java, ESLineageGraphBuilder.java, ElasticSearchClient.java, ElasticSearchSearchManager.java; service:search/indexes/ ColumnIndex.java, ColumnSearchIndex.java, PageIndex.java, SchemaFieldFlattener.java, SearchIndex.java; service:search/opensearch/ OSEntityRelationshipGraphBuilder.java, OSLineageGraphBuilder.java, OpenSearchClient.java, OpenSearchSearchManager.java; service:search/vector/ VectorDocBuilder.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ SubjectCache.java, SubjectContext.java; service:seeding/ SeedDataGate.java; service:tasks/ TaskWorkflowHandler.java; service:util/ EntityUtil.java, FieldPathUtils.java, LineageUtil.java, WebsocketNotificationHandler.java; service:util/jdbi/ BindConcat.java, BindFQN.java, BindListFQN.java; service:workflows/searchIndex/ PaginatedEntityTimeSeriesSource.java, ReindexingUtil.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ CatalogExceptionMessage.java; service:util/ EntityUtil.java

## GlossaryTermRelationSettingsUtil.java
- 이 파일을 씀 (2): service:jdbi3/ SystemRepository.java; service:resources/system/ SystemResource.java
- 이 파일이 씀 (2): service:exception/ SystemSettingsException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:configuration/ glossaryTermRelationSettings.json

## IngestionPipelineBuilder.java
- 이 파일을 씀 (2): service:secrets/ SecretsManager.java; service:secrets/masker/ PasswordEntityMasker.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverterFactory.java, ClassConverter.java
- 쓰는 스키마 (3): schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ dbtPipeline.json

## IntakeFormUtil.java
- 이 파일을 씀 (3): service:jdbi3/ IntakeFormRepository.java; service:resources/governance/ IntakeFormMapper.java; service:util/ IntakeFormValidator.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:governance/ intakeForm.json

## IntakeFormValidator.java
- 이 파일을 씀 (3): service:jdbi3/ DataProductRepository.java, DomainRepository.java, GlossaryTermRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ IntakeFormRepository.java; service:util/ IntakeFormUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:governance/ intakeForm.json

## JsonPatchUtils.java
- 이 파일을 씀 (1): service:security/policyevaluator/ OperationContext.java
- 이 파일이 씀 (4): service:/ ResourceRegistry.java; service:security/policyevaluator/ ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ tagLabel.json

## JsonStorageUtils.java
- 이 파일을 씀 (6): service:jdbi3/ ActivityStreamRepository.java, CollectionDAO.java, EntityRepository.java, PipelineRepository.java; service:resources/analytics/ WebAnalyticEventResource.java; service:util/jdbi/ BindJson.java
- 이 파일이 씀 (2): openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## LambdaExceptionUtil.java
- 이 파일을 씀 (1): service:jdbi3/ TableRepository.java

## LdapUtil.java
- 이 파일을 씀 (2): service:jdbi3/ SystemRepository.java; service:security/auth/ LdapAuthenticator.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:configuration/ ldapConfiguration.json; schema:configuration/ldapTrustStoreConfig/ customTrustManagerConfig.json, hostNameConfig.json, jvmDefaultConfig.json, trustAllConfig.json

## LikeEscape.java
- 이 파일을 씀 (1): service:jdbi3/ TableRepository.java

## LineageGraphExplorer.java
- 이 파일을 씀 (2): service:notifications/recipients/downstream/impl/ LineageBasedDownstreamHandler.java; service:util/ SubscriptionUtil.java
- 이 파일이 씀 (2): service:/ Entity.java; service:jdbi3/ CollectionDAO.java
- 쓰는 스키마 (3): schema:type/ entityReference.json, entityRelationship.json, include.json

## LineageUtil.java
- 이 파일을 씀 (5): service:jdbi3/ DataProductRepository.java, DomainRepository.java, EntityRepository.java; service:search/elasticsearch/ ESLineageGraphBuilder.java; service:search/opensearch/ OSLineageGraphBuilder.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ CollectionDAO.java, LineageRepository.java; service:resources/tags/ TagLabelUtil.java; service:search/ SearchClient.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (8): schema:api/entityRelationship/ searchEntityRelationshipResult.json; schema:api/lineage/ esLineageData.json, nodeInformation.json; schema:type/ entityLineage.json, entityReference.json, entityRelationship.json, include.json, tagLabel.json

## ListWithOffsetFunction.java
- 이 파일을 씀 (1): service:jdbi3/ EntityRepository.java

## MoveGlossaryTermMessage.java
- 이 파일을 씀 (1): service:util/ WebsocketNotificationHandler.java

## MoveGlossaryTermResponse.java
- 이 파일을 씀 (1): service:resources/glossary/ GlossaryTermResource.java

## OAuth2TokenManager.java
- 이 파일을 씀 (3): service:apps/bundles/changeEvent/generic/ GenericPublisher.java; service:notifications/recipients/context/ WebhookRecipient.java; service:util/ SubscriptionUtil.java
- 이 파일이 씀 (3): service:fernet/ Fernet.java; service:util/ URLValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/events/authentication/ webhookOAuth2Config.json

## ODCSConverter.java
- 이 파일을 씀 (1): service:resources/data/ DataContractResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java
- 쓰는 스키마 (9): schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/odcs/ odcsDataContract.json; schema:entity/teams/ team.json, user.json; schema:type/ entityReference.json, include.json, status.json, tagLabel.json

## ODPSConverter.java
- 이 파일을 씀 (1): service:resources/domains/ DataProductResource.java
- 쓰는 스키마 (4): schema:api/domains/ createDataProduct.json; schema:entity/domains/ dataProduct.json; schema:entity/domains/odps/ odpsDataProduct.json; schema:type/ tagLabel.json

## OMMicroMeterBundler.java
- 이 파일이 씀 (1): service:/ OpenMetadataApplicationConfig.java

## OpenMetadataConnectionBuilder.java
- 이 파일을 씀 (14): service:apps/ AbstractNativeApplication.java, ApplicationHandler.java; service:events/scheduled/ EventSubscriptionScheduler.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateIngestionPipelineImpl.java, RunIngestionPipelineImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppImpl.java; service:jdbi3/ DataContractRepository.java, SystemRepository.java, IngestionPipelineRepository.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineMapper.java, IngestionPipelineResource.java; service:resources/services/metadata/ MetadataServiceResource.java
- 이 파일이 씀 (11): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ BotRepository.java, IngestionPipelineRepository.java, UserRepository.java, EntityRepository.java; service:secrets/ SecretsManager.java, SecretsManagerFactory.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (12): schema:auth/ jwtAuth.json, ssoAuth.json; schema:configuration/ pipelineServiceClientConfiguration.json; schema:entity/ bot.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json; schema:security/client/ openMetadataJWTClientConfig.json; schema:security/secrets/ secretsManagerClientLoader.json, secretsManagerProvider.json; schema:security/ssl/ validateSSLClientConfig.json, verifySSLConfig.json

## OpenMetadataOperations.java
- 이 파일을 씀 (5): service:migration/api/ MigrationWorkflow.java; service:util/ EntityRelationshipCleanup.java, FlowableCleanup.java, ServiceHierarchyCleanup.java, TagUsageCleanup.java
- 이 파일이 씀 (93): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java, OpenMetadataApplicationConfigHolder.java, TypeRegistry.java; service:apps/ ApplicationHandler.java; service:apps/bundles/insights/ DataInsightsApp.java; service:apps/bundles/insights/utils/ TimestampUtils.java; service:apps/bundles/searchIndex/ SearchIndexEntityTypes.java, SlackWebApiClient.java; service:apps/scheduler/ AppScheduler.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:events/ AuditExcludeFilterFactory.java, AuditOnlyFilterFactory.java; service:exception/ EntityNotFoundException.java; service:fernet/ Fernet.java; service:formatter/decorators/ MessageDecorator.java; service:governance/workflows/ WorkflowHandler.java; service:jdbi3/ AppMarketPlaceRepository.java, AppRepository.java, BotRepository.java, CollectionDAO.java, EntityRelationshipRepository.java, EntityRepository.java, EventSubscriptionRepository.java, IngestionPipelineRepository.java, ListFilter.java, MigrationDAO.java, PolicyRepository.java, RoleRepository.java, SystemRepository.java, TeamRepository.java, TypeRepository.java, UserRepository.java; service:jdbi3/locator/ ConnectionType.java; service:logging/ SwitchableAccessLayoutFactory.java, SwitchableEventLayoutFactory.java; service:migration/ MigrationValidationClient.java; service:migration/api/ MigrationWorkflow.java; service:resources/ CollectionRegistry.java; service:resources/apps/ AppMapper.java, AppMarketPlaceMapper.java; service:resources/databases/ DatasourceConfig.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/settings/ SettingsCache.java; service:search/ IndexMappingVersionTracker.java, SearchClient.java, SearchRepository.java, SearchRepositoryFactory.java, IndexManagementClient.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/fitness/ FitnessVerdict.java, SearchClusterFitnessAnalyzer.java, SearchClusterFitnessReport.java; service:search/opensearch/ OpenSearchClient.java; service:search/vector/ OpenSearchVectorService.java; service:secrets/ SecretsManager.java, SecretsManagerFactory.java, SecretsManagerUpdateService.java; service:security/auth/ SecurityConfigurationManager.java; service:security/jwt/ JWTTokenGenerator.java; service:seeding/ SeedDataGate.java; service:util/ AppMarketPlaceUtil.java, AsciiTable.java, EntityRelationshipCleanup.java, EntityRelationshipCleanupUtil.java, EntityUtil.java, FlowableCleanup.java, ReindexingProgressMonitor.java, RestUtil.java, ServiceHierarchyCleanup.java, TagUsageCleanup.java, UserUtil.java; service:util/dbtune/ AutoTuner.java, DbTuneDiagnosis.java, DbTuneReport.java, DbTuneResult.java, Diagnostic.java, MysqlAutoTuner.java, MysqlDiagnostic.java, PostgresAutoTuner.java, PostgresDiagnostic.java, TableRecommendation.java; service:util/jdbi/ DatabaseAuthenticationProviderFactory.java, JdbiUtils.java; service:workflows/searchIndex/ PaginatedEntitiesSource.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, VersionUtils.java, ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java, IndexMappingLoader.java
- 쓰는 스키마 (21): schema:auth/ jwtAuth.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, openMetadataBaseUrlConfiguration.json, securityConfiguration.json; schema:email/ smtpSettings.json; schema:entity/ bot.json; schema:entity/applications/ app.json, appRunRecord.json, createAppRequest.json; schema:entity/applications/configuration/internal/ dataInsightsAppConfig.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json, pipelineServiceClientResponse.json; schema:entity/teams/ role.json, user.json; schema:settings/ settings.json; schema:system/ eventPublisherJob.json; schema:type/ entityReference.json, include.json

## OrphanIngestionPipelineCleanup.java
- 이 파일을 씀 (1): service:apps/bundles/dataRetention/ DataRetention.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ CollectionDAO.java, EntityDAO.java, EntityTimeSeriesDAO.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ entityRelationship.json

## OrphanTestCaseCleanup.java
- 이 파일을 씀 (1): service:apps/bundles/dataRetention/ DataRetention.java
- 이 파일이 씀 (8): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, EntityDAO.java; service:resources/feeds/ MessageParser.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:tests/ testCase.json; schema:type/ include.json

## OrphanTestCaseRelationshipCleanup.java
- 이 파일을 씀 (1): service:apps/bundles/dataRetention/ DataRetention.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, TestCaseResultRepository.java, EntityDAO.java, EntityTimeSeriesDAO.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:tests/ testCase.json, testSuite.json; schema:type/ entityRelationship.json, include.json

## ParallelStreamUtil.java
- 이 파일을 씀 (1): service:events/ EventFilter.java
- 이 파일이 씀 (1): service:exception/ UnhandledServerException.java

## PasswordUtil.java
- 이 파일을 씀 (3): service:resources/teams/ UserResource.java; service:security/auth/ BasicAuthenticator.java; service:util/ UserUtil.java
- 이 파일이 씀 (1): service:exception/ CatalogExceptionMessage.java

## PerRequestContextCleaner.java
- 이 파일을 씀 (3): service:apps/bundles/changeEvent/ AbstractEventConsumer.java; service:governance/workflows/ WorkflowThreadCleanupListener.java; service:security/ ImpersonationCleanupFilter.java
- 이 파일이 씀 (6): service:/ Entity.java; service:jdbi3/ ReadBundleContext.java; service:resources/filters/ ETagRequestFilter.java; service:security/ ActivePersonaContext.java, ImpersonationContext.java; service:util/ RequestEntityCache.java

## PipelineStatusUtils.java
- 이 파일을 씀 (1): service:resources/apps/ AppResource.java
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## QueryRunnerMessage.java
- 이 파일을 씀 (1): service:util/ WebsocketNotificationHandler.java

## ReflectionUtil.java
- 이 파일을 씀 (6): service:resources/ CollectionRegistry.java; service:search/nlq/ NLQServiceFactory.java; service:secrets/ SecretsManager.java, SecretsUtil.java; service:secrets/converter/ TestServiceConnectionRequestClassConverter.java; service:secrets/masker/ PasswordEntityMasker.java
- 이 파일이 씀 (1): service:exception/ ReflectionException.java
- 쓰는 스키마 (1): schema:entity/services/ serviceType.json

## Registry.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowEventConsumer.java

## ReindexingProgressMonitor.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java

## RequestEntityCache.java
- 이 파일을 씀 (5): service:drive/ ContextFileExtractionService.java; service:jdbi3/ EntityRepository.java, GlossaryTermRepository.java; service:resources/filters/ ETagRequestFilter.java; service:util/ PerRequestContextCleaner.java
- 이 파일이 씀 (4): service:monitoring/ RequestLatencyContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ include.json

## RestUtil.java
- 이 파일을 씀 (77): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateClassificationTool.java, CreateContextMemoryTool.java, CreateDataProductTool.java, CreateDomainTool.java, CreateMetricTool.java, CreateTagTool.java, CreateTestCaseTool.java, GlossaryTermTool.java, GlossaryTool.java, PatchEntityTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:apps/bundles/dataContracts/ DataContractValidationApp.java; service:apps/bundles/insights/workflows/webAnalytics/sources/ PaginatedWebAnalyticEventDataSource.java; service:apps/bundles/rdf/ RdfIndexApp.java; service:apps/bundles/rdf/distributed/ DistributedRdfIndexCoordinator.java; service:apps/bundles/searchIndex/distributed/ DistributedSearchIndexCoordinator.java, PartitionWorker.java; service:audit/ AuditLogRepository.java; service:formatter/util/ FormatterUtil.java; service:jdbi3/ ColumnRepository.java, ContextFileRepository.java, DataContractRepository.java, EntityProfileRepository.java, EntityRepository.java, EntityTimeSeriesDAO.java, EntityTimeSeriesRepository.java, FeedFilter.java, FeedRepository.java, GlossaryTermRepository.java, IngestionPipelineRepository.java, KnowledgePageRepository.java, LineageRepository.java, PipelineRepository.java, QueryRepository.java, SystemRepository.java, TableRepository.java, TagRepository.java, TeamRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestCaseResultRepository.java, TestSuiteRepository.java, TypeRepository.java, UsageRepository.java, WebAnalyticEventRepository.java, TaskRepository.java; service:rdf/ GlossaryRdfImporter.java; service:resources/ EntityResource.java; service:resources/ai/ AIGovernanceWorkflowService.java; service:resources/apps/ AppResource.java; service:resources/data/ DataContractResource.java; service:resources/domains/ DomainResource.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultMapper.java, TestCaseResultResource.java, TestSuiteResource.java; service:resources/drive/ ContextFileResource.java; service:resources/events/ EventResource.java, NotificationTemplateResource.java; service:resources/feeds/ FeedResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/tasks/ TaskResource.java; service:resources/teams/ RoleResource.java, UserResource.java; service:resources/types/ TypeResource.java; service:resources/usage/ UsageResource.java; service:security/ NoopAuthorizer.java; service:security/auth/ BasicAuthenticator.java; service:tasks/ TaskWorkflowHandler.java; service:util/ EntityUtil.java, OpenMetadataOperations.java, UserUtil.java; service:util/jdbi/ JdbiUtils.java; service:workflows/searchIndex/ PaginatedEntitiesSource.java, PaginatedEntityTimeSeriesSource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ OpenMetadataApplicationConfig.java, OpenMetadataApplicationConfigHolder.java; service:resources/settings/ SettingsCache.java; service:util/ EntityETag.java
- 쓰는 스키마 (4): schema:configuration/ openMetadataBaseUrlConfiguration.json; schema:settings/ settings.json; schema:type/ changeEvent.json, changeEventType.json

## RestoreEntityMessage.java
- 이 파일을 씀 (1): service:util/ WebsocketNotificationHandler.java

## RestoreEntityResponse.java
- 이 파일을 씀 (1): service:resources/ EntityResource.java

## SSLUtil.java
- 이 파일을 씀 (2): service:clients/pipeline/airflow/ AirflowRESTClient.java; service:search/ SearchUtils.java
- 이 파일이 씀 (1): service:exception/ UnhandledServerException.java

## SchemaFieldExtractor.java
- 이 파일을 씀 (1): service:resources/types/ TypeResource.java
- 이 파일이 씀 (4): service:jdbi3/ TypeRepository.java, EntityRepository.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SchemaProcessingException.java
- 쓰는 스키마 (3): schema:entity/ type.json; schema:type/ customProperty.json, include.json

## SearchUtils.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchClient.java; service:search/opensearch/ OpenSearchClient.java
- 쓰는 스키마 (3): schema:entity/data/ page.json, pageHierarchy.json; schema:type/ entityReference.json

## ServiceHierarchyCleanup.java
- 이 파일을 씀 (2): service:util/ EntityRelationshipCleanupUtil.java, OpenMetadataOperations.java
- 이 파일이 씀 (3): service:/ Entity.java; service:jdbi3/ CollectionDAO.java; service:util/ OpenMetadataOperations.java

## StartupTimer.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## SubscriptionUtil.java
- 이 파일을 씀 (7): service:apps/bundles/changeEvent/gchat/ GChatPublisher.java; service:apps/bundles/changeEvent/generic/ GenericPublisher.java; service:apps/bundles/changeEvent/msteams/ MSTeamsPublisher.java; service:apps/bundles/changeEvent/slack/ SlackEventPublisher.java; service:apps/bundles/insights/ DataInsightsReportApp.java; service:jdbi3/ NotificationTemplateRepository.java; service:notifications/recipients/context/ WebhookRecipient.java
- 이 파일이 씀 (19): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/changeEvent/ Destination.java; service:events/errors/ EventPublisherException.java; service:events/subscription/ AlertsRuleEvaluator.java; service:fernet/ Fernet.java; service:jdbi3/ CollectionDAO.java, ListFilter.java, UserRepository.java, EntityRepository.java; service:resources/feeds/ MessageParser.java; service:security/ SecurityUtil.java; service:util/ LineageGraphExplorer.java, OAuth2TokenManager.java, URLValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, SubscriptionAction.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (14): schema:entity/events/ webhook.json; schema:entity/events/authentication/ webhookBearerAuth.json, webhookOAuth2Config.json; schema:entity/feed/ thread.json; schema:entity/teams/ team.json, user.json; schema:events/ eventSubscription.json, statusContext.json, testDestinationStatus.json; schema:type/ changeEvent.json, entityReference.json, entityRelationship.json, include.json, profile.json

## TableUtil.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## TagUsageCleanup.java
- 이 파일을 씀 (2): service:apps/bundles/dataRetention/ DataRetention.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (5): service:jdbi3/ CollectionDAO.java, GlossaryTermRepository.java, TagRepository.java, EntityDAO.java; service:util/ OpenMetadataOperations.java
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## TokenUtil.java
- 이 파일을 씀 (5): service:resources/teams/ UserResource.java; service:security/ AuthenticationCodeFlowHandler.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java, SamlAuthServletHandler.java
- 쓰는 스키마 (7): schema:auth/ createPersonalToken.json, emailVerificationToken.json, jwtAuth.json, passwordResetToken.json, personalAccessToken.json, refreshToken.json; schema:entity/teams/ user.json

## URLValidator.java
- 이 파일을 씀 (5): service:notifications/recipients/context/ WebhookRecipient.java; service:resources/events/subscription/ EventSubscriptionResource.java; service:util/ OAuth2TokenManager.java, SubscriptionUtil.java, ValidationHttpUtil.java

## UserUtil.java
- 이 파일을 씀 (16): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; service:jdbi3/ AppRepository.java, UserRepository.java; service:resources/bots/ BotResource.java; service:resources/feeds/ SuggestionMapper.java; service:resources/teams/ UserResource.java; service:security/ AuthenticationCodeFlowHandler.java, NoopAuthorizer.java; service:security/auth/ AuthenticatorHandler.java, BasicAuthServletHandler.java, BasicAuthenticator.java, LdapAuthServletHandler.java, LdapAuthenticator.java, SamlAuthServletHandler.java; service:security/jwt/ JWTTokenGenerator.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, UserRepository.java; service:security/auth/ CatalogSecurityContext.java, SecurityConfigurationManager.java; service:security/jwt/ JWTTokenGenerator.java; service:util/ EntityUtil.java, PasswordUtil.java, RestUtil.java; service:util/email/ EmailUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ UserCreationException.java
- 쓰는 스키마 (14): schema:api/teams/ createTeam.json, createUser.json; schema:auth/ basicAuth.json, jwtAuth.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/teams/ role.json, team.json, user.json; schema:security/client/ openMetadataJWTClientConfig.json; schema:type/ changeEvent.json, changeEventType.json, entityReference.json, include.json, personaPreferences.json

## Utilities.java
- 이 파일을 씀 (2): service:apps/bundles/insights/ DataInsightsReportApp.java; service:search/ SearchIndexUtils.java

## ValidationErrorBuilder.java
- 이 파일을 씀 (9): service:jdbi3/ SystemRepository.java; service:security/auth/validator/ Auth0Validator.java, AzureAuthValidator.java, CognitoAuthValidator.java, CustomOidcValidator.java, GoogleAuthValidator.java, OidcDiscoveryValidator.java, OktaAuthValidator.java, SamlValidator.java
- 쓰는 스키마 (1): schema:system/ securityValidationResponse.json

## ValidationHttpUtil.java
- 이 파일을 씀 (8): service:security/auth/validator/ Auth0Validator.java, AzureAuthValidator.java, CognitoAuthValidator.java, CustomOidcValidator.java, GoogleAuthValidator.java, OidcDiscoveryValidator.java, OktaAuthValidator.java, SamlValidator.java
- 이 파일이 씀 (1): service:util/ URLValidator.java

## ValidatorUtil.java
- 이 파일을 씀 (5): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:jdbi3/ DataContractRepository.java, TableRepository.java, TypeRepository.java; service:resources/ EntityResource.java

## WebsocketNotificationHandler.java
- 이 파일을 씀 (10): service:events/ ChangeEventHandler.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ CreateRecognizerFeedbackApprovalTaskImpl.java; service:jdbi3/ KnowledgePageRepository.java, TaskRepository.java, TestSuiteRepository.java; service:resources/ EntityResource.java; service:resources/apps/ AppResource.java; service:resources/columns/ ColumnResource.java; service:resources/glossary/ GlossaryTermResource.java
- 이 파일이 씀 (15): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java; service:resources/feeds/ MessageParser.java; service:socket/ WebSocketManager.java; service:util/ BulkAssetsOperationMessage.java, CSVExportMessage.java, CSVImportMessage.java, DeleteEntityMessage.java, FullyQualifiedName.java, MoveGlossaryTermMessage.java, QueryRunnerMessage.java, RestoreEntityMessage.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:entity/feed/ thread.json; schema:entity/tasks/ task.json; schema:entity/teams/ team.json, user.json; schema:type/ bulkOperationResult.json, csvImportResult.json, entityReference.json, entityRelationship.json
