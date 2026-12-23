# openmetadata-service/src/main/java/org/openmetadata/service/security

인증과 인가의 핵심 모듈. JwtFilter 가 토큰을 검증하고 DefaultAuthorizer 가 권한을 판정하며 AuthenticationCodeFlowHandler 와 Auth 서블릿이 OIDC 로그인, 로그아웃, 갱신을 처리한다.

## ActivePersonaContext.java
- 이 파일을 씀 (5): service:security/ CatalogOpenIdAuthorizationRequestFilter.java, DefaultAuthorizer.java, JwtFilter.java, NoopFilter.java; service:util/ PerRequestContextCleaner.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## AuthCallbackServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (3): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java, AuthenticationCodeFlowHandler.java

## AuthLoginServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java

## AuthLogoutServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java

## AuthRefreshServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java

## AuthRequest.java
- 이 파일을 씀 (19): service:jdbi3/ FeedRepository.java, TaskRepository.java; service:resources/ EntityResource.java, EntityTimeSeriesResource.java; service:resources/automations/ WorkflowResource.java; service:resources/context/ ContextMemoryResource.java; service:resources/dqtests/ TestCaseDimensionResultResource.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java, TestSuiteResource.java; service:resources/events/ NotificationTemplateResource.java; service:resources/feeds/ FeedResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/knowledge/ KnowledgePageResource.java; service:resources/query/ QueryResource.java; service:security/ Authorizer.java, DefaultAuthorizer.java, NoopAuthorizer.java
- 이 파일이 씀 (2): service:security/policyevaluator/ OperationContext.java, ResourceContextInterface.java

## AuthServeletHandler.java
- 이 파일을 씀 (16): service:/ OpenMetadataApplication.java; service:security/ AuthCallbackServlet.java, AuthLoginServlet.java, AuthLogoutServlet.java, AuthRefreshServlet.java, AuthServeletHandlerFactory.java, AuthServeletHandlerRegistry.java, AuthenticationCodeFlowHandler.java, NoopAuthServeletHandler.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java; service:security/saml/ SamlAssertionConsumerServlet.java, SamlLoginServlet.java, SamlLogoutServlet.java, SamlTokenRefreshServlet.java

## AuthServeletHandlerFactory.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:security/ AuthenticationCodeFlowHandler.java
- 이 파일이 씀 (10): service:/ OpenMetadataApplicationConfig.java; service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java, AuthenticationCodeFlowHandler.java, NoopAuthServeletHandler.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java, SecurityConfigurationManager.java; service:security/session/ SessionService.java
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json

## AuthServeletHandlerRegistry.java
- 이 파일을 씀 (14): service:/ OpenMetadataApplication.java; service:jdbi3/ UserRepository.java; service:resources/teams/ UserResource.java; service:security/ AuthCallbackServlet.java, AuthLoginServlet.java, AuthLogoutServlet.java, AuthRefreshServlet.java, AuthServeletHandlerFactory.java, JwtFilter.java; service:security/auth/ SamlAuthServletHandler.java; service:security/saml/ SamlAssertionConsumerServlet.java, SamlLoginServlet.java, SamlLogoutServlet.java, SamlTokenRefreshServlet.java
- 이 파일이 씀 (3): service:security/ AuthServeletHandler.java, NoopAuthServeletHandler.java; service:security/session/ SessionService.java

## AuthenticationCodeFlowHandler.java
- 이 파일을 씀 (5): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ McpCallbackServlet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; service:jdbi3/ SystemRepository.java; service:security/ AuthCallbackServlet.java, AuthServeletHandlerFactory.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:audit/ AuditLogRepository.java; service:auth/ JwtResponse.java; service:exception/ AuthenticationException.java, EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, UserRepository.java; service:security/ AuthServeletHandler.java, AuthServeletHandlerFactory.java, SecurityUtil.java; service:security/auth/ SecurityConfigurationManager.java; service:security/jwt/ JWTTokenGenerator.java; service:security/policyevaluator/ SubjectCache.java; service:security/session/ SessionRefreshInProgressException.java, SessionService.java, SessionStatus.java, UserSession.java; service:util/ TokenUtil.java, UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (10): schema:api/teams/ createUser.json; schema:auth/ jwtAuth.json, serviceTokenEnum.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, mcpConfiguration.json; schema:entity/teams/ role.json, user.json; schema:security/client/ oidcClientConfig.json; schema:type/ include.json

