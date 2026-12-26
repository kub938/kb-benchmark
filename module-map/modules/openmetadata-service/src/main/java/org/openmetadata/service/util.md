# openmetadata-service/src/main/java/org/openmetadata/service/util

서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 ODCSConverter, ODPSConverter 같은 데이터 계약 형식 변환기와 엔티티 관계 정리, 파티션 관리, CSV 메시지 모델이 있다.

## ActivityStreamPartitionManager.java
- 이 파일이 씀 (3): service:/ Entity.java, OpenMetadataApplicationConfigHolder.java; service:jdbi3/locator/ ConnectionType.java

## AppMarketPlaceUtil.java
- 이 파일을 씀 (2): service:resources/apps/ AppMarketPlaceResource.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (10): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ AppMarketPlaceRepository.java, AppRepository.java, EntityRepository.java, PolicyRepository.java, RoleRepository.java, TeamRepository.java; service:resources/apps/ AppMarketPlaceMapper.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/applications/marketplace/ appMarketPlaceDefinition.json, createAppMarketPlaceDefinitionReq.json; schema:entity/teams/ role.json; schema:type/ entityReference.json, include.json

## AsciiTable.java
- 이 파일을 씀 (3): service:migration/api/ MigrationWorkflow.java; service:util/ OpenMetadataOperations.java; service:util/dbtune/ DbTuneReport.java

## AsyncService.java
- 이 파일을 씀 (27): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:/ OpenMetadataApplication.java; service:apps/bundles/dataContracts/ SchemaContractTableValidator.java; service:attachments/ AzureAssetService.java, InMemoryAssetService.java, S3AssetService.java; service:audit/ AuditLogRepository.java; service:governance/approval/ ChangeRequestService.java; service:governance/workflows/ LifecycleRestart.java, WorkflowRunTermination.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:jdbi3/ DataContractInheritedResultsCleanup.java, DataQualityDimensionRepository.java, GlossaryTermPendingLabels.java, IngestionPipelineRepository.java, TableRepository.java, TestCaseRepository.java, TestDefinitionRepository.java, TestSuiteRepository.java, UserRepository.java; service:rdf/ RdfUpdater.java; service:resources/ EntityResource.java; service:resources/ai/ AuditPackGenerator.java; service:resources/apps/ AppResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/search/ SearchResource.java; service:search/ SearchEntityTypeCounts.java
- 이 파일이 씀 (2): service:config/ AsyncOperationsConfiguration.java; service:util/ BoundedAsyncExecutor.java

## AuthenticationMechanismBuilder.java
- 이 파일을 씀 (2): service:secrets/ SecretsManager.java; service:secrets/masker/ PasswordEntityMasker.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverterFactory.java, ClassConverter.java
- 쓰는 스키마 (3): schema:auth/ jwtAuth.json, ssoAuth.json; schema:entity/teams/ user.json

## AwsCredentialsUtil.java
- 이 파일을 씀 (3): service:llm/ BedrockCompletionClient.java; service:search/opensearch/ OpenSearchClient.java; service:search/vector/client/ BedrockEmbeddingClient.java
- 쓰는 스키마 (1): schema:security/credentials/ awsBaseConfig.json

## BoundedAsyncExecutor.java
- 이 파일을 씀 (1): service:util/ AsyncService.java

## BoundedJsonPatch.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ PatchEntityTool.java; service:/ JsonPatchMessageBodyReader.java

## BulkAssetsOperationMessage.java
- 이 파일을 씀 (1): service:util/ WebsocketNotificationHandler.java
- 쓰는 스키마 (1): schema:type/ bulkOperationResult.json

## BulkAssetsOperationResponse.java
- 이 파일을 씀 (1): service:resources/ EntityResource.java

## CSVExportMessage.java
- 이 파일을 씀 (2): service:csv/ CsvImportExportJobHandler.java; service:util/ WebsocketNotificationHandler.java

## CSVExportResponse.java
- 이 파일을 씀 (14): service:resources/ EntityResource.java; service:resources/audit/ AuditLogResource.java; service:resources/databases/ DatabaseResource.java, DatabaseSchemaResource.java; service:resources/dqtests/ TestCaseResource.java; service:resources/glossary/ GlossaryResource.java; service:resources/lineage/ LineageResource.java; service:resources/metrics/ MetricResource.java; service:resources/search/ SearchResource.java; service:resources/services/database/ DatabaseServiceResource.java; service:resources/services/security/ SecurityServiceResource.java; service:resources/tags/ ClassificationResource.java; service:resources/teams/ TeamResource.java, UserResource.java

## CSVImportMessage.java
- 이 파일을 씀 (2): service:csv/ CsvImportExportJobHandler.java; service:util/ WebsocketNotificationHandler.java
- 쓰는 스키마 (1): schema:type/ csvImportResult.json

## CSVImportResponse.java
- 이 파일을 씀 (1): service:resources/ EntityResource.java

## ChangeEventJsonUtils.java
- 이 파일을 씀 (3): service:events/consumer/ledger/ UnprocessedEvents.java; service:events/consumer/schedule/ EventSubscriptionScheduler.java; service:jdbi3/ AccessControlDAOs.java
- 이 파일이 씀 (2): openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## ChildFieldResolver.java
- 이 파일을 씀 (19): service:aicontext/ ConceptContextBuilder.java, ConceptContextCatalog.java; service:jdbi3/ AssetEditService.java, AssetLabelEdits.java, ChildFieldPageReader.java, ColumnRepository.java, DashboardDataModelRepository.java, DataContractRepository.java, EntityPatchBatch.java, EntityRepository.java, GlossaryTermRepository.java, LineageRepository.java, TableRepository.java; service:ontology/ OntologyBindingRules.java; service:resources/ EntityResource.java; service:tasks/ TaskFieldTarget.java; service:util/ EntityFieldPath.java, FieldPathUtils.java, FullyQualifiedName.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, FieldInterface.java
- 쓰는 스키마 (6): schema:entity/data/ mlmodel.json, pipeline.json, searchIndex.json, table.json; schema:type/ include.json, schema.json

## ClasspathScanIndex.java
- 이 파일을 씀 (2): service:/ Entity.java; service:resources/ CollectionRegistry.java
- 이 파일이 씀 (3): service:jdbi3/ Repository.java; service:resources/ Collection.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ Function.java

## CustomParameterNameProvider.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## DIContainer.java
- 이 파일을 씀 (9): service:alerting/ AlertConsumers.java, AlertPublisher.java; service:audit/ AuditLogConsumer.java; service:events/consumer/ AbstractEventConsumer.java, AlertTick.java, ConsumerJob.java, ConsumerLoader.java, ConsumerProvider.java; service:events/consumer/schedule/ EventSubscriptionScheduler.java

## DataInsightFormulaEvaluator.java
- 이 파일을 씀 (2): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchDynamicChartAggregatorInterface.java; service:search/opensearch/dataInsightAggregator/ OpenSearchDynamicChartAggregatorInterface.java
- 이 파일이 씀 (1): service:jdbi3/ DataInsightSystemChartRepository.java

## DateStrings.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java

## DeleteEntityMessage.java
- 이 파일을 씀 (1): service:util/ WebsocketNotificationHandler.java

## DeleteEntityResponse.java
- 이 파일을 씀 (3): service:jdbi3/ TestSuiteRepository.java; service:resources/ EntityResource.java; service:resources/apps/ AppResource.java

## DescriptionSanitizer.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java; service:aicontext/ PromptText.java

## DomainLineageRecovery.java
- 이 파일을 씀 (4): service:jdbi3/ CoreRelationshipDAOs.java, SystemRepository.java; service:util/ LineageDomainInheritors.java, OpenMetadataOperations.java
- 이 파일이 씀 (2): service:/ Entity.java; service:jdbi3/ CoreRelationshipDAOs.java

## DurationUtil.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/ CreateTask.java

