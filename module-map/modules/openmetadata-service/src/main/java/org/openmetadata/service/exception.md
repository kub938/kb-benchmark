# openmetadata-service/src/main/java/org/openmetadata/service/exception

서버 예외 클래스와 응답 매퍼. EntityNotFoundException, BadRequestException 같은 예외와 CatalogExceptionMessage 오류 문구, CatalogGenericExceptionMapper 가 HTTP 응답을 만든다.

## AppException.java
- 이 파일을 씀 (5): service:apps/bundles/cache/ CacheWarmupApp.java; service:apps/bundles/insights/ DataInsightsReportApp.java; service:apps/bundles/rdf/ RdfIndexApp.java; service:apps/bundles/searchIndex/ SearchIndexApp.java; service:jdbi3/ AppRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (1): schema:entity/applications/ appExtension.json

## AuthenticationException.java
- 이 파일을 씀 (7): service:resources/system/ SystemResource.java; service:security/ AuthenticationCodeFlowHandler.java, OidcIdentityResolver.java, SamlIdentityResolver.java; service:security/auth/ SamlAuthServletHandler.java, SecurityConfigurationManager.java; service:security/saml/ SamlResponseValidator.java
- 이 파일이 씀 (1): service:exception/ WebServiceException.java

## BadCursorException.java
- 이 파일을 씀 (3): service:jdbi3/ ConversationFilter.java, EntityRepository.java, TagRepository.java
- 이 파일이 씀 (1): service:exception/ BadRequestException.java

## BadRequestException.java
- 이 파일을 씀 (110): service:datacontract/odcs/ ODCSTestCaseMaterializer.java; service:exception/ BadCursorException.java, CatalogGenericExceptionMapper.java, JsonMappingExceptionMapper.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, OntologyApprovalWorkflow.java, OntologyReviewReconciler.java, OntologyWorkflowDecision.java, WorkflowTriggeringBots.java; service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ AIApplicationConsumerRepository.java, AIApplicationRepository.java, AISkillRepository.java, AppRepository.java, ContextFileRepository.java, ConversationRepository.java, DataContractRepository.java, EntityRepository.java, GeneratedTestScope.java, GlossaryTermRepository.java, IngestionPipelineRepository.java, LLMModelRepository.java, LearningResourceRepository.java, McpServerRepository.java, McpServiceRepository.java, OntologyConceptBindingStore.java, OntologyConceptRepository.java, OntologyEntityRepository.java, OntologyPropertyRepository.java, OntologyReferenceIndex.java, OntologyReleaseRepository.java, OntologyRepository.java, OntologyWorkingModel.java, PromptTemplateRepository.java, SystemRepository.java, SystemSettingItemPatch.java, TaskListOrder.java, TypeRepository.java, UserRepository.java, WorkflowDefinitionRepository.java; service:ontology/ NativeOntologyCsvCells.java, NativeOntologyCsvReader.java, NativeOntologyDataGraphPager.java, NativeOntologyTopologyCursorCodec.java, OntologyBindingRules.java, OntologyBoundAssetLinks.java, OntologyCheckGates.java, OntologyConceptBindingService.java, OntologyConceptQueryService.java, OntologyConceptSqlGenerator.java, OntologyHopJoins.java, OntologyMappingHealthService.java, OntologyPackInstallations.java, OntologyReferences.java, OntologyReleaseActivation.java, OntologyReleaseCapture.java, OntologyReleaseComparison.java, OntologyReleaseHistory.java, OntologyReleaseManifest.java, OntologyReleasePublication.java, OntologyReleaseQuery.java, OntologyReleaseReader.java, OntologyReleaseReviewReader.java, OntologyReleaseValidationService.java, OntologyReview.java, OntologyShapeRules.java, OntologyShapeValueRules.java, OntologyStatementService.java, OntologyTableBindingChecks.java, OntologyTableMappingRules.java, OntologyWorkingSnapshot.java, RelationshipTypeResolver.java, TermRelationMutator.java; service:ontology/sql/ SqlEngineFamily.java, TypedStatement.java, TypedValues.java; service:rdf/ GlossaryRdfImporter.java, NativeOntologyRdfImporter.java, NativeOntologyRdfReader.java, OntologyActiveGraph.java, OntologyExpressionRdfReader.java, OntologyReleaseExporter.java, OntologyReleaseProjection.java, OntologyShaclReader.java, OntologySkosProjection.java, OwlSyntaxDocumentReader.java, SafeJsonLdModelParser.java, SafeRdfModelParser.java; service:rdf/sql2sparql/ SparqlBuilder.java, SqlToSparqlTranslator.java; service:resources/ EntityResource.java; service:resources/ai/ AISkillVisibility.java, RegistryWriteContract.java; service:resources/apps/ AppMapper.java; service:resources/data/ DataContractMapper.java; service:resources/drive/ ContextFileMapper.java, ContextFileResource.java; service:resources/ontology/ OntologyResource.java, OntologyShapeResource.java; service:resources/rdf/ RdfReindexResource.java; service:resources/tasks/ TaskResource.java; service:secrets/masker/ WorkflowDefinitionSecretGuards.java; service:tasks/ TableConstraintSuggestion.java, TaskFieldTarget.java, TaskWorkflowHandler.java, TestCaseSuggestion.java; service:util/ IngestionPipelineBuilder.java, TimezoneUtil.java, UserUtil.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## BotUserNotFoundException.java
- 이 파일을 씀 (2): service:security/ BotTokenCheck.java; service:util/ OpenMetadataConnectionBuilder.java