## AuthenticationException.java
- 이 파일을 씀 (10): service:exception/ CatalogGenericExceptionMapper.java; service:security/ CatalogOpenIdAuthorizationRequestFilter.java, DefaultAuthorizer.java, JwtFilter.java, MultiUrlJwkProvider.java, SecurityUtil.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java; service:security/jwt/ JWTTokenGenerator.java; service:socket/ SocketAddressFilter.java

## AuthorizationException.java
- 이 파일을 씀 (28): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ DefaultToolContext.java; service:aicontext/ AIContextBuilder.java, PersonaContextAccess.java; service:exception/ CatalogGenericExceptionMapper.java; service:jdbi3/ DataContractRepository.java, DataProductRepository.java, EntityRepository.java, FeedRepository.java, GlossaryTermRepository.java, KnowledgePageRepository.java, MetricRepository.java, TagRepository.java, TaskRepository.java, TestCaseRepository.java; service:resources/ EntityResource.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java; service:resources/drive/ ContextFileResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/services/ ServicesOverviewResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/tasks/ TaskResource.java; service:resources/teams/ UserResource.java; service:security/ DefaultAuthorizer.java, JwtFilter.java; service:security/policyevaluator/ CompiledRule.java, PolicyEvaluator.java

## AuthorizationLogic.java
- 이 파일을 씀 (16): service:jdbi3/ FeedRepository.java, TaskRepository.java; service:resources/ EntityResource.java, EntityTimeSeriesResource.java; service:resources/automations/ WorkflowResource.java; service:resources/dqtests/ TestCaseDimensionResultResource.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java, TestSuiteResource.java; service:resources/events/ NotificationTemplateResource.java; service:resources/feeds/ FeedResource.java; service:resources/glossary/ GlossaryTermResource.java; service:security/ Authorizer.java, DefaultAuthorizer.java, NoopAuthorizer.java

