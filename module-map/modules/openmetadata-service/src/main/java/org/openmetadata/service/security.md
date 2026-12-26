# openmetadata-service/src/main/java/org/openmetadata/service/security

서버 인증과 인가. JwtFilter 가 토큰을 검증하고, DefaultAuthorizer 가 권한을 판단하며, OIDC 로그인 서블릿, 봇 가장(Impersonation), 키 집합 조회를 맡는다.

## ActiveDomainContext.java
- 이 파일을 씀 (5): service:security/ CatalogOpenIdAuthorizationRequestFilter.java, JwtFilter.java, NoopFilter.java; service:util/ EntityUtil.java, PerRequestContextCleaner.java
- 이 파일이 씀 (1): service:security/policyevaluator/ SubjectCache.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## ActivePersonaContext.java
- 이 파일을 씀 (6): service:resources/services/ingestionpipelines/ ServiceProgressSubscriber.java; service:security/ CatalogOpenIdAuthorizationRequestFilter.java, DefaultAuthorizer.java, JwtFilter.java, NoopFilter.java; service:util/ PerRequestContextCleaner.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## AuditReportAccess.java
- 이 파일을 씀 (1): service:security/ DefaultAuthorizer.java
- 이 파일이 씀 (4): service:/ Entity.java; service:security/ AuthorizationException.java; service:security/policyevaluator/ ResourceContextInterface.java, SubjectContext.java
- 쓰는 스키마 (2): schema:entity/ai/ auditReport.json; schema:type/ entityReference.json

## AuthCallbackServlet.java
- 이 파일이 씀 (6): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java, AuthenticationCodeFlowHandler.java, TestLoginCallbackPage.java; service:security/auth/ TestLoginRoundTrip.java, TestLoginSessions.java

## AuthLoginServlet.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java

## AuthLogoutServlet.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java

## AuthRefreshServlet.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java

## AuthRequest.java
- 이 파일을 씀 (30): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateTestCaseTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:apps/ AppTrigger.java; service:apps/bundles/autoPilot/ AutoPilotApp.java; service:jdbi3/ ConversationRepository.java, TaskRepository.java; service:resources/ EntityResource.java, EntityTimeSeriesResource.java; service:resources/ai/ AIGovernanceFrameworkResource.java, AIGovernanceWorkflowService.java; service:resources/automations/ WorkflowResource.java; service:resources/context/ ContextMemoryResource.java; service:resources/data/ ODCSTestCaseWriteGuard.java; service:resources/dqtests/ TestCaseDimensionResultResource.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java, TestCaseRowAuthorization.java, TestCaseWriteAuthRequests.java, TestSuiteResource.java; service:resources/events/ NotificationTemplateResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/knowledge/ KnowledgePageResource.java; service:resources/query/ QueryResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/tasks/ TaskResource.java; service:security/ Authorizer.java, DefaultAuthorizer.java, NoopAuthorizer.java, ViewPermissionFilter.java
- 이 파일이 씀 (2): service:security/policyevaluator/ OperationContext.java, ResourceContextInterface.java

## AuthServeletHandler.java
- 이 파일을 씀 (17): service:/ OpenMetadataApplication.java; service:security/ AuthCallbackServlet.java, AuthLoginServlet.java, AuthLogoutServlet.java, AuthRefreshServlet.java, AuthServeletHandlerFactory.java, AuthServeletHandlerRegistry.java, AuthenticationCodeFlowHandler.java, NoopAuthServeletHandler.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java; service:security/saml/ SamlAssertionConsumerServlet.java, SamlLoginCompletionServlet.java, SamlLoginServlet.java, SamlLogoutServlet.java, SamlTokenRefreshServlet.java

## AuthServeletHandlerFactory.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:security/ AuthenticationCodeFlowHandler.java
- 이 파일이 씀 (11): service:/ OpenMetadataApplicationConfig.java; service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java, AuthenticationCodeFlowHandler.java, NoopAuthServeletHandler.java, PublicOidcAuthServletHandler.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java, SecurityConfigurationManager.java; service:security/session/ SessionService.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json

## AuthServeletHandlerRegistry.java
- 이 파일을 씀 (16): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; service:/ OpenMetadataApplication.java; service:jdbi3/ UserRepository.java; service:resources/teams/ UserResource.java; service:security/ AuthCallbackServlet.java, AuthLoginServlet.java, AuthLogoutServlet.java, AuthRefreshServlet.java, AuthServeletHandlerFactory.java, JwtFilter.java; service:security/auth/ SamlAuthServletHandler.java; service:security/saml/ SamlAssertionConsumerServlet.java, SamlLoginCompletionServlet.java, SamlLoginServlet.java, SamlLogoutServlet.java, SamlTokenRefreshServlet.java
- 이 파일이 씀 (5): service:security/ AuthServeletHandler.java, AuthenticationCodeFlowHandler.java, NoopAuthServeletHandler.java, PublicOidcAuthServletHandler.java; service:security/session/ SessionService.java

## AuthenticationCodeFlowHandler.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ McpCallbackServlet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/validators/ IdTokenValidator.java; service:jdbi3/ SystemRepository.java; service:security/ AuthCallbackServlet.java, AuthServeletHandlerFactory.java, AuthServeletHandlerRegistry.java, JwtFilter.java, PublicOidcAuthServletHandler.java, TestLoginOidcHandler.java
- 이 파일이 씀 (27): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:audit/ AuditLogRepository.java; service:auth/ JwtResponse.java; service:exception/ AuthenticationException.java, EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, UserRepository.java; service:security/ AuthServeletHandler.java, AuthServeletHandlerFactory.java, EmailFirstUserProvisioner.java, OidcIdentityResolver.java, OidcProviderTokenRefresher.java, PublicOidcConfiguration.java, SecurityUtil.java, SignInFailedException.java, SignInFailure.java, UserProfileClaims.java; service:security/jwt/ JWTTokenGenerator.java; service:security/policyevaluator/ SubjectCache.java; service:security/session/ SessionRefreshInProgressException.java, SessionService.java, SessionStatus.java, UserSession.java; service:util/ TokenUtil.java, UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:api/teams/ createUser.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/teams/ role.json, user.json; schema:security/client/ oidcClientConfig.json; schema:type/ include.json