## EntityETag.java
- 이 파일을 씀 (9): service:context/review/ GuardedMemoryPatch.java; service:governance/workflows/ RegistryReviewNotes.java; service:governance/workflows/elements/nodes/automatedTask/impl/ RollbackEntityImpl.java; service:jdbi3/ AISkillRepository.java, EntityRepository.java; service:resources/ai/ AIGovernanceResource.java; service:resources/dqtests/ TestCaseResource.java; service:resources/filters/ ETagResponseFilter.java; service:util/ RestUtil.java
- 이 파일이 씀 (4): service:exception/ PreconditionFailedException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## EntityFieldPath.java
- 이 파일을 씀 (10): service:jdbi3/ APIEndpointRepository.java, ChangeSummarizer.java, EntityRepository.java, MlModelRepository.java, PipelineRepository.java, SearchIndexRepository.java, TopicRepository.java; service:tasks/ TaskFieldTarget.java, TaskWorkflowHandler.java; service:util/ FieldPathUtils.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:util/ ChildFieldResolver.java, FieldProperty.java, FullyQualifiedName.java

## EntityFieldUtils.java
- 이 파일을 씀 (6): service:governance/workflows/elements/nodes/automatedTask/impl/ SetEntityAttributeImpl.java; service:jdbi3/ ClassificationRepository.java, GlossaryRepository.java, MetricRepository.java; service:resources/ai/ AIGovernanceWorkflowService.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (10): service:/ Entity.java; service:events/ ChangeEvents.java; service:governance/ EntityStatusAdapter.java; service:jdbi3/ EntityRepository.java; service:resources/tags/ TagLabelUtil.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (11): schema:entity/classification/ tag.json; schema:entity/data/ glossaryTerm.json; schema:entity/teams/ team.json, user.json; schema:type/ assetCertification.json, changeEvent.json, changeEventType.json, entityReference.json, include.json, status.json, tagLabel.json

## EntityHierarchyList.java
- 이 파일을 씀 (1): service:resources/domains/ DomainResource.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (1): schema:type/ entityHierarchy.json

## EntityRelationshipCleanup.java
- 이 파일을 씀 (2): service:util/ EntityRelationshipCleanupUtil.java, OpenMetadataOperations.java
- 이 파일이 씀 (11): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, CoreRelationshipDAOs.java, EntityRepository.java, EntityTimeSeriesRepository.java; service:util/ OpenMetadataOperations.java; service:util/relationshipcleanup/ BatchEntityExistenceResolver.java, DefaultRelationshipValidator.java, LineageRelationshipValidator.java, RelationshipValidator.java
- 쓰는 스키마 (1): schema:type/ entityRelationship.json

## EntityRelationshipCleanupUtil.java
- 이 파일을 씀 (2): service:apps/bundles/dataRetention/ DataRetention.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (3): service:jdbi3/ CollectionDAO.java; service:util/ EntityRelationshipCleanup.java, ServiceHierarchyCleanup.java

## EntityUrls.java
- 이 파일을 씀 (1): service:alerting/content/template/handlebars/helpers/ BuildEntityUrlHelper.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (5): schema:entity/data/ dataContract.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:tests/ testCase.json; schema:type/ entityReference.json, include.json

