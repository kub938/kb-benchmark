# openmetadata-service/src/main/java/org/openmetadata/service/exception

서버 예외 클래스와 JAX-RS 예외 매퍼 모음. EntityNotFoundException, CatalogExceptionMessage, CatalogGenericExceptionMapper 등이 오류 응답 상태와 메시지를 만든다.

## AppException.java
- 이 파일을 씀 (5): service:apps/bundles/cache/ CacheWarmupApp.java; service:apps/bundles/insights/ DataInsightsReportApp.java; service:apps/bundles/rdf/ RdfIndexApp.java; service:apps/bundles/searchIndex/ SearchIndexApp.java; service:jdbi3/ AppRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (1): schema:entity/applications/ appExtension.json

## AuthenticationException.java
- 이 파일을 씀 (5): service:security/ AuthenticationCodeFlowHandler.java, OidcIdentityResolver.java, SamlIdentityResolver.java; service:security/auth/ SamlAuthServletHandler.java, SecurityConfigurationManager.java
- 이 파일이 씀 (1): service:exception/ WebServiceException.java

## BadCursorException.java
- 이 파일을 씀 (2): service:jdbi3/ ConversationFilter.java, TagRepository.java
- 이 파일이 씀 (1): service:exception/ BadRequestException.java

## BadRequestException.java
- 이 파일을 씀 (27): service:datacontract/odcs/ ODCSTestCaseMaterializer.java; service:exception/ BadCursorException.java, CatalogGenericExceptionMapper.java, JsonMappingExceptionMapper.java; service:jdbi3/ ContextFileRepository.java, ConversationRepository.java, DataContractRepository.java, EntityRepository.java, GlossaryTermRepository.java, IngestionPipelineRepository.java, LearningResourceRepository.java, SystemRepository.java, UserRepository.java, WorkflowDefinitionRepository.java; service:ontology/ RelationshipTypeResolver.java, TermRelationMutator.java; service:rdf/ GlossaryRdfImporter.java, SafeJsonLdModelParser.java; service:rdf/sql2sparql/ SparqlBuilder.java, SqlToSparqlTranslator.java; service:resources/ EntityResource.java; service:resources/apps/ AppMapper.java; service:resources/data/ DataContractMapper.java; service:resources/drive/ ContextFileResource.java; service:resources/rdf/ RdfReindexResource.java; service:resources/tasks/ TaskResource.java; service:util/ UserUtil.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## BulkLimitException.java
- 이 파일을 씀 (1): service:limits/ Limits.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## CatalogExceptionMessage.java
- 이 파일을 씀 (66): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java; service:/ Entity.java, ResourceRegistry.java, TypeRegistry.java; service:apps/ AbstractNativeApplication.java; service:apps/bundles/changeEvent/email/ EmailPublisher.java; service:apps/bundles/changeEvent/feed/ ActivityStreamPublisher.java; service:apps/bundles/changeEvent/gchat/ GChatPublisher.java; service:apps/bundles/changeEvent/generic/ GenericPublisher.java; service:apps/bundles/changeEvent/msteams/ MSTeamsPublisher.java; service:apps/bundles/changeEvent/slack/ SlackEventPublisher.java; service:events/subscription/ AlertUtil.java, EventsSubscriptionRegistry.java; service:exception/ CatalogGenericExceptionMapper.java; service:fernet/ Fernet.java; service:governance/workflows/ WorkflowEventConsumer.java; service:jdbi3/ AssetRepository.java, ClassificationRepository.java, ColumnUtil.java, ContainerRepository.java, DataContractRepository.java, DataProductRepository.java, DomainRepository.java, EntityDAO.java, EntityRepository.java, EntityTimeSeriesRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, KnowledgePageRepository.java, MetricRepository.java, MlModelRepository.java, PipelineRepository.java, PolicyRepository.java, RoleRepository.java, TagRepository.java, TaskRepository.java, TeamRepository.java, TestCaseRepository.java, TestDefinitionRepository.java, TimeSeriesDAOs.java, TypeRepository.java, UsageRepository.java, UserRepository.java; service:resources/ EntityResource.java; service:resources/apps/ AppResource.java; service:resources/bots/ BotMapper.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java; service:resources/feeds/ MessageParser.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/metrics/ MetricResource.java; service:resources/tags/ TagLabelUtil.java; service:resources/teams/ TeamMapper.java, UserResource.java; service:search/ GenericClient.java, SearchClient.java; service:security/ DefaultAuthorizer.java; service:security/auth/ AuthenticatorHandler.java, BasicAuthenticator.java, LdapAuthenticator.java, NoopAuthenticator.java; service:security/policyevaluator/ CompiledRule.java, PolicyEvaluator.java, RuleEvaluator.java; service:util/ EntityUtil.java, FullyQualifiedName.java, PasswordUtil.java
- 이 파일이 씀 (2): service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:api/teams/ createTeam.json; schema:entity/feed/ thread.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ team.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, entityReference.json, tagLabel.json