## AuthenticationException.java
- 이 파일을 씀 (26): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java; service:/ OpenMetadataApplication.java; service:exception/ CatalogGenericExceptionMapper.java; service:jdbi3/ UserRepository.java; service:rdf/agent/ AgentSparqlFailures.java; service:security/ CatalogOpenIdAuthorizationRequestFilter.java, DefaultAuthorizer.java, EmailFirstUserProvisioner.java, ImpersonationTargetNotFoundException.java, JwtFilter.java, JwtIdentityResolver.java, MultiUrlJwkProvider.java, ProviderTokenValidator.java, SecurityUtil.java, TokenAudience.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java, TestLoginAccountChecks.java, TestLoginCredentialHandler.java; service:security/credentials/ CredentialVerifier.java; service:security/jwt/ BotTokenRegenerator.java, JWTTokenGenerator.java, JwtSigningKey.java, PersonalAccessTokenRegenerator.java; service:socket/ SocketAddressFilter.java; service:util/ UserUtil.java

## AuthorizationException.java
- 이 파일을 씀 (75): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ AgentSparqlToolErrors.java, CommonUtils.java, CreateEntityTool.java, DefaultToolContext.java, MetricVariants.java, RdfMcpTool.java, RootCauseAnalysisTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:aicontext/ AIContextBuilder.java, PersonaContextAccess.java; service:context/review/ ExtractedMemoryApprover.java, MemoryConflictResolution.java; service:exception/ CatalogGenericExceptionMapper.java; service:governance/approval/ ChangeRequestVisibility.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, OntologyReviewReconciler.java, StageOwnership.java; service:jdbi3/ AISkillRepository.java, ActivityStreamRepository.java, ContextMemoryRepository.java, ConversationRepository.java, EntityRepository.java, GlossaryTermRepository.java, MetricRepository.java, TaskRepository.java, TeamRepository.java, TestCaseRepository.java, UserRepository.java; service:ontology/ OntologyBindingAccess.java, OntologyBindingGraphLinks.java, OntologyBoundAssetLinks.java, OntologyChangeSetReadAccess.java, OntologyCheckReconciler.java, OntologyConceptBindingService.java, OntologyConceptQueryService.java, OntologyMappingReader.java, OntologyReleaseActivation.java; service:openlineage/ OpenLineageEntityCreator.java; service:rdf/agent/ AgentSparqlFailures.java; service:resources/ EntityResource.java; service:resources/activity/ ActivityResource.java; service:resources/ai/ AIGovernanceAssetReader.java; service:resources/apps/ AppResource.java; service:resources/audit/ AuditLogResource.java; service:resources/automations/ WorkflowResource.java; service:resources/context/ ContextMemoryAnchorAccess.java, ContextMemoryResource.java, ContextMemoryWriteAccess.java; service:resources/data/ DataContractResource.java, ODCSTestCaseWriteGuard.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java; service:resources/drive/ ContextFileResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/metrics/ MetricGroupResource.java, MetricResource.java; service:resources/ontology/ OntologyResource.java; service:resources/rdf/ RdfResource.java; service:resources/services/ ServicesOverviewResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineSecrets.java, ServiceProgressSubscriber.java; service:resources/tags/ TagResource.java; service:resources/tasks/ TaskAboutVisibility.java, TaskResource.java; service:resources/teams/ TeamGrantAuthorizer.java, TeamResource.java, UserResource.java; service:security/ AuditReportAccess.java, DefaultAuthorizer.java, EntityTypeAccess.java, ImpersonationAuthorizer.java, ImpersonationDeniedException.java, ImpersonationRestrictionFilter.java, PolicyDeniedException.java, ViewPermissionFilter.java; service:security/policyevaluator/ PolicyEvaluator.java

## AuthorizationLogic.java
- 이 파일을 씀 (25): service:jdbi3/ ConversationRepository.java, TaskRepository.java; service:resources/ EntityResource.java, EntityTimeSeriesResource.java; service:resources/ai/ AIGovernanceFrameworkResource.java, AIGovernanceWorkflowService.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/context/ ContextMemoryResource.java; service:resources/data/ ODCSTestCaseWriteGuard.java; service:resources/dqtests/ TestCaseDimensionResultResource.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java, TestSuiteResource.java; service:resources/events/ NotificationTemplateResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/knowledge/ KnowledgePageResource.java; service:resources/query/ QueryResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/tasks/ TaskResource.java; service:security/ Authorizer.java, DefaultAuthorizer.java, NoopAuthorizer.java, ViewPermissionFilter.java