## EntityUtil.java
- 이 파일을 씀 (282): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:/ Entity.java, TypeRegistry.java; service:alerting/content/template/handlebars/helpers/ BuildEntityUrlHelper.java; service:alerting/definition/ AlertCatalog.java; service:alerting/matching/ AlertsRuleEvaluator.java; service:apps/bundles/dataContracts/ DataContractValidationApp.java, SchemaContractTableValidator.java; service:apps/bundles/insights/workflows/webAnalytics/processors/ WebAnalyticsUserActivityProcessor.java; service:apps/bundles/rdf/ RdfReindexer.java; service:cache/ BundleWarmupBatcher.java; service:context/entity/ DefaultContextEntityPromptLoader.java; service:csv/ BulkImportVersioning.java; service:datacontract/odcs/ ODCSTestCaseMaterializer.java; service:events/ ChangeEvents.java; service:glossary/ GlossaryTermPropertyRemoval.java; service:governance/approval/ ApprovalGate.java, GovernanceApprovalRegistry.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, StatusUpdateTasks.java, WorkflowFailureListener.java, WorkflowTaskCloser.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ RunIngestionPipelineImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppImpl.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalAssigneeRules.java; service:governance/workflows/inheritance/ ChildrenCreatedAfter.java; service:governance/workflows/util/ ApprovalCycleHistory.java; service:jdbi3/ AIApplicationConsumerRepository.java, AIApplicationRepository.java, AIFrameworkControlRepository.java, AIGovernanceFrameworkRepository.java, AIGovernancePolicyRepository.java, AISkillRepository.java, APICollectionRepository.java, APIEndpointRepository.java, AnnouncementRepository.java, AppMarketPlaceRepository.java, AppRepository.java, AssetEditService.java, AssetLabelEdits.java, AuditReportRepository.java, BotRepository.java, ChangeSummarizer.java, ChartRepository.java, ClassificationRepository.java, ContainerRepository.java, ContextFileContentRepository.java, ContextFileRepository.java, ContextMemoryRepository.java, ConversationRepository.java, CoreRelationshipDAOs.java, DashboardDataModelRepository.java, DashboardRepository.java, DataContractInheritedResultsCleanup.java, DataContractRepository.java, DataInsightChartRepository.java, DataInsightSystemChartRepository.java, DataProductRepository.java, DataQualityDimensionRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, DirectoryRepository.java, DocumentRepository.java, DomainRepository.java, DriveServiceRepository.java, EntityPatchBatch.java, EntityPermissionFilteredPage.java, EntityProfileRepository.java, EntityRelationshipRepository.java, EntityRepository.java, EntityTimeSeriesRepository.java, EventSubscriptionRepository.java, FileRepository.java, FolderRepository.java, GlossaryRepository.java, GlossaryTermPropertyPurge.java, GlossaryTermRepository.java, IngestionPipelineRepository.java, IntakeFormRepository.java, KnowledgePageRepository.java, KpiRepository.java, LLMModelRepository.java, LearningResourceRepository.java, ListFilter.java, McpServerRepository.java, MetricGroupRepository.java, MetricRepository.java, MlModelRepository.java, NotificationTemplateRepository.java, OntologyChangeSetRepository.java, OntologyConceptRepository.java, OntologyEntityRepository.java, OntologyPropertyRepository.java, OntologyReleaseRepository.java, OntologyRepository.java, PersonaRepository.java, PipelineRepository.java, PolicyRepository.java, QueryDomainInheritance.java, QueryRepository.java, ReadPlanner.java, RecognizerFeedbackRepository.java, RelationshipTypeRepository.java, ReportRepository.java, RoleRepository.java, SearchIndexRepository.java, SecurityServiceRepository.java, ServiceEntityRepository.java, ServicesOverviewRepository.java, SpreadsheetRepository.java, StoredProcedureRepository.java, SystemRepository.java, TableMetadataLoader.java, TableRepository.java, TagRepository.java, TaskFormSchemaRepository.java, TaskRepository.java, TeamRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestCaseResultRepository.java, TestConnectionDefinitionRepository.java, TestDefinitionRepository.java, TestSuiteRepository.java, TopicRepository.java, TypeRepository.java, UsageRepository.java, UserRepository.java, WebAnalyticEventRepository.java, WorkflowDefinitionRepository.java, WorkflowRepository.java, WorksheetRepository.java; service:lineage/ LineageHydrator.java; service:mapper/ EntityMapper.java; service:migration/api/ MigrationWorkflow.java; service:migration/utils/ LongStatementsUtil.java, MigrationFile.java, SearchSettingsMergeUtil.java, SqlUnit.java; service:migration/utils/V112/ MigrationUtil.java; service:migration/utils/V114/ MigrationUtil.java; service:migration/utils/V117/ MigrationUtil.java; service:migration/utils/v110/ MigrationUtil.java; service:migration/utils/v1102/ MigrationUtil.java; service:migration/utils/v1105/ MigrationUtil.java; service:migration/utils/v1110/ MigrationUtil.java; service:migration/utils/v1122/ MigrationUtil.java; service:migration/utils/v1125/ MigrationUtil.java; service:migration/utils/v1130/ MigrationUtil.java, QuartzTablePurge.java; service:migration/utils/v1131/ MigrationUtil.java; service:migration/utils/v1133/ MigrationUtil.java; service:migration/utils/v170/ MigrationUtil.java; service:migration/utils/v171/ MigrationUtil.java; service:migration/utils/v190/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v201/ MigrationUtil.java; service:migration/utils/v205/ OverrideMetadataRestore.java; service:migration/utils/v208/ MigrationUtil.java, WorkflowRedeployMigration.java; service:migration/utils/v210/ CreationAuditMigration.java, CustomPropertyReferenceMigration.java, DeltaLakeRetirementMigration.java; service:monitoring/ UserMetricsServlet.java; service:ontology/ OntologyBindingAccess.java, OntologyCheckProposals.java, OntologyCheckReconciler.java, OntologyConceptQueryService.java, RepositoryOntologyBulkTermCatalog.java; service:rdf/ DatabaseRdfQualityEvidenceSource.java, RdfQualityEvidence.java; service:resources/ EntityResource.java, EntityTimeSeriesResource.java; service:resources/activity/ ActivityResource.java; service:resources/ai/ AIApplicationMapper.java, AIFrameworkControlMapper.java, AIGovernanceAssetReader.java, AIGovernanceFrameworkMapper.java, AuditPackGenerator.java, AuditReportMapper.java, DashboardRollup.java, LLMModelMapper.java, McpServerMapper.java; service:resources/apis/ APICollectionMapper.java, APIEndpointMapper.java; service:resources/apps/ AppMapper.java, AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/bots/ BotMapper.java; service:resources/charts/ ChartMapper.java; service:resources/context/ ContextMemoryResource.java; service:resources/dashboards/ DashboardMapper.java; service:resources/data/ DataContractMapper.java, DataContractResource.java; service:resources/databases/ DatabaseMapper.java, DatabaseSchemaMapper.java, StoredProcedureMapper.java, TableMapper.java; service:resources/datainsight/system/ DataInsightSystemChartResource.java; service:resources/datamodels/ DashboardDataModelMapper.java; service:resources/domains/ DataProductMapper.java, DomainMapper.java, DomainResource.java; service:resources/dqtests/ TestCaseMapper.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java, TestCaseWriteAuthRequests.java, TestSuiteResource.java; service:resources/drive/ ContextFileMapper.java, ContextFileResource.java, FolderMapper.java, FolderResource.java; service:resources/drives/ DirectoryMapper.java, FileMapper.java, SpreadsheetMapper.java, WorksheetMapper.java; service:resources/feeds/ AnnouncementResource.java; service:resources/glossary/ GlossaryTermMapper.java, GlossaryTermResource.java; service:resources/governance/ WorkflowDefinitionResource.java, WorkflowInstanceResource.java; service:resources/knowledge/ KnowledgePageResource.java; service:resources/kpi/ KpiMapper.java; service:resources/lineage/ LineageEdgeAccess.java; service:resources/metrics/ MetricGroupMapper.java, MetricMapper.java, MetricResource.java; service:resources/mlmodels/ MlModelMapper.java; service:resources/ontology/ RelationshipTypeMapper.java; service:resources/permissions/ PermissionsResource.java; service:resources/pipelines/ PipelineMapper.java, PipelineResource.java; service:resources/query/ QueryMapper.java, QueryResource.java; service:resources/searchindex/ SearchIndexMapper.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java, ServiceProgressSubscriber.java; service:resources/settings/ SettingsCache.java; service:resources/storages/ ContainerMapper.java; service:resources/system/ SystemResource.java; service:resources/tags/ TagLabelUtil.java, TagMapper.java, TagResource.java; service:resources/tasks/ TaskResource.java; service:resources/teams/ PersonaMapper.java, RoleMapper.java, TeamMapper.java, TeamResource.java, UserMapper.java, UserResource.java; service:resources/topics/ TopicMapper.java; service:resources/types/ TypeResource.java; service:search/ SearchRepository.java; service:search/vector/ ChildChunkAccessRefresh.java; service:secrets/ SecretsManagerUpdateService.java; service:security/ ColumnFieldAccess.java, ViewOperations.java; service:security/auth/ BasicAuthenticator.java, BotTokenCache.java, TestLoginCredentialHandler.java; service:security/listaccess/ TeamPolicySnapshot.java; service:security/policyevaluator/ CreateResourceContext.java, PolicyConditionUpdater.java, ResourceContext.java, RowDecisionGate.java, TestCaseResourceContext.java; service:tasks/ TaskAssigneeCleanup.java; service:util/ EntityFieldUtils.java, FlowableCleanup.java, FullyQualifiedName.java, OpenMetadataConnectionBuilder.java, OpenMetadataOperations.java, OrphanTestCaseCleanup.java, PerRequestContextCleaner.java, RequestEntityCache.java, SchemaFieldExtractor.java, SharedInheritanceScope.java, UserUtil.java
- 이 파일이 씀 (28): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ AccessControlDAOs.java, CoreRelationshipDAOs.java, DomainFilterExclusions.java, DomainNavFilter.java, EntityRepository.java, ListFilter.java, RoleRepository.java, Filter.java; service:resources/feeds/ MessageParser.java; service:search/ SearchListFilter.java, SearchRepository.java; service:security/ ActiveDomainContext.java, DefaultAuthorizer.java, ImpersonationContext.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ ResourceContext.java, ResourceContextInterface.java, SubjectContext.java; service:util/ FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, FieldInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (27): schema:entity/classification/ tag.json; schema:entity/data/ container.json, glossaryTerm.json, mlmodel.json, pipeline.json, searchIndex.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json, rule.json; schema:type/ aiContext.json, auditLog.json, basic.json, bulkTaskOperationResult.json, changeEvent.json, customProperty.json, entityHistory.json, entityReference.json, entityRelationship.json, entityUsage.json, glossaryApprovalPayload.json, include.json, ontologyShapeConstraint.json, ownerConfig.json, profile.json, schema.json, tagLabel.json, usageDetails.json

## EntityWithType.java
- 이 파일을 씀 (1): service:jdbi3/ DataProductRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## FieldPathUtils.java
- 이 파일을 씀 (2): service:tasks/ TaskFieldTarget.java, TaskWorkflowHandler.java
- 이 파일이 씀 (4): service:util/ ChildFieldResolver.java, EntityFieldPath.java, FieldProperty.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## FieldProperty.java
- 이 파일을 씀 (4): service:tasks/ TaskFieldTarget.java, TaskWorkflowHandler.java; service:util/ EntityFieldPath.java, FieldPathUtils.java

## FilteredListScan.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ ReadableTestDefinitions.java; service:resources/ EntityResource.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java

## FlowableCleanup.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (8): service:/ Entity.java; service:governance/workflows/ WorkflowHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:jdbi3/ WorkflowDefinitionRepository.java, EntityRepository.java, ListFilter.java; service:util/ EntityUtil.java, OpenMetadataOperations.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowDefinition.json

## FreshReadScope.java
- 이 파일을 씀 (33): service:context/center/ ContextFileProcessingService.java, ContextProcessingEngine.java, MemoryGlossaryDerivationJobHandler.java, MemoryLinkWrites.java, MemorySourceLifecycle.java; service:governance/approval/ ChangeApplyService.java; service:governance/workflows/ OntologyApprovalWorkflow.java, OntologyReviewReconciler.java, WorkflowHandler.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/inheritance/ InheritedChange.java, ParentChange.java; service:jdbi3/ EntityRepository.java, LineageRepository.java, OntologyAxiomRepository.java, OntologyConceptBindingStore.java, OntologyRepository.java, TaskRepository.java; service:ontology/ NativeOntologyDataGraphPager.java, OntologyCheckReconciler.java, OntologyConceptBindingService.java, OntologyConceptQueryService.java, OntologyMappingHealthService.java, OntologyReleaseActivation.java, OntologyStatementService.java, OntologyTableMappings.java, OntologyWorkingSnapshot.java; service:rdf/ RdfProjectionLoaders.java; service:search/ OntologyTermSearch.java; service:security/auth/ BotTokenCache.java; service:security/policyevaluator/ SubjectCache.java; service:tasks/ DerivedAssigneeRefresh.java; service:util/ LineageDomainRollups.java
- 이 파일이 씀 (1): service:util/ RequestEntityCache.java