## CatalogGenericExceptionMapper.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:search/elasticsearch/ ElasticSearchEntityManager.java; service:search/opensearch/ OpenSearchEntityManager.java
- 이 파일이 씀 (11): service:exception/ BadRequestException.java, CatalogExceptionMessage.java, EntityNotFoundException.java, IngestionPipelineDeploymentException.java, PreconditionFailedException.java, UnhandledServerException.java; service:resources/rdf/ AgentSparqlTransport.java; service:rules/ RuleValidationException.java; service:security/ AuthenticationException.java, AuthorizationException.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## ConstraintViolationExceptionMapper.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## CustomExceptionMessage.java
- 이 파일을 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java; service:jdbi3/ SystemRepository.java; service:resources/docstore/ DocStoreMapper.java; service:resources/scim/ ScimResource.java; service:resources/teams/ UserResource.java; service:search/ GenericClient.java, SearchClient.java; service:security/auth/ AuthenticatorHandler.java, BasicAuthenticator.java, LdapAuthServletHandler.java, LdapAuthenticator.java, NoopAuthenticator.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## DataContractValidationException.java
- 이 파일을 씀 (1): service:jdbi3/ DataContractRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## EntityLockedException.java
- 이 파일을 씀 (2): service:jdbi3/ EntityRepository.java; service:lock/ HierarchicalLockManager.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## EntityMaskException.java
- 이 파일을 씀 (1): service:secrets/masker/ PasswordEntityMasker.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## EntityNotFoundException.java
- 이 파일을 씀 (156): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CompanyContextTool.java, EntityCreationSpec.java, PersonaSearchScope.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:/ Entity.java, TypeRegistry.java; service:aicontext/ AttachedKnowledgeBatch.java, PersonaContextAccess.java, PersonaContextBuilder.java; service:apps/ AbstractNativeApplication.java, ApplicationHandler.java; service:apps/bundles/autoPilot/ AutoPilotApp.java; service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ OwnerResolver.java; service:apps/bundles/insights/workflows/webAnalytics/processors/ WebAnalyticsEntityViewProcessor.java, WebAnalyticsUserActivityProcessor.java; service:apps/bundles/rdf/ RdfReindexAdmissionGuard.java; service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, OpenSearchBulkSink.java; service:context/center/ FileContextProcessingEngine.java, PageContextProcessingEngine.java; service:csv/ BulkImportVersioning.java, CsvImportExportJobHandler.java; service:datacontract/odcs/ ODCSImportAnalyzer.java, ODCSTestCaseMaterializer.java; service:events/lifecycle/handlers/ IncidentTcrsSyncHandler.java; service:events/scheduled/ EventSubscriptionScheduler.java; service:events/subscription/ AlertsRuleEvaluator.java; service:exception/ CatalogGenericExceptionMapper.java; service:governance/workflows/ WorkflowEventConsumer.java; service:governance/workflows/elements/nodes/automatedTask/impl/ RollbackEntityImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppImpl.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:jdbi3/ ActivityStreamRepository.java, AppRepository.java, AssetRepository.java, ClassificationRepository.java, ColumnRepository.java, ConversationRepository.java, DataContractRepository.java, DataInsightSystemChartRepository.java, DataProductRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, DirectoryRepository.java, DocumentRepository.java, DriveServiceRepository.java, EntityDAO.java, EntityRelationshipRepository.java, EntityRepository.java, EntityTimeSeriesRepository.java, EventSubscriptionRepository.java, FileRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, IngestionPipelineRepository.java, KnowledgePageRepository.java, LineageRepository.java, MetricRepository.java, MlModelRepository.java, PipelineRepository.java, RecognizerFeedbackRepository.java, SecurityServiceRepository.java, ServiceEntityRepository.java, SpreadsheetRepository.java, SystemRepository.java, TableRepository.java, TagRepository.java, TaskRepository.java, TeamRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestCaseResultRepository.java, TestDefinitionRepository.java, TokenRepository.java, UserRepository.java, WorksheetRepository.java; service:lineage/ LineageHydrator.java; service:migration/utils/V114/ MigrationUtil.java; service:migration/utils/v1100/ MigrationUtil.java; service:migration/utils/v1129/ MigrationUtil.java; service:migration/utils/v150/ MigrationUtil.java; service:migration/utils/v159/ MigrationUtil.java; service:migration/utils/v160/ MigrationUtil.java; service:migration/utils/v170/ MigrationUtil.java; service:migration/utils/v180/ MigrationUtil.java; service:migration/utils/v1910/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v201/ MigrationUtil.java; service:migration/utils/v203/ MigrationUtil.java, ServiceLineagePipelineRoutingMigration.java; service:migration/utils/v210/ DataContractEntityReferenceMigration.java, MigrationUtil.java; service:ontology/ RelationshipTypeResolver.java, TermRelationMutator.java; service:openlineage/ OpenLineageEntityResolver.java; service:rdf/ GlossaryRdfImporter.java, RdfRepository.java; service:rdf/agent/ AgentSparqlFailures.java; service:resources/ EntityResource.java; service:resources/activity/ ActivityResource.java; service:resources/apps/ AppResource.java; service:resources/context/ ContextMemoryResource.java; service:resources/data/ DataContractResource.java, ODCSTestCaseWriteGuard.java; service:resources/domains/ DataProductResource.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java; service:resources/drive/ ContextFileResource.java; service:resources/events/subscription/ EventSubscriptionResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/governance/ WorkflowDefinitionResource.java; service:resources/metrics/ MetricGroupResource.java, MetricResource.java; service:resources/settings/ SettingsCache.java; service:resources/teams/ UserResource.java; service:resources/types/ TypeResource.java; service:rules/ RuleEngine.java; service:search/ SearchIndexRetryWorker.java; service:search/indexes/ QueryCostRecordIndex.java, SearchIndex.java, TestCaseIndex.java, TestCaseResultIndex.java, TestSuiteIndex.java; service:secrets/ SecretsManagerUpdateService.java; service:security/ AuthenticationCodeFlowHandler.java, EmailFirstUserProvisioner.java, JwtFilter.java, NoopAuthorizer.java, SecurityUtil.java; service:security/auth/ BasicAuthServletHandler.java, BasicAuthenticator.java, BotTokenCache.java, LdapAuthServletHandler.java, LdapAuthenticator.java, UserTokenCache.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ CreateResourceContext.java, ResourceContext.java, RuleEvaluator.java, TeamHierarchyResolver.java; service:socket/ SocketAddressFilter.java, WebSocketManager.java; service:tasks/ TaskFieldValidator.java; service:util/ AppMarketPlaceUtil.java, EntityRelationshipCleanup.java, EntityUtil.java, OpenMetadataConnectionBuilder.java, OpenMetadataOperations.java, OrphanTestCaseCleanup.java, OrphanTestCaseRelationshipCleanup.java, UserUtil.java, WebsocketNotificationHandler.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## EntityRelationshipNotFoundException.java
- 이 파일을 씀 (1): service:jdbi3/ EntityRepository.java
- 이 파일이 씀 (1): service:exception/ UnhandledServerException.java