## Authorizer.java
- 이 파일을 씀 (240): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CompanyContextTool.java, CreateEntityTool.java, CreateTermRelationTool.java, CreateTestCaseTool.java, DefaultToolContext.java, DescribeEntityTypeTool.java, FindContextTool.java, GetConceptContextTool.java, GetEntityTool.java, GetLineageTool.java, GetPersonaContextTool.java, GetUserContextTool.java, LineageTool.java, McpResponseUtils.java, McpTool.java, MetricRelationVisibility.java, MetricVariants.java, OntologyDescribeTool.java, PatchEntityTool.java, RdfMcpTool.java, ReadableTestDefinitions.java, RootCauseAnalysisTool.java, SearchMetadataTool.java, SemanticSearchTool.java, ShaclValidateTool.java, TestDefinitionsTool.java, TypedMcpTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:/ Entity.java, OpenMetadataApplication.java; service:aicontext/ AIContextBuilder.java, AIContextFinderAccess.java, ConceptContextCatalog.java, PersonaContextAccess.java, PersonaContextBuilder.java, PersonaContextCache.java, PersonaContextVisibility.java; service:apps/ McpServerProvider.java; service:context/entity/ ContextEntityPromptService.java, DefaultContextEntityPromptLoader.java; service:glossary/ GlossaryTermPropertyVisibility.java; service:governance/approval/ ChangeRequestVisibility.java; service:jdbi3/ ActivityStreamRepository.java, ColumnRepository.java, ConversationRepository.java, EntityRepository.java, KnowledgePageRepository.java, SystemRepository.java, TableRepository.java, TaskRepository.java, GlossaryTermRepository.java; service:lineage/ LineageHydrator.java, LineagePermissionFilter.java; service:ontology/ NativeOntologyDataGraphService.java, OntologyBindingAccess.java, OntologyBindingChangeExecutor.java, OntologyChangeEvidenceView.java, OntologyChangeSetReadAccess.java, OntologyCheckReconciler.java, OntologyConceptBindingService.java, OntologyConceptQueryService.java, OntologyMappingHealthService.java, OntologyStatementService.java, OntologyTableMappings.java; service:resources/ ChangeSummaryResource.java, CollectionRegistry.java, EntityResource.java, EntityTimeSeriesResource.java; service:resources/activity/ ActivityResource.java; service:resources/ai/ AIApplicationResource.java, AIContextResource.java, AIFrameworkControlResource.java, AIGovernanceAssetReader.java, AIGovernanceFrameworkResource.java, AIGovernancePolicyResource.java, AIGovernanceResource.java, AIGovernanceWorkflowService.java, AISkillResource.java, AgentExecutionResource.java, AuditReportResource.java, LLMModelResource.java, McpExecutionResource.java, McpServerResource.java, PromptTemplateResource.java; service:resources/analytics/ ReportDataResource.java, WebAnalyticEventResource.java; service:resources/apis/ APICollectionResource.java, APIEndpointResource.java; service:resources/apps/ AppMarketPlaceResource.java, AppResource.java; service:resources/attachments/ AttachmentResource.java; service:resources/audit/ AuditLogResource.java; service:resources/automations/ WorkflowResource.java; service:resources/bots/ BotResource.java; service:resources/charts/ ChartResource.java; service:resources/columns/ ColumnResource.java; service:resources/context/ ContextMemoryEvidenceAccess.java, ContextMemoryResource.java; service:resources/dashboards/ DashboardResource.java; service:resources/data/ DataContractResource.java, ODCSTestCaseWriteGuard.java; service:resources/databases/ DatabaseResource.java, DatabaseSchemaResource.java, StoredProcedureResource.java, TableResource.java; service:resources/datainsight/ DataInsightChartResource.java; service:resources/datainsight/system/ DataInsightSystemChartResource.java; service:resources/datamodels/ DashboardDataModelResource.java; service:resources/docstore/ DocStoreResource.java; service:resources/domains/ DataProductResource.java, DomainResource.java; service:resources/dqtests/ DataQualityDimensionResource.java, TestCaseDimensionResultResource.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java, TestCaseRowAuthorization.java, TestDefinitionResource.java, TestSuiteResource.java; service:resources/drive/ ContextFileResource.java, FolderResource.java; service:resources/drives/ DirectoryResource.java, FileResource.java, SpreadsheetResource.java, WorksheetResource.java; service:resources/entityProfiles/ EntityProfileResource.java; service:resources/events/ ChangeEventVisibility.java, EventResource.java, NotificationTemplateResource.java; service:resources/events/subscription/ DestinationTestSecrets.java, EventSubscriptionResource.java; service:resources/feeds/ AnnouncementResource.java, AnnouncementVisibility.java, ConversationResource.java, TaskFormSchemaResource.java; service:resources/glossary/ GlossaryResource.java, GlossaryTermResource.java; service:resources/governance/ ChangeRequestResource.java, IntakeFormResource.java, WorkflowDefinitionResource.java, WorkflowInstanceResource.java, WorkflowInstanceStateResource.java; service:resources/knowledge/ KnowledgePageResource.java; service:resources/kpi/ KpiResource.java; service:resources/learning/ LearningResourceResource.java; service:resources/lineage/ LineageEdgeAccess.java, LineageResource.java, OpenLineageResource.java; service:resources/mcp/ McpConnectionResource.java, McpOAuthClientResource.java, McpUsageResource.java; service:resources/metrics/ MetricGroupResource.java, MetricResource.java; service:resources/mlmodels/ MlModelResource.java; service:resources/ontology/ OntologyAiResource.java, OntologyAxiomResource.java, OntologyBulkResource.java, OntologyChangeSetResource.java, OntologyConceptResource.java, OntologyDeclinedDefinitionEndpoint.java, OntologyEditLockResource.java, OntologyImpactResource.java, OntologyPackResource.java, OntologyPatternResource.java, OntologyPropertyResource.java, OntologyReasoningResource.java, OntologyReleaseResource.java, OntologyResource.java, OntologyResourceAccess.java, OntologyShapeResource.java, RelationshipTypeResource.java; service:resources/permissions/ PermissionsResource.java; service:resources/pipelines/ PipelineResource.java; service:resources/policies/ PolicyResource.java; service:resources/query/ QueryCostResource.java, QueryResource.java; service:resources/rbac/ RbacPreferencesResource.java; service:resources/rdf/ LodResource.java, RdfReindexResource.java, RdfResource.java, RdfSqlResource.java; service:resources/reports/ ReportResource.java; service:resources/scim/ ScimResource.java; service:resources/search/ SearchReindexResource.java, SearchResource.java, VectorSearchResource.java; service:resources/searchindex/ SearchIndexResource.java; service:resources/services/ ServiceEntityResource.java, ServicesOverviewResource.java; service:resources/services/apiservices/ APIServiceResource.java; service:resources/services/connections/ TestConnectionDefinitionResource.java; service:resources/services/dashboard/ DashboardServiceResource.java; service:resources/services/database/ DatabaseServiceResource.java; service:resources/services/drive/ DriveServiceResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java, IngestionPipelineSecrets.java, IngestionPipelineTriggers.java, ServiceProgressSubscriber.java; service:resources/services/ingestionpipelines/run/ EntityPipelineRunner.java; service:resources/services/llm/ LLMServiceResource.java; service:resources/services/mcp/ McpServiceResource.java; service:resources/services/messaging/ MessagingServiceResource.java; service:resources/services/metadata/ MetadataServiceResource.java; service:resources/services/mlmodel/ MlModelServiceResource.java; service:resources/services/pipeline/ PipelineServiceResource.java; service:resources/services/searchIndexes/ SearchServiceResource.java; service:resources/services/security/ SecurityServiceResource.java; service:resources/services/storage/ StorageServiceResource.java; service:resources/storages/ ContainerResource.java; service:resources/system/ DiagnosticsResource.java, SystemResource.java; service:resources/tags/ ClassificationResource.java, TagResource.java; service:resources/tasks/ TaskAboutVisibility.java, TaskResource.java; service:resources/teams/ PersonaResource.java, RoleResource.java, TeamGrantAuthorizer.java, TeamResource.java, UserResource.java; service:resources/testsupport/ TestSupportSearchResource.java; service:resources/topics/ TopicResource.java; service:resources/types/ TypeResource.java; service:resources/usage/ UsageResource.java; service:search/ EntityRelationshipPermissionFilter.java; service:search/lineage/ SearchHitLineageFilter.java, SearchLineagePermissionFilter.java; service:search/security/ ContextMemorySearchEvidence.java; service:security/ DefaultAuthorizer.java, EntityTypeAccess.java, NoopAuthorizer.java, PagePermissionsResolver.java, PatchRequester.java, ServiceConnectionAccess.java, ViewPermissionFilter.java; service:security/mask/ PIIMasker.java, TestCaseSearchMasker.java; service:util/ JsonPatchUtils.java
- 이 파일이 씀 (7): service:/ OpenMetadataApplicationConfig.java; service:security/ AuthRequest.java, AuthorizationLogic.java, ChangeActor.java; service:security/listaccess/ CallerScope.java; service:security/policyevaluator/ OperationContext.java, ResourceContextInterface.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json, resourcePermission.json; schema:type/ entityReference.json