## FullyQualifiedName.java
- 이 파일을 씀 (237): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ ColumnLineageScope.java, CompanyContextTool.java, CreateEntityTool.java, LineageEdgeFilter.java, SearchMetadataTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ CsvRecordOrderer.java, EntityCsv.java; service:/ Entity.java, TypeRegistry.java; service:aicontext/ ConceptContextBuilder.java, MetricColumnResolver.java, PersonaContextBuilder.java; service:alerting/matching/ AlertsRuleEvaluator.java; service:apps/ AbstractNativeApplication.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps/ TestCaseParentStep.java; service:apps/bundles/rdf/ RdfReindexer.java; service:apps/bundles/searchIndex/ DistributedIndexingStrategy.java; service:apps/bundles/searchIndex/distributed/ PartitionCalculator.java; service:audit/ AuditLogRepository.java; service:cache/ BundleWarmupBatcher.java, CacheKeys.java; service:context/center/ ContextMemoryExtractor.java, MemoryCopy.java; service:csv/ CsvAsyncJobManager.java, CsvImportExportJobHandler.java; service:datacontract/odcs/ ODCSExportContext.java, ODCSImportCompatibility.java, ODCSLegacyQuality.java, ODCSQualityRuleExporter.java, ODCSShapeNormalizer.java, ODCSSlaColumn.java, ODCSTableTarget.java, ODCSV22Mapper.java, ODCSV30Mapper.java, ODCSV31Mapper.java; service:docstore/ PersonaLayoutDocument.java; service:glossary/ GlossaryTermPropertyGuard.java, GlossaryTermPropertyScopes.java; service:governance/approval/ ApprovalGate.java; service:governance/workflows/ ApprovalStepRuntime.java; service:governance/workflows/elements/nodes/userTask/impl/ SetApprovalAssigneesImpl.java; service:governance/workflows/inheritance/ InheritedChangeFanOut.java; service:governance/workflows/util/ ApprovalCycleDiff.java; service:jdbi3/ AIApplicationRepository.java, AIFrameworkControlRepository.java, AISkillRepository.java, APICollectionRepository.java, APIEndpointRepository.java, AccessControlDAOs.java, ActivityStreamRepository.java, AnnouncementRepository.java, ApprovedGlossaryTermGuard.java, AssetTagLabelService.java, BulkEntityCreator.java, ChangeSummarizer.java, ChartRepository.java, ClassificationRepository.java, ClassificationTagDAOs.java, ColumnUtil.java, ContainerRepository.java, ContextFileContentRepository.java, ContextFileRepository.java, ContextMemoryRepository.java, ConversationFilter.java, ConversationRepository.java, CoreRelationshipDAOs.java, DashboardDataModelRepository.java, DashboardRepository.java, DataAssetServiceDAOs.java, DataInsightSystemChartRepository.java, DataProductRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, DirectoryRepository.java, DomainRepository.java, DriveServiceRepository.java, EntityDAO.java, EntityDataDAOs.java, EntityPermissionFilteredPage.java, EntityRepository.java, FileRepository.java, FolderRepository.java, FqnKeyedRowCleanup.java, GlossaryRepository.java, GlossaryTermPendingLabels.java, GlossaryTermPropertyPurge.java, GlossaryTermRepository.java, GovernanceDAOs.java, IngestionPipelineRepository.java, KnowledgeAssetDAOs.java, KnowledgePageRepository.java, LLMModelRepository.java, LearningResourceRepository.java, LineageRepository.java, ListFilter.java, McpServerRepository.java, McpServiceRepository.java, MetricObservabilityBuilder.java, MetricRepository.java, MlModelRepository.java, OntologyEntityRepository.java, OntologyPropertyRepository.java, PipelineRepository.java, QueryRepository.java, RelationshipTypeRepository.java, SearchIndexRepository.java, SecurityServiceRepository.java, ServiceHealthProvider.java, SpreadsheetRepository.java, StoredProcedureRepository.java, TableMetadataLoader.java, TableRepository.java, TagRepository.java, TaskFormSchemaRepository.java, TaskRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestDefinitionRepository.java, TestSuiteRepository.java, TimeSeriesDAOs.java, TopicRepository.java, UserRepository.java, WebAnalyticEventRepository.java, WorkflowDocStoreDAOs.java, WorkflowInstanceStateRepository.java, WorksheetRepository.java; service:jobs/ GenericBackgroundWorker.java; service:migration/utils/ EntityFqnHolders.java, PiiRecognizerMigrationUtil.java; service:migration/utils/V114/ MigrationUtil.java; service:migration/utils/v110/ MigrationUtil.java; service:migration/utils/v111/ MigrationUtilV111.java; service:migration/utils/v1112/ MigrationUtil.java; service:migration/utils/v1120/ MigrationUtil.java; service:migration/utils/v11210/ MigrationUtil.java; service:migration/utils/v1125/ MigrationUtil.java; service:migration/utils/v1130/ MigrationUtil.java; service:migration/utils/v1131/ MigrationUtil.java; service:migration/utils/v160/ MigrationUtil.java; service:migration/utils/v170/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v205/ RemovedMetadata.java; service:migration/utils/v210/ ContextFileFqnRepair.java, ConversationMigration.java, CustomPropertyReferenceMigration.java, DottedServiceFqnMigration.java, MicroStrategyChartRename.java, MlFeatureTagBackfill.java, OntologyMigration.java, ServiceLineagePipelineHopRepairMigration.java; service:migration/utils/v212/ RelationshipTypeRepair.java; service:migration/utils/v220/ PersonalDateRecognizerMigration.java; service:monitoring/ IngestionProgressTracker.java; service:ontology/ LegacyRelationshipTypeMapper.java, LegacyRelationshipTypeSynchronizer.java, NativeOntologyDataGraphService.java, OntologyAiDomainDraftFactory.java, OntologyBulkCsvPlanner.java, OntologyBulkJobManager.java, OntologyCheckReconciler.java, OntologyConceptBindingService.java, OntologyConceptSqlGenerator.java, OntologyCountReader.java, OntologyDeclaredJoins.java, OntologyFindReplacePlanner.java, OntologyHopJoins.java, OntologyImpactService.java, OntologyPatternDraftFactory.java, OntologyReleaseCapture.java, OntologySelectText.java, RelationshipTypeReferenceNames.java, RelationshipTypeResolver.java; service:openlineage/ OpenLineageEntityCreator.java, OpenLineageTopicResolver.java; service:rdf/ DatabaseRdfQualityEvidenceSource.java, GlossaryRdfImporter.java, NativeOntologyRdfImporter.java, RdfRestoreSources.java, SavedSparqlQueryDocumentCodec.java; service:rdf/translator/ LiveTagLookup.java, RdfPropertyMapper.java, RdfTableKeyMapper.java; service:resources/ai/ FrameworkSeedLoader.java; service:resources/databases/ TableResource.java; service:resources/domains/ DataProductResource.java; service:resources/dqtests/ TestCaseResolutionStatusMapper.java, TestCaseResolutionStatusResource.java, TestSuiteResource.java; service:resources/entityProfiles/ EntityProfileResource.java; service:resources/feeds/ AnnouncementResource.java, MessageParser.java; service:resources/governance/ WorkflowInstanceResource.java; service:resources/ontology/ RelationshipTypeResource.java; service:resources/tags/ TagLabelUtil.java; service:rules/ ParentMatcher.java; service:search/ SearchRepository.java, SearchUtils.java, TableDocumentReferences.java, TaggedAssetLookup.java; service:search/elasticsearch/ ESEntityRelationshipGraphBuilder.java, ESLineageGraphBuilder.java, ElasticSearchClient.java, ElasticSearchSearchManager.java; service:search/indexes/ ColumnIndex.java, ColumnSearchIndex.java, PageIndex.java, SchemaFieldFlattener.java, SearchIndex.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LineageDepthWalk.java, LineageWalkQueryMatcher.java; service:search/opensearch/ OSEntityRelationshipGraphBuilder.java, OSLineageGraphBuilder.java, OpenSearchClient.java, OpenSearchSearchManager.java; service:search/vector/ VectorDocBuilder.java; service:security/credentials/ CredentialSubject.java; service:security/listaccess/ SqlRowFilterRenderer.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ SubjectCache.java, SubjectContext.java; service:seeding/ EssentialSeeds.java, SeedDataGate.java; service:tasks/ TableConstraintSuggestion.java, TestCaseSuggestion.java; service:util/ ChildFieldResolver.java, EntityFieldPath.java, EntityUtil.java, LineageUtil.java, ODCSConverter.java, WebsocketNotificationHandler.java; service:util/jdbi/ BindConcat.java, BindFQN.java, BindListFQN.java; service:workflows/searchIndex/ PaginatedEntityTimeSeriesSource.java, ReindexingUtil.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ CatalogExceptionMessage.java; service:util/ ChildFieldResolver.java, EntityUtil.java