## Authorizer.java
- 이 파일을 씀 (164): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CreateClassificationTool.java, CreateContextMemoryTool.java, CreateDataProductTool.java, CreateDomainTool.java, CreateMetricTool.java, CreateTagTool.java, CreateTestCaseTool.java, DefaultToolContext.java, FindContextTool.java, GetAssetContextTool.java, GetCompanyContextTool.java, GetEntityTool.java, GetKnowledgeContentTool.java, GetLineageTool.java, GetPersonaContextTool.java, GetUserContextTool.java, GlossaryTermTool.java, GlossaryTool.java, LineageTool.java, McpTool.java, PatchEntityTool.java, RootCauseAnalysisTool.java, SearchCompanyContextTool.java, SearchMetadataTool.java, SemanticSearchTool.java, TestDefinitionsTool.java; service:/ OpenMetadataApplication.java; service:aicontext/ AIContextBuilder.java, AIContextFinderAccess.java; service:apps/ McpServerProvider.java; service:context/ ContextEntityPromptService.java, DefaultContextEntityPromptLoader.java; service:jdbi3/ ColumnRepository.java, FeedRepository.java, SystemRepository.java, TableRepository.java, TaskRepository.java; service:lineage/ LineageHydrator.java; service:resources/ ChangeSummaryResource.java, CollectionRegistry.java, EntityResource.java, EntityTimeSeriesResource.java; service:resources/activity/ ActivityResource.java; service:resources/ai/ AIApplicationResource.java, AIContextResource.java, AIFrameworkControlResource.java, AIGovernanceFrameworkResource.java, AIGovernancePolicyResource.java, AIGovernanceResource.java, AIGovernanceWorkflowService.java, AgentExecutionResource.java, AuditReportResource.java, LLMModelResource.java, McpExecutionResource.java, McpServerResource.java, PromptTemplateResource.java; service:resources/analytics/ ReportDataResource.java, WebAnalyticEventResource.java; service:resources/apis/ APICollectionResource.java, APIEndpointResource.java; service:resources/apps/ AppMarketPlaceResource.java, AppResource.java; service:resources/attachments/ AttachmentResource.java; service:resources/audit/ AuditLogResource.java; service:resources/automations/ WorkflowResource.java; service:resources/bots/ BotResource.java; service:resources/charts/ ChartResource.java; service:resources/columns/ ColumnResource.java; service:resources/context/ ContextMemoryResource.java; service:resources/dashboards/ DashboardResource.java; service:resources/data/ DataContractResource.java; service:resources/databases/ DatabaseResource.java, DatabaseSchemaResource.java, StoredProcedureResource.java, TableResource.java; service:resources/datainsight/ DataInsightChartResource.java; service:resources/datainsight/system/ DataInsightSystemChartResource.java; service:resources/datamodels/ DashboardDataModelResource.java; service:resources/docstore/ DocStoreMapper.java, DocStoreResource.java; service:resources/domains/ DataProductResource.java, DomainResource.java; service:resources/dqtests/ TestCaseDimensionResultResource.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java, TestDefinitionResource.java, TestSuiteResource.java; service:resources/drive/ ContextFileResource.java, FolderResource.java; service:resources/drives/ DirectoryResource.java, FileResource.java, SpreadsheetResource.java, WorksheetResource.java; service:resources/entityProfiles/ EntityProfileResource.java; service:resources/events/ EventResource.java, NotificationTemplateResource.java; service:resources/events/subscription/ EventSubscriptionResource.java; service:resources/feeds/ AnnouncementResource.java, FeedResource.java, TaskFormSchemaResource.java; service:resources/glossary/ GlossaryResource.java, GlossaryTermResource.java; service:resources/governance/ IntakeFormResource.java, WorkflowDefinitionResource.java, WorkflowInstanceResource.java, WorkflowInstanceStateResource.java; service:resources/knowledge/ KnowledgePageResource.java; service:resources/kpi/ KpiResource.java; service:resources/learning/ LearningResourceResource.java; service:resources/lineage/ LineageResource.java, OpenLineageResource.java; service:resources/mcp/ McpUsageResource.java; service:resources/metrics/ MetricResource.java; service:resources/mlmodels/ MlModelResource.java; service:resources/permissions/ PermissionsResource.java; service:resources/pipelines/ PipelineResource.java; service:resources/policies/ PolicyResource.java; service:resources/query/ QueryCostResource.java, QueryResource.java; service:resources/rdf/ RdfResource.java, RdfSqlResource.java; service:resources/reports/ ReportResource.java; service:resources/scim/ ScimResource.java; service:resources/search/ SearchReindexResource.java, SearchResource.java, VectorSearchResource.java; service:resources/searchindex/ SearchIndexResource.java; service:resources/services/ ServiceEntityResource.java, ServicesOverviewResource.java; service:resources/services/apiservices/ APIServiceResource.java; service:resources/services/connections/ TestConnectionDefinitionResource.java; service:resources/services/dashboard/ DashboardServiceResource.java; service:resources/services/database/ DatabaseServiceResource.java; service:resources/services/drive/ DriveServiceResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/services/llm/ LLMServiceResource.java; service:resources/services/mcp/ McpServiceResource.java; service:resources/services/messaging/ MessagingServiceResource.java; service:resources/services/metadata/ MetadataServiceResource.java; service:resources/services/mlmodel/ MlModelServiceResource.java; service:resources/services/pipeline/ PipelineServiceResource.java; service:resources/services/searchIndexes/ SearchServiceResource.java; service:resources/services/security/ SecurityServiceResource.java; service:resources/services/storage/ StorageServiceResource.java; service:resources/storages/ ContainerResource.java; service:resources/system/ DiagnosticsResource.java, SystemResource.java; service:resources/tags/ ClassificationResource.java, TagResource.java; service:resources/tasks/ TaskResource.java; service:resources/teams/ PersonaResource.java, RoleResource.java, TeamResource.java, UserResource.java; service:resources/testsupport/ TestSupportSearchResource.java; service:resources/topics/ TopicResource.java; service:resources/types/ TypeResource.java; service:resources/usage/ UsageResource.java; service:security/ DefaultAuthorizer.java, NoopAuthorizer.java; service:security/mask/ PIIMasker.java
- 이 파일이 씀 (5): service:/ OpenMetadataApplicationConfig.java; service:security/ AuthRequest.java, AuthorizationLogic.java; service:security/policyevaluator/ OperationContext.java, ResourceContextInterface.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourcePermission.json; schema:type/ entityReference.json