## BotTokenCheck.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (6): service:/ OpenMetadataApplicationConfig.java; service:exception/ BotUserNotFoundException.java, SecretsManagerException.java; service:secrets/ SecretsManagerFactory.java; service:security/ JwtFilter.java; service:util/ OpenMetadataConnectionBuilder.java
- 쓰는 스키마 (1): schema:entity/services/connections/metadata/ openMetadataConnection.json

## CatalogOpenIdAuthorizationRequestFilter.java
- 이 파일을 씀 (1): service:security/ SecurityUtil.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ ActiveDomainContext.java, ActivePersonaContext.java, AuthenticationException.java, CatalogPrincipal.java, JwtFilter.java; service:security/auth/ CatalogSecurityContext.java
- 쓰는 스키마 (2): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json

## CatalogPrincipal.java
- 이 파일을 씀 (6): service:resources/teams/ UserResource.java; service:search/lineage/ SearchLineagePermissionFilter.java; service:search/security/ ContextMemorySearchEvidence.java; service:security/ CatalogOpenIdAuthorizationRequestFilter.java, JwtFilter.java, NoopFilter.java

## ChangeActor.java
- 이 파일을 씀 (26): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:governance/approval/ ApprovalGate.java; service:governance/workflows/ RegistryReviewNotes.java; service:governance/workflows/elements/nodes/automatedTask/impl/ RollbackEntityImpl.java; service:jdbi3/ AIApplicationConsumerRepository.java, AIApplicationRepository.java, AISkillRepository.java, DataProductRepository.java, DomainRepository.java, EntityRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, MetricGroupRepository.java, MetricRepository.java, TeamRepository.java, EntityPatchBatch.java; service:ontology/ OntologyCheckReconciler.java; service:resources/ EntityResource.java; service:resources/ai/ AIGovernanceWorkflowService.java; service:resources/domains/ DataProductResource.java; service:resources/glossary/ GlossaryTermResource.java; service:security/ Authorizer.java, DefaultAuthorizer.java, NoopAuthorizer.java, PatchRequester.java, ViewPermissionFilter.java
- 이 파일이 씀 (3): service:/ Entity.java; service:security/ ImpersonationContext.java, SecurityUtil.java

## ColumnFieldAccess.java
- 이 파일을 씀 (2): service:jdbi3/ ColumnRepository.java; service:resources/databases/ TableResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ColumnSortOrder.java, TableRepository.java; service:security/ ViewOperations.java, ViewPermissionFilter.java; service:security/policyevaluator/ ResourceContextInterface.java; service:util/ EntityUtil.java
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourceDescriptor.json

## ContainerRequestFilterManager.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:security/ DelegatingContainerRequestFilter.java

## CspNonceHandler.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java; service:exception/ OMErrorPageHandler.java; service:resources/system/ IndexResource.java; service:socket/ OpenMetadataAssetServlet.java
- 이 파일이 씀 (1): service:config/web/ CspHeaderFactory.java