## GlossaryTermRelationSettingsUtil.java
- 이 파일을 씀 (3): service:jdbi3/ SystemRepository.java; service:migration/utils/v203/ MigrationUtil.java; service:resources/system/ SystemResource.java
- 이 파일이 씀 (2): service:exception/ SystemSettingsException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:configuration/ glossaryTermRelationSettings.json

## IngestionPipelineBuilder.java
- 이 파일을 씀 (3): service:secrets/ SecretsManager.java; service:secrets/masker/ ConnectionSecretsGuard.java, PasswordEntityMasker.java
- 이 파일이 씀 (4): service:/ Entity.java; service:exception/ BadRequestException.java; service:secrets/converter/ ClassConverterFactory.java, ClassConverter.java
- 쓰는 스키마 (6): schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ dbtPipeline.json, storageServiceMetadataPipeline.json, testSuitePipeline.json, workflow.json

## IntakeFormUtil.java
- 이 파일을 씀 (3): service:jdbi3/ IntakeFormRepository.java; service:resources/governance/ IntakeFormMapper.java; service:util/ IntakeFormValidator.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:governance/ intakeForm.json

## IntakeFormValidator.java
- 이 파일을 씀 (5): service:jdbi3/ DataProductRepository.java, DomainRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, MetricRepository.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/workflows/ EntityStatusWorkflows.java; service:jdbi3/ IntakeFormRepository.java, EntityRepository.java; service:util/ IntakeFormUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:governance/ intakeForm.json; schema:type/ include.json

## JsonPatchUtils.java
- 이 파일을 씀 (23): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ PatchEntityTool.java; service:alerting/channel/ DestinationSecretGuards.java; service:glossary/ GlossaryPropertyPatchOperations.java; service:jdbi3/ AIApplicationConsumerRepository.java, ConversationRepository.java, EntityPatchBatch.java; service:resources/ EntityResource.java; service:resources/ai/ AIGovernanceWorkflowService.java; service:resources/apps/ AppResource.java; service:resources/dqtests/ TestCaseResource.java, TestCaseWriteAuthRequests.java; service:resources/drive/ ContextFileVisibility.java; service:resources/events/ NotificationTemplateResource.java; service:resources/governance/ ChangeRequestResource.java, WorkflowDefinitionResource.java; service:resources/query/ QueryResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/teams/ TeamResource.java, UserResource.java; service:secrets/masker/ WorkflowDefinitionSecretGuards.java; service:security/policyevaluator/ OperationContext.java; service:tasks/ TaskTargetOperations.java
- 이 파일이 씀 (8): service:/ Entity.java, ResourceRegistry.java; service:resources/ai/ AISkillVisibility.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ tagLabel.json

## JsonStorageUtils.java
- 이 파일을 씀 (6): service:jdbi3/ ActivityStreamRepository.java, CoreRelationshipDAOs.java, EntityRepository.java, OntologyConceptBindingStore.java; service:resources/analytics/ WebAnalyticEventResource.java; service:util/jdbi/ BindJson.java
- 이 파일이 씀 (2): openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## LambdaExceptionUtil.java
- 이 파일을 씀 (1): service:jdbi3/ TableRepository.java

## LdapUtil.java
- 이 파일을 씀 (2): service:jdbi3/ SystemRepository.java; service:security/auth/ LdapAuthenticator.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:configuration/ ldapConfiguration.json; schema:configuration/ldapTrustStoreConfig/ customTrustManagerConfig.json, hostNameConfig.json, jvmDefaultConfig.json, trustAllConfig.json

## LifeCycles.java
- 이 파일을 씀 (1): service:jdbi3/ EntityRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ lifeCycle.json

## LikeEscape.java
- 이 파일을 씀 (4): service:jdbi3/ ConversationFilter.java, TableRepository.java; service:openlineage/ OpenLineageEntityResolver.java; service:rdf/ RdfProjectionLoaders.java

## LineageDomainCoordinator.java
- 이 파일을 씀 (6): service:jdbi3/ DataProductRepository.java, EntityRepository.java, LineageRepository.java; service:resources/ EntityResource.java; service:util/ LineageDomainInheritors.java, LineageDomainRollups.java
- 이 파일이 씀 (3): service:/ Entity.java; service:jdbi3/ CoreRelationshipDAOs.java; service:util/ LineageDomainRollups.java

## LineageDomainInheritors.java
- 이 파일을 씀 (2): service:jdbi3/ DataProductRepository.java, EntityRepository.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:util/ DomainLineageRecovery.java, LineageDomainCoordinator.java, LineageDomainRollups.java, PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, include.json

## LineageDomainRollups.java
- 이 파일을 씀 (7): service:jdbi3/ DataProductRepository.java, EntityRepository.java, LineageRepository.java; service:migration/utils/v212/ DomainLineageRebuild.java; service:util/ LineageDomainCoordinator.java, LineageDomainInheritors.java, LineageUtil.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:cache/ EntityCacheBypass.java; service:jdbi3/ CoreRelationshipDAOs.java, EntityRepository.java; service:util/ FreshReadScope.java, LineageDomainCoordinator.java, LineageUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:type/ entityLineage.json, entityReference.json, entityRelationship.json, include.json

## LineageGraphExplorer.java
- 이 파일을 씀 (1): service:alerting/audience/ LineageBasedDownstreamHandler.java
- 이 파일이 씀 (3): service:/ Entity.java; service:jdbi3/ CollectionDAO.java, CoreRelationshipDAOs.java
- 쓰는 스키마 (3): schema:type/ entityReference.json, entityRelationship.json, include.json

## LineageUtil.java
- 이 파일을 씀 (10): service:jdbi3/ DataProductRepository.java, EntityRepository.java, LineageRepository.java, LineageWriteTransaction.java; service:search/elasticsearch/ ESLineageGraphBuilder.java, EsUtils.java; service:search/lineage/ AbstractLineageGraphBuilder.java; service:search/opensearch/ OSLineageGraphBuilder.java, OsUtils.java; service:util/ LineageDomainRollups.java
- 이 파일이 씀 (18): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:cache/ CacheBundle.java, CachedLineage.java; service:jdbi3/ CollectionDAO.java, LineageRepository.java, ClassificationTagDAOs.java, CoreRelationshipDAOs.java; service:lineage/ LineageSceneCache.java; service:resources/tags/ TagLabelUtil.java; service:search/ SearchClient.java, SearchIndexRetryQueue.java, SearchRepository.java; service:util/ FullyQualifiedName.java, LineageDomainRollups.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (8): schema:api/entityRelationship/ searchEntityRelationshipResult.json; schema:api/lineage/ esLineageData.json, nodeInformation.json; schema:type/ entityLineage.json, entityReference.json, entityRelationship.json, include.json, tagLabel.json