## EventSubscriptionJobException.java
- 이 파일을 씀 (1): service:apps/bundles/insights/ DataInsightsReportApp.java

## IncidentManagerException.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (1): schema:tests/ testCaseResolutionStatus.json

## IndexMappingHashException.java
- 이 파일을 씀 (1): service:search/ IndexMappingVersionTracker.java

## IngestionPipelineDeploymentException.java
- 이 파일을 씀 (4): service:clients/pipeline/airflow/ AirflowRESTClient.java; service:clients/pipeline/k8s/ K8sPipelineClient.java; service:exception/ CatalogGenericExceptionMapper.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ RunIngestionPipelineImpl.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## InvalidServiceConnectionException.java
- 이 파일을 씀 (4): service:resources/services/ ServiceEntityResource.java; service:secrets/ SecretsManager.java, SecretsUtil.java; service:secrets/converter/ TestServiceConnectionRequestClassConverter.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## JsonMappingExceptionMapper.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:exception/ BadRequestException.java

## LimitsException.java
- 이 파일을 씀 (1): service:limits/ AppLimits.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## OMErrorPageHandler.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:socket/ OpenMetadataAssetServlet.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:config/ OMWebConfiguration.java; service:config/web/ CspHeaderFactory.java; service:security/ CspNonceHandler.java

## OntologyAiProviderException.java
- 이 파일을 씀 (2): service:ontology/ OntologyAiOutputValidator.java, OntologyAiService.java
- 이 파일이 씀 (1): service:exception/ WebServiceException.java