## DefaultAuthorizer.java
- 설명: Authorizer 구현. authorize 가 authorizeSubject 로 관리자가 아니면 PolicyEvaluator.hasPermission 을 호출하며 OperationContext 를 복제하지 않는다. authorizeRequests 는 AuthRequest 마다 자기 OperationContext 를 쓰고 ANY 에서도 Deny 를 놓치지 않게 모두 평가한다.
- 이 파일을 씀 (76): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, FindContextTool.java, GetEntityTool.java, GetLineageTool.java, GetUserContextTool.java, RootCauseAnalysisTool.java, SearchMetadataTool.java; service:aicontext/ AIContextBuilder.java, ConceptContextCatalog.java, PersonaContextAccess.java; service:context/center/ ContextFilePassageService.java; service:context/review/ MemoryConflictResolution.java; service:docstore/ PersonaLayoutDocument.java; service:glossary/ GlossaryTermPropertyVisibility.java; service:jdbi3/ ActivityStreamRepository.java, ContextFileRepository.java, ConversationRepository.java, DataProductRepository.java, DomainRepository.java, EntityRepository.java, GlossaryTermRepository.java, KnowledgePageRepository.java, TeamRepository.java; service:ontology/ NativeOntologyDataGraphService.java; service:resources/ EntityResource.java, EntityTimeSeriesResource.java; service:resources/activity/ ActivityResource.java; service:resources/ai/ AIContextResource.java, AISkillVisibility.java; service:resources/analytics/ WebAnalyticEventResource.java; service:resources/audit/ AuditLogResource.java; service:resources/automations/ WorkflowResource.java; service:resources/context/ ContextMemoryAnchorAccess.java, ContextMemoryVisibility.java, MemoryExtractionAccess.java; service:resources/csv/ CsvAsyncJobResource.java, CsvDocumentationResource.java; service:resources/databases/ DatabaseSchemaResource.java, TableResource.java; service:resources/datainsight/ DataInsightChartResource.java; service:resources/datainsight/system/ DataInsightSystemChartResource.java; service:resources/domains/ DataProductResource.java, DomainResource.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java, TestCaseResultResource.java, TestCaseRowAuthorization.java, TestSuiteResource.java; service:resources/drive/ ContextFileResource.java, ContextFileVisibility.java; service:resources/entityProfiles/ EntityProfileResource.java; service:resources/events/ ChangeEventVisibility.java; service:resources/events/subscription/ EventSubscriptionResource.java; service:resources/feeds/ AnnouncementVisibility.java; service:resources/glossary/ GlossaryResource.java, GlossaryTermResource.java; service:resources/knowledge/ KnowledgePageResource.java; service:resources/kpi/ KpiResource.java; service:resources/lineage/ LineageEdgeAccess.java, LineageResource.java; service:resources/ontology/ OntologyBulkResource.java, OntologyImpactResource.java, OntologyPackResource.java; service:resources/search/ SearchResource.java, VectorSearchResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/tags/ TagResource.java; service:resources/tasks/ TaskAboutVisibility.java, TaskResource.java; service:resources/teams/ TeamResource.java, UserResource.java; service:secrets/masker/ ConnectionSecretsGuard.java; service:security/ EntityTypeAccess.java, ViewPermissionFilter.java; service:security/listaccess/ AccessScope.java, RowFilterCompiler.java; service:util/ EntityUtil.java
- 이 파일이 씀 (28): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:monitoring/ RequestLatencyContext.java; service:security/ ActivePersonaContext.java, AuditReportAccess.java, AuthRequest.java, AuthenticationException.java, AuthorizationException.java, AuthorizationLogic.java, Authorizer.java, ChangeActor.java, ImpersonationAuthorizer.java, ImpersonationContext.java, PolicyDeniedException.java, SecurityUtil.java; service:security/auth/ CatalogSecurityContext.java, SecurityConfigurationManager.java; service:security/listaccess/ CallerScope.java, ListAccess.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, PolicyEvaluator.java, ResourceContextInterface.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:configuration/ authorizerConfiguration.json; schema:entity/policies/accessControl/ resourceDescriptor.json, resourcePermission.json; schema:type/ entityReference.json

## DelegatingContainerRequestFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:security/ ContainerRequestFilterManager.java

## EmailFirstUserProvisioner.java
- 이 파일을 씀 (4): service:security/ AuthenticationCodeFlowHandler.java; service:security/auth/ LdapAuthenticator.java, SamlAuthServletHandler.java, TestLoginAccountChecks.java
- 이 파일이 씀 (5): service:exception/ EntityNotFoundException.java; service:jdbi3/ UserRepository.java; service:security/ AuthenticationException.java, SecurityUtil.java; service:util/ UserUtil.java
- 쓰는 스키마 (2): schema:configuration/ authorizerConfiguration.json; schema:entity/teams/ user.json

## EntityTypeAccess.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CompanyContextTool.java, TestDefinitionsTool.java; service:aicontext/ AIContextFinderAccess.java
- 이 파일이 씀 (7): service:security/ AuthorizationException.java, Authorizer.java, DefaultAuthorizer.java, PolicyDeniedException.java; service:security/policyevaluator/ OperationContext.java, PolicyEvaluator.java, ResourceContext.java
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourceDescriptor.json

## FetchBudget.java
- 이 파일을 씀 (1): service:security/ KeySetSource.java

## IdentityEndpoint.java
- 이 파일을 씀 (10): service:resources/bots/ BotResource.java; service:resources/mcp/ McpConnectionResource.java, McpOAuthClientResource.java; service:resources/policies/ PolicyResource.java; service:resources/scim/ ScimResource.java; service:resources/system/ SystemResource.java; service:resources/teams/ RoleResource.java, TeamResource.java, UserResource.java; service:security/ ImpersonationRestrictionFilter.java