## BulkLimitException.java
- 이 파일을 씀 (1): service:limits/ Limits.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## CatalogExceptionMessage.java
- 이 파일을 씀 (75): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:/ Entity.java, ResourceRegistry.java, TypeRegistry.java; service:alerting/channel/email/ EmailPublisher.java; service:alerting/channel/feed/ ActivityStreamPublisher.java; service:alerting/channel/gchat/ GChatPublisher.java; service:alerting/channel/slack/ SlackEventPublisher.java; service:alerting/channel/teams/ MSTeamsPublisher.java; service:alerting/channel/webhook/ GenericPublisher.java; service:alerting/definition/ EventsSubscriptionRegistry.java; service:alerting/delivery/ ChannelDispatch.java, ChannelResult.java; service:alerting/matching/ AlertMatching.java; service:apps/ AbstractNativeApplication.java; service:events/consumer/ AlertRows.java; service:exception/ CatalogGenericExceptionMapper.java; service:fernet/ Fernet.java; service:governance/workflows/ StageOwnership.java, WorkflowEventConsumer.java; service:jdbi3/ AssetRepository.java, ClassificationRepository.java, ColumnUtil.java, ContainerRepository.java, ContextFileRepository.java, DataProductRepository.java, DomainRepository.java, EntityDAO.java, EntityPatchBatch.java, EntityRepository.java, EntityTimeSeriesRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, ListFilter.java, MetricRepository.java, MlModelRepository.java, OntologyWorkingState.java, PipelineRepository.java, PolicyRepository.java, RoleRepository.java, TagRepository.java, TaskRepository.java, TeamRepository.java, TestCaseRepository.java, TestDefinitionRepository.java, TimeSeriesDAOs.java, TopicRepository.java, TypeRepository.java, UsageRepository.java, UserRepository.java; service:resources/ EntityResource.java; service:resources/apps/ AppResource.java; service:resources/bots/ BotMapper.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java; service:resources/feeds/ MessageParser.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/lineage/ LineageEdgeAccess.java; service:resources/tags/ TagLabelUtil.java; service:resources/teams/ TeamMapper.java, UserResource.java; service:search/ GenericClient.java, SearchClient.java; service:security/ DefaultAuthorizer.java; service:security/auth/ AuthenticatorHandler.java, BasicAuthenticator.java, LdapAuthenticator.java, NoopAuthenticator.java; service:security/policyevaluator/ CompiledRule.java, PolicyEvaluator.java, RuleEvaluator.java; service:util/ EntityUtil.java, FullyQualifiedName.java, PasswordUtil.java, UserUtil.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:api/teams/ createTeam.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ team.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, entityReference.json, tagLabel.json