## ListCursors.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ ReadableTestDefinitions.java; service:resources/ EntityResource.java; service:resources/dqtests/ IncidentListCursor.java
- 이 파일이 씀 (1): service:fernet/ Fernet.java

## ListWithOffsetFunction.java
- 이 파일을 씀 (1): service:jdbi3/ EntityRepository.java

## MoveGlossaryTermMessage.java
- 이 파일을 씀 (1): service:util/ WebsocketNotificationHandler.java

## MoveGlossaryTermResponse.java
- 이 파일을 씀 (1): service:resources/glossary/ GlossaryTermResource.java

## OAuth2TokenManager.java
- 이 파일을 씀 (2): service:alerting/channel/webhook/ GenericPublisher.java, WebhookRequests.java
- 이 파일이 씀 (3): service:util/ URLValidator.java; service:util/http/ OutboundHttpClients.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/events/authentication/ webhookOAuth2Config.json

## ODCSConverter.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSImportAnalyzer.java; service:resources/data/ DataContractResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:datacontract/odcs/ ODCSExportService.java, ODCSImportIssues.java, ODCSPreservedFields.java, ODCSShapeNormalizer.java, ODCSSlaMapper.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/odcs/ odcsDataContract.json, odcsImportReport.json; schema:entity/teams/ team.json, user.json; schema:type/ entityReference.json, include.json, status.json

## ODPSConverter.java
- 이 파일을 씀 (1): service:resources/domains/ DataProductResource.java
- 쓰는 스키마 (5): schema:api/domains/ createDataProduct.json; schema:entity/domains/ dataProduct.json; schema:entity/domains/odps/ odpsDataProduct.json; schema:type/ status.json, tagLabel.json

## OMMicroMeterBundler.java
- 이 파일이 씀 (1): service:/ OpenMetadataApplicationConfig.java

## OpenMetadataBaseUrlValidator.java
- 이 파일을 씀 (3): openmetadata-service/src/main/java/org/openmetadata/ DefaultOperationalConfigProvider.java; service:jdbi3/ SystemRepository.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ SystemSettingsException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:configuration/ openMetadataBaseUrlConfiguration.json; schema:settings/ settings.json

## OpenMetadataConnectionBuilder.java
- 이 파일을 씀 (14): service:apps/ AbstractNativeApplication.java, ApplicationHandler.java; service:events/consumer/schedule/ EventSubscriptionScheduler.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ RunIngestionPipelineImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppImpl.java; service:jdbi3/ DataContractRepository.java, IngestionPipelineRepository.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineMapper.java, IngestionPipelineSecrets.java; service:resources/services/metadata/ MetadataServiceResource.java; service:secrets/ SecretPathMigration.java; service:security/ BotTokenCheck.java
- 이 파일이 씀 (12): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:exception/ BotUserNotFoundException.java, EntityNotFoundException.java; service:jdbi3/ BotRepository.java, IngestionPipelineRepository.java, UserRepository.java, EntityRepository.java; service:secrets/ SecretsManager.java, SecretsManagerFactory.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (12): schema:auth/ jwtAuth.json, ssoAuth.json; schema:configuration/ pipelineServiceClientConfiguration.json; schema:entity/ bot.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json; schema:security/client/ openMetadataJWTClientConfig.json; schema:security/secrets/ secretsManagerClientLoader.json, secretsManagerProvider.json; schema:security/ssl/ validateSSLClientConfig.json, verifySSLConfig.json

## OpenMetadataOperations.java
- 이 파일을 씀 (5): service:migration/api/ MigrationWorkflow.java; service:util/ EntityRelationshipCleanup.java, FlowableCleanup.java, ServiceHierarchyCleanup.java, TagUsageCleanup.java
- 이 파일이 씀 (120): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java, OpenMetadataApplicationConfigHolder.java, TypeRegistry.java; service:apps/ ApplicationHandler.java; service:apps/bundles/insights/ DataInsightsApp.java; service:apps/bundles/insights/utils/ TimestampUtils.java; service:apps/bundles/searchIndex/ OrphanedIndexCleaner.java, SearchIndexEntityTypes.java, SlackWebApiClient.java; service:apps/scheduler/ AppScheduler.java; service:cache/ CacheConfig.java; service:clients/llm/ LlmConfigHolder.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:config/source/ ConfigSources.java, ConfigTemplateKind.java, DeploymentConfig.java, RawConfigCapture.java, SettingsSourceService.java; service:events/ AuditExcludeFilterFactory.java, AuditOnlyFilterFactory.java; service:exception/ CustomExceptionMessage.java, EntityNotFoundException.java; service:fernet/ Fernet.java, KeyRing.java; service:fernet/rotation/ FernetKeyRotation.java; service:governance/workflows/ WorkflowHandler.java; service:jdbi3/ AppMarketPlaceRepository.java, AppRepository.java, BotRepository.java, CollectionDAO.java, EntityRelationshipRepository.java, EntityRepository.java, EventSubscriptionRepository.java, IngestionPipelineRepository.java, ListFilter.java, MigrationDAO.java, PolicyRepository.java, RoleRepository.java, SystemRepository.java, SystemTokenDAOs.java, TeamRepository.java, TokenRepository.java, TypeRepository.java, UserRepository.java, AccessControlDAOs.java; service:jdbi3/locator/ ConnectionType.java; service:logging/ SwitchableAccessLayoutFactory.java, SwitchableEventLayoutFactory.java; service:migration/ MigrationValidationClient.java; service:migration/api/ MigrationWorkflow.java; service:migration/utils/v212/ DomainLineageRebuild.java; service:resources/ CollectionRegistry.java; service:resources/apps/ AppMapper.java, AppMarketPlaceMapper.java; service:resources/databases/ DatasourceConfig.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/settings/ SettingsCache.java; service:search/ IndexMappingVersionTracker.java, SearchClient.java, SearchRepository.java, SearchRepositoryFactory.java, TimeSeriesIndexRebuild.java, IndexManagementClient.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/fitness/ FitnessVerdict.java, SearchClusterFitnessAnalyzer.java, SearchClusterFitnessReport.java; service:search/opensearch/ OpenSearchClient.java; service:search/vector/ VectorIndexService.java; service:search/vector/utils/ EmbeddedEntityTypes.java; service:secrets/ SecretNamespace.java, SecretPathMigration.java, SecretPathMigrationReport.java, SecretsManager.java, SecretsManagerFactory.java, SecretsManagerUpdateService.java; service:security/auth/ SecurityConfigurationManager.java; service:security/jwt/ BotTokenRegenerator.java, JWTTokenGenerator.java, JwtSigningKey.java, PersonalAccessTokenRegenerator.java; service:security/session/ JdbcSessionStore.java, SessionService.java; service:seeding/ SeedDataGate.java; service:util/ AppMarketPlaceUtil.java, AsciiTable.java, DateStrings.java, DomainLineageRecovery.java, EntityRelationshipCleanup.java, EntityRelationshipCleanupUtil.java, EntityUtil.java, FlowableCleanup.java, OpenMetadataBaseUrlValidator.java, ReindexingProgressMonitor.java, RestUtil.java, ServiceHierarchyCleanup.java, TagUsageCleanup.java, UserUtil.java; service:util/dbtune/ AutoTuner.java, DbTuneDiagnosis.java, DbTuneReport.java, DbTuneResult.java, Diagnostic.java, MysqlAutoTuner.java, MysqlDiagnostic.java, PostgresAutoTuner.java, PostgresDiagnostic.java, TableRecommendation.java; service:util/jdbi/ DatabaseAuthenticationProviderFactory.java, JdbiUtils.java; service:workflows/searchIndex/ PaginatedEntitiesSource.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, VersionUtils.java, ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java, IndexMappingLoader.java
- 쓰는 스키마 (21): schema:auth/ jwtAuth.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, openMetadataBaseUrlConfiguration.json, securityConfiguration.json; schema:email/ smtpSettings.json; schema:entity/ bot.json; schema:entity/applications/ app.json, appRunRecord.json, createAppRequest.json; schema:entity/applications/configuration/internal/ dataInsightsAppConfig.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json, pipelineServiceClientResponse.json; schema:entity/teams/ role.json, user.json; schema:settings/ settings.json; schema:system/ eventPublisherJob.json; schema:type/ entityReference.json, include.json