## IdentityProviderKeys.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/validators/ IdTokenValidator.java; service:security/ MultiUrlJwkProvider.java, ProviderTokenValidator.java
- 이 파일이 씀 (3): service:security/ KeySetFetchPolicy.java, KeySetSource.java, PublicOidcConfiguration.java

## ImpersonationAuthorizer.java
- 이 파일을 씀 (2): service:security/ DefaultAuthorizer.java, JwtFilter.java
- 이 파일이 씀 (9): service:/ Entity.java; service:security/ AuthorizationException.java, ImpersonationContext.java, ImpersonationDeniedException.java; service:security/policyevaluator/ OperationContext.java, PolicyEvaluator.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ user.json; schema:type/ include.json

## ImpersonationCleanupFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:util/ PerRequestContextCleaner.java

## ImpersonationContext.java
- 이 파일을 씀 (48): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java, CreateTestCaseTool.java, McpChangeEventUtil.java, PatchEntityTool.java, RdfMcpTool.java, SparqlQueryTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:csv/ CsvAsyncJobManager.java, CsvImportExportJobHandler.java; service:datacontract/odcs/ ODCSTestCaseMaterializer.java; service:events/ ChangeEventHandler.java; service:governance/approval/ ApprovalDecisionService.java; service:jdbi3/ AIGovernanceFrameworkRepository.java, ColumnRepository.java, ContextMemoryRepository.java, ConversationRepository.java, DomainRepository.java, EntityRepository.java, GlossaryRepository.java, LineageRepository.java, TestSuiteRepository.java; service:ontology/ OntologyBulkDraftFactory.java, OntologyChangeOperationExecutor.java, OntologyPackSliceApplier.java, OntologyPatternInstantiationService.java; service:rdf/ OpenMetadataSavedSparqlQueryDocumentRepository.java; service:rdf/agent/ AgentSparqlService.java; service:resources/ EntityResource.java; service:resources/apps/ AppResource.java; service:resources/dqtests/ TestCaseResource.java; service:resources/drive/ ContextFileResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/lineage/ LineageResource.java; service:resources/rdf/ RdfResource.java; service:resources/services/ingestionpipelines/ ServiceProgressSubscriber.java; service:resources/teams/ TeamGrantAuthorizer.java, TeamResource.java; service:search/security/ RBACConditionEvaluator.java; service:security/ ChangeActor.java, DefaultAuthorizer.java, ImpersonationAuthorizer.java, JwtFilter.java; service:security/listaccess/ PolicyPushdownCache.java, SubjectCaller.java; service:security/policyevaluator/ RuleEvaluator.java; service:util/ EntityUtil.java, PerRequestContextCleaner.java

## ImpersonationDeniedException.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; service:rdf/agent/ AgentSparqlFailures.java; service:security/ ImpersonationAuthorizer.java, JwtFilter.java
- 이 파일이 씀 (1): service:security/ AuthorizationException.java

## ImpersonationRestrictionFilter.java
- 이 파일이 씀 (3): service:security/ AuthorizationException.java, IdentityEndpoint.java, SecurityUtil.java

## ImpersonationTargetNotFoundException.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; service:rdf/agent/ AgentSparqlFailures.java; service:security/ JwtFilter.java
- 이 파일이 씀 (1): service:security/ AuthenticationException.java

## JwtFilter.java
- 이 파일을 씀 (15): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ AuthEnrichedMcpContextExtractor.java, McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java; service:events/ EventFilter.java; service:jdbi3/ SystemRepository.java, UserRepository.java; service:resources/teams/ UserResource.java; service:security/ BotTokenCheck.java, CatalogOpenIdAuthorizationRequestFilter.java, JwtIdentityResolver.java, NoopFilter.java, SecurityUtil.java; service:security/auth/ TestLoginService.java; service:security/jwt/ JWTTokenGenerator.java; service:socket/ SocketAddressFilter.java
- 이 파일이 씀 (35): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:cache/ Invalidatable.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ OAuthDAOs.java; service:monitoring/ RequestLatencyContext.java; service:security/ ActiveDomainContext.java, ActivePersonaContext.java, AuthServeletHandlerRegistry.java, AuthenticationCodeFlowHandler.java, AuthenticationException.java, CatalogPrincipal.java, ImpersonationAuthorizer.java, ImpersonationContext.java, ImpersonationDeniedException.java, ImpersonationTargetNotFoundException.java, JwtIdentityResolver.java, MultiUrlJwkProvider.java, ProviderTokenValidator.java, SecurityUtil.java, TokenAudience.java; service:security/auth/ CatalogSecurityContext.java; service:security/credentials/ CredentialVerifier.java, Credentials.java, OmCredential.java; service:security/jwt/ JWTTokenGenerator.java, JwtSigningKey.java; service:security/policyevaluator/ SubjectCache.java; service:security/saml/ JwtTokenCacheManager.java; service:security/session/ SessionProviders.java, SessionService.java, SessionStatus.java, UserSession.java; service:util/ UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java
- 쓰는 스키마 (9): schema:auth/ logoutRequest.json, serviceTokenEnum.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/teams/ user.json; schema:security/client/ oidcClientConfig.json; schema:type/ entityReference.json, include.json

## JwtIdentityResolver.java
- 이 파일을 씀 (2): service:security/ JwtFilter.java; service:security/auth/ TestLoginService.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ AuthenticationException.java, JwtFilter.java, SecurityUtil.java; service:security/jwt/ JWTTokenGenerator.java

## KeySetFetchPolicy.java
- 이 파일을 씀 (3): service:security/ IdentityProviderKeys.java, KeySetSource.java, MultiUrlJwkProvider.java