## CatalogOpenIdAuthorizationRequestFilter.java
- 이 파일을 씀 (1): service:security/ SecurityUtil.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ ActivePersonaContext.java, AuthenticationException.java, CatalogPrincipal.java, JwtFilter.java; service:security/auth/ CatalogSecurityContext.java
- 쓰는 스키마 (2): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json

## CatalogPrincipal.java
- 이 파일을 씀 (4): service:resources/teams/ UserResource.java; service:security/ CatalogOpenIdAuthorizationRequestFilter.java, JwtFilter.java, NoopFilter.java

## ContainerRequestFilterManager.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:security/ DelegatingContainerRequestFilter.java

## CspNonceHandler.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java; service:exception/ OMErrorPageHandler.java; service:resources/system/ IndexResource.java; service:socket/ OpenMetadataAssetServlet.java
- 이 파일이 씀 (1): service:config/web/ CspHeaderFactory.java

## DefaultAuthorizer.java
- 이 파일을 씀 (25): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ FindContextTool.java, GetUserContextTool.java, SearchCompanyContextTool.java, SearchMetadataTool.java; service:aicontext/ AIContextBuilder.java, PersonaContextAccess.java; service:jdbi3/ EntityRepository.java; service:resources/ EntityResource.java; service:resources/activity/ ActivityResource.java; service:resources/ai/ AIContextResource.java; service:resources/apps/ AppResource.java; service:resources/audit/ AuditLogResource.java; service:resources/context/ ContextMemoryVisibility.java; service:resources/csv/ CsvAsyncJobResource.java, CsvDocumentationResource.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java, TestSuiteResource.java; service:resources/entityProfiles/ EntityProfileResource.java; service:resources/feeds/ FeedResource.java; service:resources/glossary/ GlossaryResource.java; service:resources/lineage/ LineageResource.java; service:resources/search/ SearchResource.java, VectorSearchResource.java; service:resources/tasks/ TaskResource.java; service:util/ EntityUtil.java
- 이 파일이 씀 (22): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:exception/ CatalogExceptionMessage.java; service:jdbi3/ EntityRepository.java; service:monitoring/ RequestLatencyContext.java; service:security/ ActivePersonaContext.java, AuthRequest.java, AuthenticationException.java, AuthorizationException.java, AuthorizationLogic.java, Authorizer.java, ImpersonationContext.java, SecurityUtil.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, PolicyEvaluator.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (5): schema:entity/policies/accessControl/ resourceDescriptor.json, resourcePermission.json; schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## DelegatingContainerRequestFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:security/ ContainerRequestFilterManager.java

## ImpersonationCleanupFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:util/ PerRequestContextCleaner.java

## ImpersonationContext.java
- 이 파일을 씀 (16): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateClassificationTool.java, CreateContextMemoryTool.java, CreateDataProductTool.java, CreateDomainTool.java, CreateMetricTool.java, CreateTagTool.java, CreateTestCaseTool.java, GlossaryTermTool.java, GlossaryTool.java, PatchEntityTool.java; service:resources/ EntityResource.java; service:resources/drive/ ContextFileResource.java; service:security/ DefaultAuthorizer.java, JwtFilter.java; service:util/ PerRequestContextCleaner.java