## PreconditionFailedException.java
- 이 파일을 씀 (5): service:context/center/ ContextFileProcessingService.java; service:exception/ CatalogGenericExceptionMapper.java; service:jdbi3/ EntityRepository.java, SystemRepository.java; service:util/ EntityETag.java

## ReflectionException.java
- 이 파일을 씀 (2): service:secrets/converter/ ClassConverter.java; service:util/ ReflectionUtil.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## SearchIndexException.java
- 이 파일을 씀 (35): service:apps/bundles/insights/ DataInsightsApp.java, DataInsightsReportApp.java; service:apps/bundles/insights/processors/ CreateReportDataProcessor.java; service:apps/bundles/insights/sinks/ ReportDataSink.java; service:apps/bundles/insights/workflows/ DataInsightsWorkflow.java; service:apps/bundles/insights/workflows/costAnalysis/ CostAnalysisWorkflow.java; service:apps/bundles/insights/workflows/costAnalysis/processors/ AggregatedCostAnalysisReportDataAggregator.java, AggregatedCostAnalysisReportDataProcessor.java, DatabaseServiceTablesProcessor.java, RawCostAnalysisReportDataProcessor.java; service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java; service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsElasticSearchProcessor.java, DataInsightsEntityEnricherProcessor.java, DataInsightsOpenSearchProcessor.java; service:apps/bundles/insights/workflows/webAnalytics/ WebAnalyticsWorkflow.java; service:apps/bundles/insights/workflows/webAnalytics/processors/ WebAnalyticsEntityViewProcessor.java, WebAnalyticsUserActivityAggregator.java, WebAnalyticsUserActivityProcessor.java; service:apps/bundles/insights/workflows/webAnalytics/sources/ PaginatedWebAnalyticEventDataSource.java; service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, ElasticSearchIndexSink.java, OpenSearchBulkSink.java, OpenSearchIndexSink.java; service:apps/bundles/searchIndex/distributed/ PartitionWorker.java; service:search/elasticsearch/ ElasticSearchEntitiesProcessor.java, ElasticSearchEntityTimeSeriesProcessor.java, ElasticSearchIndexSink.java; service:search/opensearch/ OpenSearchEntitiesProcessor.java, OpenSearchEntityTimeSeriesProcessor.java, OpenSearchIndexSink.java; service:workflows/interfaces/ Processor.java, Sink.java, Source.java; service:workflows/searchIndex/ PaginatedEntitiesSource.java, PaginatedEntityTimeSeriesSource.java
- 쓰는 스키마 (1): schema:system/ indexingError.json

## SecretsManagerException.java
- 이 파일을 씀 (6): service:secrets/ AzureKVSecretsManager.java, ExternalSecretsManager.java, GCPSecretsManager.java, InMemorySecretsManager.java, KubernetesSecretsManager.java, SecretsManager.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## SecretsManagerUpdateException.java
- 이 파일을 씀 (3): service:secrets/ GCPSecretsManager.java, KubernetesSecretsManager.java, SecretsManagerUpdateService.java

## SystemSettingsException.java
- 이 파일을 씀 (4): service:resources/system/ SearchSettingsHandler.java, SystemResource.java; service:util/ GlossaryTermRelationSettingsUtil.java, OpenMetadataBaseUrlValidator.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## TaskStateConflictException.java
- 이 파일을 씀 (1): service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## UnhandledServerException.java
- 이 파일을 씀 (21): service:apps/bundles/autoPilot/ AutoPilotApp.java; service:apps/bundles/insights/search/ DataInsightsSearchInterface.java; service:apps/scheduler/ AppScheduler.java; service:exception/ CatalogGenericExceptionMapper.java, EntityRelationshipNotFoundException.java; service:formatter/decorators/ EmailMessageDecorator.java, GChatMessageDecorator.java, MSTeamsMessageDecorator.java, MessageDecorator.java, SlackMessageDecorator.java; service:governance/workflows/ WorkflowHandler.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppImpl.java; service:jdbi3/ TestCaseRepository.java, UsageRepository.java; service:logstorage/ DefaultLogStorage.java; service:resources/search/ SearchResource.java; service:resources/system/ SystemResource.java; service:secrets/ SecretsManagerUpdateService.java; service:security/ MultiUrlJwkProvider.java; service:util/ ParallelStreamUtil.java, SSLUtil.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## VectorDimensionException.java

## WebServiceException.java
- 이 파일을 씀 (2): service:exception/ AuthenticationException.java, OntologyAiProviderException.java