## KeySetSource.java
- 이 파일을 씀 (1): service:security/ IdentityProviderKeys.java
- 이 파일이 씀 (2): service:security/ FetchBudget.java, KeySetFetchPolicy.java

## LocalJwkProvider.java
- 이 파일을 씀 (1): service:security/ MultiUrlJwkProvider.java
- 이 파일이 씀 (3): service:security/jwt/ JWKSKey.java, JWTTokenGenerator.java, JwtSigningKey.java

## McpClientPolicy.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ AuthorizationHandler.java, RegistrationHandler.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java
- 쓰는 스키마 (1): schema:configuration/ mcpConfiguration.json

## MultiUrlJwkProvider.java
- 이 파일을 씀 (1): service:security/ JwtFilter.java
- 이 파일이 씀 (5): service:exception/ UnhandledServerException.java; service:security/ AuthenticationException.java, IdentityProviderKeys.java, KeySetFetchPolicy.java, LocalJwkProvider.java

## NoopAuthServeletHandler.java
- 이 파일을 씀 (5): service:security/ AuthServeletHandlerFactory.java, AuthServeletHandlerRegistry.java, PublicOidcAuthServletHandler.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java
- 이 파일이 씀 (1): service:security/ AuthServeletHandler.java

## NoopAuthorizer.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (15): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ UserRepository.java, EntityRepository.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java, ChangeActor.java; service:security/listaccess/ CallerScope.java; service:security/policyevaluator/ OperationContext.java, PolicyEvaluator.java, ResourceContextInterface.java; service:util/ RestUtil.java, UserUtil.java
- 쓰는 스키마 (6): schema:api/teams/ createUser.json; schema:entity/policies/accessControl/ resourceDescriptor.json, resourcePermission.json; schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## NoopFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (5): service:security/ ActiveDomainContext.java, ActivePersonaContext.java, CatalogPrincipal.java, JwtFilter.java; service:security/auth/ CatalogSecurityContext.java
- 쓰는 스키마 (2): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json

## OidcIdentityResolver.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ McpCallbackServlet.java; service:security/ AuthenticationCodeFlowHandler.java; service:security/auth/ TestLoginService.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ AuthenticationException.java; service:security/ SecurityUtil.java, UserProfileClaims.java
- 쓰는 스키마 (2): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json

## OidcProviderTokenRefresher.java
- 이 파일을 씀 (2): service:security/ AuthenticationCodeFlowHandler.java, TestLoginOidcHandler.java

## PagePermissionsResolver.java
- 이 파일을 씀 (2): service:resources/ EntityResource.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ EntityRepository.java; service:security/ Authorizer.java; service:security/policyevaluator/ BulkFieldHydrator.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourcePermission.json; schema:type/ include.json

## PatchRequester.java
- 이 파일을 씀 (12): service:jdbi3/ AssetEditService.java, AssetTagLabelService.java, DataProductRepository.java, DomainRepository.java, EntityPatchBatch.java, EntityRepository.java, GlossaryTermRepository.java, TagRepository.java; service:resources/ EntityResource.java; service:resources/domains/ DataProductResource.java, DomainResource.java; service:resources/glossary/ GlossaryTermResource.java
- 이 파일이 씀 (2): service:security/ Authorizer.java, ChangeActor.java

## Permissions.java
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourceDescriptor.json

## PolicyDeniedException.java
- 이 파일을 씀 (4): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:security/ DefaultAuthorizer.java, EntityTypeAccess.java; service:security/policyevaluator/ CompiledRule.java
- 이 파일이 씀 (1): service:security/ AuthorizationException.java

## ProviderTokenValidator.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/validators/ IdTokenValidator.java; service:security/ JwtFilter.java, PublicOidcAuthServletHandler.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ AuthenticationException.java, IdentityProviderKeys.java, SecurityUtil.java
- 쓰는 스키마 (1): schema:entity/services/connections/metadata/ openMetadataConnection.json

## PublicOidcAuthServletHandler.java
- 이 파일을 씀 (3): service:security/ AuthServeletHandlerFactory.java, AuthServeletHandlerRegistry.java, PublicOidcConfiguration.java
- 이 파일이 씀 (7): service:security/ AuthenticationCodeFlowHandler.java, NoopAuthServeletHandler.java, ProviderTokenValidator.java, PublicOidcConfiguration.java; service:security/session/ SessionService.java; service:util/ ValidationHttpUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:security/client/ oidcClientConfig.json

## PublicOidcConfiguration.java
- 이 파일을 씀 (3): service:security/ AuthenticationCodeFlowHandler.java, IdentityProviderKeys.java, PublicOidcAuthServletHandler.java
- 이 파일이 씀 (3): service:security/ PublicOidcAuthServletHandler.java; service:util/ OutboundUrlBlockedException.java, OutboundUrlPolicy.java
- 쓰는 스키마 (1): schema:entity/services/connections/metadata/ openMetadataConnection.json

## SamlIdentityResolver.java
- 이 파일을 씀 (3): service:security/auth/ SamlAuthServletHandler.java, TestLoginService.java; service:security/saml/ TestLoginSamlHandler.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ AuthenticationException.java; service:security/ SecurityUtil.java
- 쓰는 스키마 (2): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json