## CatalogGenericExceptionMapper.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java; service:exception/ CredentialUnavailableExceptionMapper.java; service:search/elasticsearch/ ElasticSearchEntityManager.java; service:search/opensearch/ OpenSearchEntityManager.java
- 이 파일이 씀 (12): service:exception/ BadRequestException.java, CatalogExceptionMessage.java, EntityNotFoundException.java, OntologyValidationException.java, PreconditionFailedException.java, UnhandledServerException.java; service:rdf/storage/ RdfPolicyFilterUnavailableException.java; service:resources/rdf/ AgentSparqlTransport.java; service:rules/ RuleValidationException.java; service:security/ AuthenticationException.java, AuthorizationException.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## ConstraintViolationExceptionMapper.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## CredentialUnavailableExceptionMapper.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): service:exception/ CatalogGenericExceptionMapper.java; service:security/credentials/ CredentialUnavailableException.java

## CustomExceptionMessage.java
- 이 파일을 씀 (15): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java; service:glossary/ TermPropertyViolations.java; service:jdbi3/ SystemRepository.java; service:resources/docstore/ DocStoreMapper.java; service:resources/scim/ ScimResource.java; service:resources/settings/ SettingsCache.java; service:resources/teams/ UserResource.java; service:search/ GenericClient.java, SearchClient.java; service:security/auth/ AuthenticatorHandler.java, BasicAuthenticator.java, LdapAuthServletHandler.java, LdapAuthenticator.java, NoopAuthenticator.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## DataContractValidationException.java
- 이 파일을 씀 (1): service:jdbi3/ DataContractRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## EntityLockedException.java
- 이 파일을 씀 (3): service:datacontract/odcs/ ODCSTestCaseMaterializer.java; service:jdbi3/ EntityRepository.java; service:lock/ HierarchicalLockManager.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## EntityMaskException.java
- 이 파일을 씀 (1): service:secrets/masker/ PasswordEntityMasker.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## EntityNotFoundException.java
- 이 파일을 씀 (246): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ AiSkillPackage.java, CommonUtils.java, CompanyContextTool.java, EntityCreationSpec.java, GetEntityTool.java, PersonaSearchScope.java, RootCauseAnalysisTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:/ Entity.java, TypeRegistry.java; service:aicontext/ AttachedKnowledgeBatch.java, ConceptContextCatalog.java, PersonaContextAccess.java, PersonaContextBuilder.java; service:alerting/audience/ Lookup.java; service:alerting/content/template/handlebars/helpers/ BuildEntityUrlHelper.java; service:alerting/matching/ AlertsRuleEvaluator.java; service:apps/ AbstractNativeApplication.java, ApplicationHandler.java; service:apps/bundles/autoPilot/ AutoPilotApp.java; service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsEntityEnricherProcessor.java; service:apps/bundles/insights/workflows/dataAssets/processors/enricher/ OwnerResolver.java; service:apps/bundles/insights/workflows/webAnalytics/processors/ WebAnalyticsEntityViewProcessor.java, WebAnalyticsUserActivityProcessor.java; service:apps/bundles/rdf/ RdfReindexAdmissionGuard.java; service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, MissedChunks.java, OpenSearchBulkSink.java; service:context/center/ ContextFileProcessingService.java, FileContextProcessingEngine.java, MemoryGlossaryDerivationJobHandler.java, MemorySourceDisclosure.java, PageContextProcessingEngine.java, SemanticMemoryDuplicateFinder.java; service:context/review/ ExtractedMemoryApprover.java, MemoryConflictResolution.java, MemoryConflictReviewTasks.java, MemoryEvidenceHolds.java; service:csv/ BulkImportVersioning.java, CsvImportExportJobHandler.java; service:datacontract/odcs/ ODCSImportAnalyzer.java, ODCSTestCaseMaterializer.java; service:docstore/ PersonaLayoutDocument.java; service:events/consumer/ AlertRows.java; service:events/lifecycle/handlers/ IncidentTcrsSyncHandler.java; service:exception/ CatalogGenericExceptionMapper.java; service:glossary/ GlossaryTermPropertyImportValues.java; service:governance/approval/ ChangeApplyService.java, ChangeRequestVisibility.java; service:governance/workflows/ OntologyReviewReconciler.java, TriggeringChange.java, WorkflowEventConsumer.java, WorkflowTriggeringBots.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppImpl.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalAssigneeRules.java, SetApprovalAssigneesImpl.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/inheritance/ ParentChange.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:governance/workflows/util/ ApprovalCycleHistory.java, ApprovedBaseline.java, ChangePreviewUtils.java; service:jdbi3/ AIApplicationRepository.java, AISkillRepository.java, ActivityStreamRepository.java, AppRepository.java, AssetLabelEdits.java, AssetRepository.java, BulkEntityCreator.java, ClassificationRepository.java, ColumnRepository.java, ContextFileRepository.java, ContextMemoryRepository.java, ConversationRepository.java, CustomPropertyReferences.java, DataContractRepository.java, DataInsightSystemChartRepository.java, DataProductRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, DirectoryRepository.java, DocumentRepository.java, DriveServiceRepository.java, EntityDAO.java, EntityRelationshipRepository.java, EntityRepository.java, EntityTimeSeriesRepository.java, FileRepository.java, GlossaryRepository.java, GlossaryTermPendingLabels.java, GlossaryTermRepository.java, IngestionPipelineRepository.java, LineageRepository.java, ListFilter.java, MetricRepository.java, MlModelRepository.java, OntologyReleaseRepository.java, PipelineRepository.java, RecognizerFeedbackRepository.java, RelationshipTypeRepository.java, SecurityServiceRepository.java, ServiceEntityRepository.java, SpreadsheetRepository.java, SystemRepository.java, SystemSettingItemPatch.java, TableRepository.java, TagRepository.java, TaskRepository.java, TeamRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestCaseResultRepository.java, TestDefinitionRepository.java, TokenRepository.java, TopicRepository.java, UserRepository.java, WorksheetRepository.java; service:lineage/ LineageHydrator.java; service:migration/utils/ EntityFqnHolders.java; service:migration/utils/V114/ MigrationUtil.java; service:migration/utils/v1100/ MigrationUtil.java; service:migration/utils/v1129/ MigrationUtil.java; service:migration/utils/v150/ MigrationUtil.java; service:migration/utils/v159/ MigrationUtil.java; service:migration/utils/v160/ MigrationUtil.java; service:migration/utils/v170/ MigrationUtil.java; service:migration/utils/v180/ MigrationUtil.java; service:migration/utils/v1910/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v201/ MigrationUtil.java; service:migration/utils/v203/ MigrationUtil.java, ServiceLineagePipelineRoutingMigration.java; service:migration/utils/v210/ DataContractEntityReferenceMigration.java, DeltaLakeRetirementMigration.java, MigrationUtil.java, OntologyRolesMigration.java, ServiceLineagePipelineHopRepairMigration.java; service:ontology/ OntologyBindingAccess.java, OntologyBindingGraphLinks.java, OntologyBoundAssetLinks.java, OntologyChangePreflight.java, OntologyChangeSetReadAccess.java, OntologyConceptBindingService.java, OntologyConceptQueryService.java, OntologyReleaseActivation.java, OntologyStatementService.java, OntologyVersion.java, RelationshipTypeResolver.java, TermRelationMutator.java; service:openlineage/ OpenLineageEntityCreator.java, OpenLineageEntityResolver.java, OpenLineageTopicResolver.java; service:rdf/ DatabaseRdfQualityEvidenceSource.java, GlossaryRdfImporter.java, RdfRepository.java; service:rdf/agent/ AgentSparqlFailures.java; service:resources/ EntityResource.java; service:resources/activity/ ActivityResource.java; service:resources/apps/ AppResource.java; service:resources/audit/ AuditLogResource.java; service:resources/automations/ WorkflowResource.java; service:resources/bots/ BotUserSeeder.java; service:resources/context/ ContextMemoryAnchorAccess.java, ContextMemoryResource.java, ContextMemoryVisibility.java, ContextMemoryWriteAccess.java; service:resources/data/ DataContractResource.java, ODCSTestCaseWriteGuard.java; service:resources/domains/ DataProductResource.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java, TestCaseWriteAuthRequests.java; service:resources/drive/ ContextFileResource.java; service:resources/events/ ChangeEventVisibility.java; service:resources/events/subscription/ EventSubscriptionResource.java; service:resources/feeds/ AnnouncementResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/governance/ WorkflowDefinitionResource.java; service:resources/lineage/ LineageEdgeAccess.java, LineageResource.java; service:resources/metrics/ MetricGroupResource.java, MetricResource.java; service:resources/query/ QueryResource.java; service:resources/services/ingestionpipelines/ ServiceProgressSubscriber.java; service:resources/settings/ SettingsCache.java; service:resources/teams/ TeamResource.java, UserResource.java; service:resources/types/ TypeResource.java; service:rules/ RuleEngine.java; service:search/ SearchIndexRetryWorker.java, SearchRepository.java, TestCaseResultDomains.java, TimeSeriesIndexRebuild.java; service:search/elasticsearch/ ESLineageGraphBuilder.java; service:search/indexes/ QueryCostRecordIndex.java, SearchIndex.java, TestCaseIndex.java, TestCaseResolutionStatusIndex.java, TestCaseResultIndex.java, TestSuiteIndex.java; service:search/lineage/ AbstractLineageGraphBuilder.java, LineageEntities.java; service:search/opensearch/ OSLineageGraphBuilder.java; service:secrets/ SecretsManagerUpdateService.java; service:security/ AuthenticationCodeFlowHandler.java, DefaultAuthorizer.java, EmailFirstUserProvisioner.java, JwtFilter.java, NoopAuthorizer.java, SecurityUtil.java, ViewPermissionFilter.java; service:security/auth/ BasicAuthServletHandler.java, BasicAuthenticator.java, BotTokenCache.java, LdapAuthServletHandler.java, LdapAuthenticator.java, SamlAuthServletHandler.java, TestLoginAccountChecks.java, TestLoginSessionStore.java; service:security/jwt/ PersonalAccessTokenRegenerator.java; service:security/listaccess/ TeamPolicySnapshot.java; service:security/mask/ PIIMasker.java, TestCaseSearchMasker.java; service:security/policyevaluator/ CreateResourceContext.java, ResourceContext.java, RuleEvaluator.java, TeamHierarchyResolver.java; service:socket/ PushFeedUserPresence.java, SocketAddressFilter.java, WebSocketManager.java; service:tasks/ DerivedAssigneeRefresh.java, TableConstraintSuggestion.java, TaskFieldValidator.java, TaskWorkflowLifecycleResolver.java, TestCaseSuggestion.java; service:util/ AppMarketPlaceUtil.java, EntityRelationshipCleanup.java, EntityUtil.java, OpenMetadataConnectionBuilder.java, OpenMetadataOperations.java, OrphanTestCaseCleanup.java, OrphanTestCaseRelationshipCleanup.java, UserUtil.java, WebsocketNotificationHandler.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## EntityRelationshipNotFoundException.java
- 이 파일을 씀 (3): service:governance/approval/ ChangeRequestVisibility.java; service:jdbi3/ EntityRepository.java; service:rdf/ RdfRepository.java
- 이 파일이 씀 (1): service:exception/ UnhandledServerException.java