## OrphanIngestionPipelineCleanup.java
- 이 파일을 씀 (1): service:apps/bundles/dataRetention/ DataRetention.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ CollectionDAO.java, CoreRelationshipDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ entityRelationship.json

## OrphanTestCaseCleanup.java
- 이 파일을 씀 (1): service:apps/bundles/dataRetention/ DataRetention.java
- 이 파일이 씀 (7): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java; service:resources/feeds/ MessageParser.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:tests/ testCase.json; schema:type/ include.json

## OrphanTestCaseRelationshipCleanup.java
- 이 파일을 씀 (1): service:apps/bundles/dataRetention/ DataRetention.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, CoreRelationshipDAOs.java, TestCaseResultRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:tests/ testCase.json, testSuite.json; schema:type/ entityRelationship.json, include.json

## OutboundUrlBlockedException.java
- 이 파일을 씀 (2): service:security/ PublicOidcConfiguration.java; service:util/ OutboundUrlPolicy.java

## OutboundUrlPolicy.java
- 이 파일을 씀 (3): service:security/ PublicOidcConfiguration.java; service:util/ OutboundUrlPolicyFilter.java, URLValidator.java
- 이 파일이 씀 (1): service:util/ OutboundUrlBlockedException.java

## OutboundUrlPolicyFilter.java
- 이 파일을 씀 (1): service:util/http/ OutboundHttpClients.java
- 이 파일이 씀 (1): service:util/ OutboundUrlPolicy.java

## ParallelStreamUtil.java
- 이 파일을 씀 (1): service:events/ EventFilter.java
- 이 파일이 씀 (1): service:exception/ UnhandledServerException.java

## PasswordUtil.java
- 이 파일을 씀 (3): service:resources/teams/ UserResource.java; service:security/auth/ BasicAuthenticator.java; service:util/ UserUtil.java
- 이 파일이 씀 (1): service:exception/ CatalogExceptionMessage.java

## PerRequestContextCleaner.java
- 이 파일을 씀 (17): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; service:aicontext/ PersonaContextCache.java; service:apps/scheduler/ OmAppJobListener.java; service:events/ EventFilter.java; service:events/consumer/ ConsumerJob.java; service:events/consumer/ledger/ UnprocessedEvents.java; service:events/consumer/schedule/ AlertReconciler.java; service:events/lifecycle/ OrderedLaneExecutor.java; service:governance/workflows/ WorkflowThreadCleanupListener.java; service:governance/workflows/elements/nodes/automatedTask/impl/ BatchParallelism.java; service:jobs/ GenericBackgroundWorker.java; service:rdf/ RdfLiveWriter.java; service:search/ InheritedReferenceListPropagation.java, SearchClient.java, SearchIndexRetryWorker.java; service:security/ ImpersonationCleanupFilter.java; service:util/ PerRequestContextCleanupFilter.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ ReadBundleContext.java; service:resources/filters/ ETagRequestFilter.java; service:security/ ActiveDomainContext.java, ActivePersonaContext.java, ImpersonationContext.java; service:security/policyevaluator/ ServiceAttributeCache.java; service:util/ EntityUtil.java, RequestEntityCache.java

## PerRequestContextCleanupFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:util/ PerRequestContextCleaner.java

## PipelineStatusUtils.java
- 이 파일을 씀 (5): service:alerting/matching/ AlertMatching.java; service:jdbi3/ PipelineRepository.java, PipelineStatusTimeSeriesDAO.java; service:resources/apps/ AppResource.java; service:search/indexes/ PipelineExecutionIndex.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (2): schema:entity/data/ pipeline.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## PostCommitActionQueue.java
- 이 파일을 씀 (42): service:cache/ ListCountCache.java; service:context/center/ ContextFileProcessingService.java, MemoryGlossaryDerivationQueue.java, MemorySourceLifecycle.java; service:csv/ CsvAsyncJobManager.java; service:events/consumer/schedule/ AlertJobs.java; service:events/lifecycle/ EntityLifecycleEventDispatcher.java; service:governance/approval/ ApprovalDecisionService.java, ChangeRequestLifecycle.java, ChangeRequestService.java, GovernanceApprovalRegistry.java; service:governance/workflows/ EntityStatusWorkflows.java, LifecycleRestart.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:jdbi3/ ContainerRepository.java, ContextMemoryRepository.java, DashboardRepository.java, DomainRepository.java, EntityRepository.java, GlossaryTermPropertyPurge.java, GlossaryTermRepository.java, IngestionPipelineRepository.java, LineageWriteTransaction.java, OntologyReleaseRepository.java, OntologyRepository.java, RelationshipTypeReferenceGuard.java, ServiceEntityRepository.java, TableRepository.java, TaskRepository.java, TestCaseRepository.java, TestSuiteRepository.java, UserRepository.java, WorkflowRepository.java; service:jobs/ JobDAO.java; service:ontology/ OntologyBulkJobManager.java, OntologyConceptBindingService.java, OntologyPackInstallJobManager.java, OntologyReleaseActivation.java; service:rdf/ RdfUpdater.java; service:secrets/ SecretMapOwnership.java; service:security/credentials/ Credentials.java; service:util/ LineageDomainInheritors.java

## QueryRunnerMessage.java
- 이 파일을 씀 (1): service:util/ WebsocketNotificationHandler.java

## ReflectionUtil.java
- 이 파일을 씀 (10): service:resources/ CollectionRegistry.java; service:search/nlq/ NLQServiceFactory.java; service:secrets/ PasswordFieldWalker.java, SecretsManager.java, SecretsUtil.java; service:secrets/converter/ TestServiceConnectionRequestClassConverter.java, TestSuitePipelineClassConverter.java, UnmatchedOptions.java; service:secrets/masker/ ConnectionSecretsGuard.java, PasswordEntityMasker.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ ReflectionException.java
- 쓰는 스키마 (1): schema:entity/services/ serviceType.json

## Registry.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowEventConsumer.java

## ReindexingProgressMonitor.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java

## RequestEntityCache.java
- 이 파일을 씀 (10): service:context/center/ ContextFileProcessingService.java, ContextMemoryExtractionJobHandler.java, MemoryGlossaryDerivationJobHandler.java; service:context/outcome/ MemoryOutcomeWriter.java; service:jdbi3/ EntityRepository.java, GlossaryTermRepository.java, MetricGroupRepository.java; service:resources/filters/ ETagRequestFilter.java; service:util/ FreshReadScope.java, PerRequestContextCleaner.java
- 이 파일이 씀 (4): service:monitoring/ RequestLatencyContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ include.json