## SecurityUtil.java
- 이 파일을 씀 (37): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ McpCallbackServlet.java; service:alerting/channel/webhook/ WebhookRequests.java; service:events/ ChangeEventHandler.java; service:jdbi3/ EntityRepository.java, SystemRepository.java, UserRepository.java; service:resources/activity/ ActivityResource.java; service:resources/bots/ BotResource.java; service:resources/context/ ContextMemoryWriteAccess.java; service:resources/system/ SystemResource.java; service:resources/teams/ TeamGrantAuthorizer.java, TeamResource.java, UserResource.java; service:security/ AuthenticationCodeFlowHandler.java, ChangeActor.java, DefaultAuthorizer.java, EmailFirstUserProvisioner.java, ImpersonationRestrictionFilter.java, JwtFilter.java, JwtIdentityResolver.java, OidcIdentityResolver.java, ProviderTokenValidator.java, SamlIdentityResolver.java, UserProfileClaims.java; service:security/auth/ BasicAuthServletHandler.java, BasicAuthenticator.java, LdapAuthServletHandler.java, LdapAuthenticator.java, SamlAuthServletHandler.java, TestLoginAccountChecks.java, TestLoginCredentialHandler.java, TestLoginService.java; service:security/jwt/ JWTTokenGenerator.java; service:security/listaccess/ ConditionTranslator.java; service:security/policyevaluator/ RuleEvaluator.java; service:socket/ SocketAddressFilter.java; service:util/ UserUtil.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ OpenMetadataApplicationConfig.java; service:exception/ EntityNotFoundException.java; service:resources/settings/ SettingsCache.java; service:security/ AuthenticationException.java, CatalogOpenIdAuthorizationRequestFilter.java, JwtFilter.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (4): schema:auth/ loginRequest.json; schema:configuration/ authorizerConfiguration.json, loginConfiguration.json; schema:settings/ settings.json

## ServiceConnectionAccess.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java; service:resources/services/ ServiceEntityResource.java
- 이 파일이 씀 (2): service:security/ Authorizer.java; service:security/policyevaluator/ ResourceContextInterface.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json, resourcePermission.json

## SignInFailedException.java
- 이 파일을 씀 (2): service:security/ AuthenticationCodeFlowHandler.java, SignInFailure.java
- 이 파일이 씀 (1): service:security/ SignInFailure.java

## SignInFailure.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ McpCallbackServlet.java; service:security/ AuthenticationCodeFlowHandler.java, SignInFailedException.java
- 이 파일이 씀 (1): service:security/ SignInFailedException.java

## TestLoginCallbackPage.java
- 이 파일을 씀 (2): service:security/ AuthCallbackServlet.java; service:security/saml/ SamlAssertionConsumerServlet.java

## TestLoginOidcHandler.java
- 이 파일을 씀 (1): service:security/auth/ TestLoginRoundTrip.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ AuthenticationCodeFlowHandler.java, OidcProviderTokenRefresher.java; service:security/auth/ TestLoginHandshake.java, TestLoginService.java, TestLoginStageRecorder.java
- 쓰는 스키마 (3): schema:configuration/ securityConfiguration.json; schema:security/client/ oidcClientConfig.json; schema:system/ testLoginResult.json

## TokenAudience.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/util/ McpResourceUri.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java; service:security/ JwtFilter.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ AuthenticationException.java

## TokenValidityResolver.java
- 이 파일을 씀 (2): service:jdbi3/ SystemRepository.java; service:security/saml/ SamlSettingsHolder.java

## UserProfileClaims.java
- 이 파일을 씀 (2): service:security/ AuthenticationCodeFlowHandler.java, OidcIdentityResolver.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ SecurityUtil.java
- 쓰는 스키마 (2): schema:entity/teams/ user.json; schema:type/ profile.json

## ViewOperations.java
- 이 파일을 씀 (4): service:lineage/ LineageHydrator.java; service:resources/ EntityResource.java; service:resources/drive/ FolderResource.java; service:security/ ColumnFieldAccess.java
- 이 파일이 씀 (2): service:/ ResourceRegistry.java; service:util/ EntityUtil.java
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourceDescriptor.json

## ViewPermissionFilter.java
- 이 파일을 씀 (44): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CompanyContextTool.java, ReadableTestDefinitions.java, SemanticSearchTool.java; service:aicontext/ AIContextBuilder.java; service:audit/ AuditLogRepository.java; service:glossary/ GlossaryTermPropertyExport.java, GlossaryTermPropertyVisibility.java; service:jdbi3/ ColumnRepository.java, ContextFileRepository.java, ConversationRepository.java, EntityRepository.java, GlossaryTermRepository.java, KnowledgePageRepository.java; service:lineage/ LineageHydrator.java, LineagePermissionFilter.java; service:ontology/ NativeOntologyDataGraphService.java; service:resources/ EntityResource.java; service:resources/activity/ ActivityResource.java; service:resources/ai/ AIGovernanceAssetReader.java, AIGovernanceWorkflowService.java, AISkillApprovalVisibility.java, AISkillVisibility.java, AgentExecutionResource.java, McpExecutionResource.java; service:resources/audit/ AuditLogResource.java; service:resources/dqtests/ TestCaseRowAuthorization.java, TestCaseResource.java; service:resources/events/ ChangeEventVisibility.java; service:resources/feeds/ AnnouncementVisibility.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/governance/ ChangeRequestResource.java; service:resources/ontology/ OntologyPackResource.java, OntologyResourceAccess.java; service:resources/query/ QueryCostResource.java; service:resources/search/ VectorSearchResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/tasks/ TaskAboutVisibility.java, TaskResource.java; service:resources/teams/ TeamResource.java; service:search/ EntityRelationshipPermissionFilter.java; service:search/lineage/ SearchLineagePermissionFilter.java; service:search/security/ ContextMemorySearchEvidence.java; service:security/ ColumnFieldAccess.java
- 이 파일이 씀 (17): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java; service:security/ AuthRequest.java, AuthorizationException.java, AuthorizationLogic.java, Authorizer.java, ChangeActor.java, DefaultAuthorizer.java; service:security/policyevaluator/ BulkFieldHydrator.java, OperationContext.java, ResourceContext.java, ResourceContextInterface.java, RowDecisionGate.java, SubjectCache.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, include.json