## IncidentManagerException.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (1): schema:tests/ testCaseResolutionStatus.json

## IndexMappingHashException.java
- 이 파일을 씀 (1): service:search/ IndexMappingVersionTracker.java

## IngestionPipelineDeploymentException.java
- 이 파일을 씀 (3): service:clients/pipeline/airflow/ AirflowRESTClient.java; service:clients/pipeline/k8s/ K8sPipelineClient.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ RunIngestionPipelineImpl.java
- 이 파일이 씀 (2): openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## InvalidServiceConnectionException.java
- 이 파일을 씀 (4): service:resources/services/ ServiceEntityResource.java; service:secrets/ SecretsManager.java, SecretsUtil.java; service:secrets/converter/ TestServiceConnectionRequestClassConverter.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## JsonMappingExceptionMapper.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): service:exception/ BadRequestException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## LimitsException.java
- 이 파일을 씀 (2): service:limits/ AppLimits.java; service:openlineage/ OpenLineageEntityCreator.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## OMErrorPageHandler.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:socket/ OpenMetadataAssetServlet.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:config/ OMWebConfiguration.java; service:config/web/ CspHeaderFactory.java; service:security/ CspNonceHandler.java

## OntologyAiProviderException.java
- 이 파일을 씀 (2): service:ontology/ OntologyAiOutputValidator.java, OntologyAiService.java
- 이 파일이 씀 (1): service:exception/ WebServiceException.java