## JwtFilter.java
- 이 파일을 씀 (13): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ AuthEnrichedMcpContextExtractor.java, McpServer.java, McpUtils.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts/ DefaultPromptsContext.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java; service:events/ EventFilter.java; service:jdbi3/ SystemRepository.java; service:resources/system/ SystemResource.java; service:security/ CatalogOpenIdAuthorizationRequestFilter.java, NoopFilter.java, SecurityUtil.java; service:security/auth/ TestLoginService.java; service:socket/ SocketAddressFilter.java
- 이 파일이 씀 (19): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:monitoring/ RequestLatencyContext.java; service:security/ ActivePersonaContext.java, AuthServeletHandlerRegistry.java, AuthenticationException.java, AuthorizationException.java, CatalogPrincipal.java, ImpersonationContext.java, MultiUrlJwkProvider.java, SecurityUtil.java; service:security/auth/ BotTokenCache.java, CatalogSecurityContext.java, UserTokenCache.java; service:security/jwt/ JWTTokenGenerator.java; service:security/saml/ JwtTokenCacheManager.java; service:security/session/ SessionService.java, SessionStatus.java, UserSession.java
- 쓰는 스키마 (7): schema:auth/ logoutRequest.json, serviceTokenEnum.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/teams/ user.json; schema:type/ include.json

## LocalJwkProvider.java
- 이 파일을 씀 (1): service:security/ MultiUrlJwkProvider.java
- 이 파일이 씀 (1): service:security/jwt/ JWTTokenGenerator.java

## MultiUrlJwkProvider.java
- 이 파일을 씀 (1): service:security/ JwtFilter.java
- 이 파일이 씀 (3): service:exception/ UnhandledServerException.java; service:security/ AuthenticationException.java, LocalJwkProvider.java

## NoopAuthServeletHandler.java
- 이 파일을 씀 (2): service:security/ AuthServeletHandlerFactory.java, AuthServeletHandlerRegistry.java
- 이 파일이 씀 (1): service:security/ AuthServeletHandler.java

## NoopAuthorizer.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (13): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ UserRepository.java, EntityRepository.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java, PolicyEvaluator.java, ResourceContextInterface.java; service:util/ RestUtil.java, UserUtil.java
- 쓰는 스키마 (5): schema:api/teams/ createUser.json; schema:entity/policies/accessControl/ resourcePermission.json; schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## NoopFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (4): service:security/ ActivePersonaContext.java, CatalogPrincipal.java, JwtFilter.java; service:security/auth/ CatalogSecurityContext.java
- 쓰는 스키마 (2): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json

## Permissions.java
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourceDescriptor.json

## SecurityUtil.java
- 이 파일을 씀 (17): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ McpCallbackServlet.java; service:jdbi3/ SystemRepository.java, UserRepository.java; service:notifications/recipients/context/ WebhookRecipient.java; service:resources/bots/ BotResource.java; service:resources/system/ SystemResource.java; service:security/ AuthenticationCodeFlowHandler.java, DefaultAuthorizer.java, JwtFilter.java; service:security/auth/ BasicAuthServletHandler.java, BasicAuthenticator.java, LdapAuthServletHandler.java, LdapAuthenticator.java, SamlAuthServletHandler.java, TestLoginService.java; service:socket/ SocketAddressFilter.java; service:util/ SubscriptionUtil.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ OpenMetadataApplicationConfig.java; service:exception/ EntityNotFoundException.java; service:resources/settings/ SettingsCache.java; service:security/ AuthenticationException.java, CatalogOpenIdAuthorizationRequestFilter.java, JwtFilter.java; service:security/auth/ CatalogSecurityContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java
- 쓰는 스키마 (2): schema:configuration/ loginConfiguration.json; schema:settings/ settings.json