## RestUtil.java
- 이 파일을 씀 (99): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java, CreateTermRelationTool.java, CreateTestCaseTool.java, PatchEntityTool.java, ReadableTestDefinitions.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:apps/bundles/insights/workflows/webAnalytics/sources/ PaginatedWebAnalyticEventDataSource.java; service:apps/bundles/searchIndex/distributed/ PartitionWorker.java; service:audit/ AuditLogRepository.java; service:context/review/ GuardedMemoryPatch.java, MemoryConflictReviewTasks.java; service:events/ ChangeEvents.java; service:governance/approval/ ApprovalGate.java, ChangeApplyService.java; service:governance/workflows/ RegistryReviewNotes.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ ColumnRepository.java, ContextFileRepository.java, ConversationFilter.java, ConversationRepository.java, DataContractRepository.java, EntityPatchBatch.java, EntityPermissionFilteredPage.java, EntityProfileRepository.java, EntityRepository.java, EntityTimeSeriesDAO.java, EntityTimeSeriesRepository.java, GlossaryTermRepository.java, IngestionPipelineRepository.java, KnowledgePageRepository.java, LineageRepository.java, OntologyChangeSetRepository.java, OntologyReferenceIndex.java, OntologyReleaseRepository.java, PersonaRepository.java, PipelineRepository.java, QueryRepository.java, SystemRepository.java, TableRepository.java, TagRepository.java, TaskRepository.java, TeamRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestCaseResultRepository.java, TestSuiteRepository.java, TypeRepository.java, UsageRepository.java, WebAnalyticEventRepository.java, AISkillRepository.java; service:ontology/ NativeOntologyDataGraphService.java, OntologyChangeApplicationService.java, OntologyConceptBindingService.java, OntologyImpactService.java, OntologyMappingHealthService.java, OntologyReleaseComparison.java, OntologyReleaseHistory.java, NativeOntologyChangeExecutor.java, OntologyChangeOperationExecutor.java; service:rdf/ GlossaryRdfImporter.java; service:resources/ EntityResource.java; service:resources/activity/ ActivityResource.java; service:resources/ai/ AIGovernanceWorkflowService.java, AIGovernanceResource.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/columns/ ColumnResource.java; service:resources/context/ ContextMemoryResource.java; service:resources/data/ DataContractResource.java; service:resources/domains/ DomainResource.java; service:resources/dqtests/ IncidentListCursor.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultMapper.java, TestCaseResultResource.java, TestSuiteResource.java; service:resources/drive/ ContextFileResource.java; service:resources/events/ EventResource.java, NotificationTemplateResource.java; service:resources/feeds/ ConversationResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/ontology/ OntologyChangeSetResource.java; service:resources/pipelines/ PipelineResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/tasks/ TaskResource.java; service:resources/teams/ UserResource.java; service:resources/types/ TypeResource.java; service:resources/usage/ UsageResource.java; service:security/ NoopAuthorizer.java; service:security/auth/ BasicAuthenticator.java; service:security/jwt/ BotTokenRegenerator.java; service:tasks/ TaskWorkflowHandler.java; service:util/ EntityUtil.java, OpenMetadataOperations.java, UserUtil.java, EntityFieldUtils.java; service:util/jdbi/ JdbiUtils.java; service:workflows/searchIndex/ PaginatedEntitiesSource.java, PaginatedEntityTimeSeriesSource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ OpenMetadataApplicationConfig.java, OpenMetadataApplicationConfigHolder.java; service:resources/settings/ SettingsCache.java; service:util/ EntityETag.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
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

## SharedInheritanceScope.java
- 이 파일을 씀 (2): service:/ Entity.java; service:resources/lineage/ LineageEdgeAccess.java
- 이 파일이 씀 (2): service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ include.json

## StartupTimer.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## TableUtil.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## TagUsageCleanup.java
- 이 파일을 씀 (2): service:apps/bundles/dataRetention/ DataRetention.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (4): service:jdbi3/ CollectionDAO.java, GlossaryTermRepository.java, TagRepository.java; service:util/ OpenMetadataOperations.java
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## TimezoneUtil.java
- 이 파일을 씀 (7): service:apps/ AbstractNativeApplication.java; service:apps/scheduler/ AppScheduler.java; service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java; service:jdbi3/ AppRepository.java, IngestionPipelineRepository.java, WorkflowDefinitionRepository.java; service:resources/apps/ AppResource.java
- 이 파일이 씀 (1): service:exception/ BadRequestException.java

## TokenUtil.java
- 이 파일을 씀 (5): service:resources/teams/ UserResource.java; service:security/ AuthenticationCodeFlowHandler.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java, SamlAuthServletHandler.java
- 쓰는 스키마 (7): schema:auth/ createPersonalToken.json, emailVerificationToken.json, jwtAuth.json, passwordResetToken.json, personalAccessToken.json, refreshToken.json; schema:entity/teams/ user.json

## URLValidator.java
- 이 파일을 씀 (4): service:alerting/audience/ WebhookRecipient.java; service:alerting/channel/webhook/ WebhookConfigRules.java; service:util/ OAuth2TokenManager.java, ValidationHttpUtil.java
- 이 파일이 씀 (1): service:util/ OutboundUrlPolicy.java

## UserUtil.java
- 이 파일을 씀 (23): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ McpCallbackServlet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; service:apps/bundles/insights/ DataInsightsReportApp.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ AppRepository.java, UserRepository.java; service:resources/bots/ BotUserSeeder.java; service:resources/feeds/ SuggestionMapper.java; service:resources/teams/ UserResource.java; service:security/ AuthenticationCodeFlowHandler.java, EmailFirstUserProvisioner.java, JwtFilter.java, NoopAuthorizer.java; service:security/auth/ AuthenticatorHandler.java, BasicAuthServletHandler.java, BasicAuthenticator.java, LdapAuthServletHandler.java, LdapAuthenticator.java, SamlAuthServletHandler.java; service:security/jwt/ BotTokenRegenerator.java, JWTTokenGenerator.java, PersonalAccessTokenRegenerator.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (22): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:alerting/channel/ ProfileWebhookSecrets.java; service:exception/ BadRequestException.java, CatalogExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, ListFilter.java, UserRepository.java; service:security/ AuthenticationException.java, SecurityUtil.java; service:security/auth/ CatalogSecurityContext.java, SecurityConfigurationManager.java; service:security/jwt/ JWTTokenGenerator.java; service:util/ EntityUtil.java, PasswordUtil.java, RestUtil.java; service:util/email/ EmailUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java, ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ UserCreationException.java
- 쓰는 스키마 (16): schema:api/teams/ createTeam.json, createUser.json; schema:auth/ basicAuth.json, jwtAuth.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/teams/ role.json, team.json, user.json; schema:security/client/ openMetadataJWTClientConfig.json; schema:type/ changeEvent.json, changeEventType.json, entityReference.json, include.json, personaPreferences.json

## Utilities.java
- 이 파일을 씀 (2): service:apps/bundles/insights/ DataInsightsReportApp.java; service:search/ SearchIndexUtils.java

## ValidationErrorBuilder.java
- 이 파일을 씀 (9): service:jdbi3/ SystemRepository.java; service:security/auth/validator/ Auth0Validator.java, AzureAuthValidator.java, CognitoAuthValidator.java, CustomOidcValidator.java, GoogleAuthValidator.java, OidcDiscoveryValidator.java, OktaAuthValidator.java, SamlValidator.java
- 쓰는 스키마 (1): schema:system/ securityValidationResponse.json

## ValidationHttpUtil.java
- 이 파일을 씀 (9): service:security/ PublicOidcAuthServletHandler.java; service:security/auth/validator/ Auth0Validator.java, AzureAuthValidator.java, CognitoAuthValidator.java, CustomOidcValidator.java, GoogleAuthValidator.java, OidcDiscoveryValidator.java, OktaAuthValidator.java, SamlValidator.java
- 이 파일이 씀 (1): service:util/ URLValidator.java

## ValidatorUtil.java
- 이 파일을 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CreateTestCaseTool.java, LineageTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:jdbi3/ AISkillRepository.java, DataContractRepository.java, TableRepository.java, TypeRepository.java; service:resources/ EntityResource.java; service:resources/data/ DataContractResource.java; service:resources/ontology/ OntologyShapeResource.java; service:security/auth/ ActiveProviderValidator.java

## WebsocketNotificationHandler.java
- 이 파일을 씀 (8): service:context/review/ MemoryConflictReviewTasks.java; service:events/ ChangeEventHandler.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ TestSuiteRepository.java; service:resources/ EntityResource.java; service:resources/apps/ AppResource.java; service:resources/glossary/ GlossaryTermResource.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java; service:resources/feeds/ MessageParser.java; service:socket/ WebSocketManager.java; service:util/ BulkAssetsOperationMessage.java, CSVExportMessage.java, CSVImportMessage.java, DeleteEntityMessage.java, FullyQualifiedName.java, MoveGlossaryTermMessage.java, QueryRunnerMessage.java, RestoreEntityMessage.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (10): schema:entity/feed/ announcement.json, conversation.json, conversationReply.json; schema:entity/tasks/ task.json; schema:entity/teams/ team.json, user.json; schema:type/ bulkOperationResult.json, csvImportResult.json, entityReference.json, entityRelationship.json