## OntologyValidationException.java
- 이 파일을 씀 (2): service:exception/ CatalogGenericExceptionMapper.java; service:ontology/ OntologyStructureValidator.java
- 쓰는 스키마 (2): schema:api/data/ ontologyReleaseStructureReport.json, ontologyValidationError.json

## PreconditionFailedException.java
- 이 파일을 씀 (38): service:config/source/ SettingsSourceService.java; service:context/center/ ContextFileProcessingService.java, ContextMemoryReconciler.java, ContextProcessingEngine.java, MemoryLinkWrites.java; service:context/review/ ExtractedMemoryApprover.java, GuardedMemoryPatch.java, MemoryConflictDecision.java, MemoryConflictResolution.java, MemoryEvidenceHolds.java; service:datacontract/odcs/ ODCSTestCaseMaterializer.java; service:exception/ CatalogGenericExceptionMapper.java; service:governance/workflows/ RegistryReviewNotes.java; service:governance/workflows/elements/nodes/automatedTask/impl/ RollbackEntityImpl.java; service:governance/workflows/util/ ApprovalCycleHistory.java; service:jdbi3/ ContextFileRepository.java, ContextMemoryRepository.java, EntityRepository.java, KnowledgePageRepository.java, OntologyRepository.java, OntologyWorkingState.java, SystemRepository.java, SystemTokenDAOs.java, TaskRepository.java, TestCaseResultRepository.java; service:ontology/ NativeOntologyDataGraphPager.java, OntologyBindingChangeExecutor.java, OntologyChangeEvidenceView.java, OntologyPackInstallations.java, OntologyReleaseCapture.java, OntologyReleaseComparison.java, OntologyReleasePublication.java, OntologyWorkingSnapshot.java; service:rdf/ GlossaryRdfImporter.java; service:resources/settings/ SettingsCache.java; service:resources/system/ SystemResource.java; service:security/jwt/ BotTokenRegenerator.java; service:util/ EntityETag.java

## RdfStorageMaintenanceExceptionMapper.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:rdf/storage/ RdfStorageMaintenanceException.java

## ReflectionException.java
- 이 파일을 씀 (2): service:secrets/converter/ ClassConverter.java; service:util/ ReflectionUtil.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## SearchIndexException.java
- 이 파일을 씀 (34): service:apps/bundles/insights/ DataInsightsApp.java, DataInsightsReportApp.java; service:apps/bundles/insights/processors/ CreateReportDataProcessor.java; service:apps/bundles/insights/sinks/ ReportDataSink.java; service:apps/bundles/insights/workflows/ DataInsightsWorkflow.java; service:apps/bundles/insights/workflows/costAnalysis/ CostAnalysisWorkflow.java; service:apps/bundles/insights/workflows/costAnalysis/processors/ AggregatedCostAnalysisReportDataAggregator.java, AggregatedCostAnalysisReportDataProcessor.java, DatabaseServiceTablesProcessor.java, RawCostAnalysisReportDataProcessor.java; service:apps/bundles/insights/workflows/dataAssets/ DataAssetsWorkflow.java; service:apps/bundles/insights/workflows/dataAssets/processors/ DataInsightsElasticSearchProcessor.java, DataInsightsEntityEnricherProcessor.java, DataInsightsOpenSearchProcessor.java; service:apps/bundles/insights/workflows/webAnalytics/ WebAnalyticsWorkflow.java; service:apps/bundles/insights/workflows/webAnalytics/processors/ WebAnalyticsEntityViewProcessor.java, WebAnalyticsUserActivityAggregator.java, WebAnalyticsUserActivityProcessor.java; service:apps/bundles/insights/workflows/webAnalytics/sources/ PaginatedWebAnalyticEventDataSource.java; service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, OpenSearchBulkSink.java, OpenSearchIndexSink.java; service:apps/bundles/searchIndex/distributed/ PartitionWorker.java; service:search/elasticsearch/ ElasticSearchEntitiesProcessor.java, ElasticSearchEntityTimeSeriesProcessor.java, ElasticSearchIndexSink.java; service:search/opensearch/ OpenSearchEntitiesProcessor.java, OpenSearchEntityTimeSeriesProcessor.java, OpenSearchIndexSink.java; service:workflows/interfaces/ Processor.java, Sink.java, Source.java; service:workflows/searchIndex/ PaginatedEntitiesSource.java, PaginatedEntityTimeSeriesSource.java
- 쓰는 스키마 (1): schema:system/ indexingError.json

## SecretsManagerException.java
- 이 파일을 씀 (10): service:secrets/ AzureKVSecretsManager.java, ExternalSecretsManager.java, GCPSecretsManager.java, InMemorySecretsManager.java, KubernetesSecretsManager.java, OwnedSecrets.java, SecretNameReservedException.java, SecretPathMigrationRun.java, SecretsManager.java; service:security/ BotTokenCheck.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## SecretsManagerUpdateException.java
- 이 파일을 씀 (3): service:secrets/ GCPSecretsManager.java, KubernetesSecretsManager.java, SecretsManagerUpdateService.java

## SettingsManagedByEnvironmentException.java
- 이 파일을 씀 (4): service:config/source/ SettingsSourceService.java, SettingsWriteGuard.java; service:jdbi3/ SystemRepository.java; service:resources/system/ SystemResource.java
- 이 파일이 씀 (2): service:config/source/ SettingsWriteGuard.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## SystemSettingsException.java
- 이 파일을 씀 (5): openmetadata-service/src/main/java/org/openmetadata/ DefaultOperationalConfigProvider.java; service:resources/system/ SearchSettingsHandler.java, SystemResource.java; service:util/ GlossaryTermRelationSettingsUtil.java, OpenMetadataBaseUrlValidator.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## TaskStateConflictException.java
- 이 파일을 씀 (7): service:context/review/ MemoryConflictResolution.java; service:governance/workflows/ AIAssetApprovalWorkflow.java; service:jdbi3/ OntologyReleaseRepository.java, OntologyRepository.java, TaskRepository.java; service:tasks/ TaskResolutionScope.java, TaskWorkflowHandler.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## UnhandledServerException.java
- 이 파일을 씀 (15): service:apps/bundles/autoPilot/ AutoPilotApp.java; service:apps/bundles/insights/search/ DataInsightsSearchInterface.java; service:apps/scheduler/ AppScheduler.java; service:exception/ CatalogGenericExceptionMapper.java, EntityRelationshipNotFoundException.java; service:governance/workflows/ WorkflowHandler.java; service:jdbi3/ TestCaseRepository.java, UsageRepository.java; service:logstorage/ DefaultLogStorage.java; service:resources/search/ SearchResource.java; service:resources/system/ SystemResource.java; service:secrets/ SecretsManagerUpdateService.java; service:security/ MultiUrlJwkProvider.java; service:util/ ParallelStreamUtil.java, SSLUtil.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## VectorDimensionException.java

## WebServiceException.java
- 이 파일을 씀 (2): service:exception/ AuthenticationException.java, OntologyAiProviderException.java

## WorkflowInstanceConflictException.java
- 이 파일을 씀 (2): service:governance/workflows/ OntologyReviewReconciler.java, WorkflowInstanceTerminator.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
