# openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator

정책 평가 모듈. PolicyEvaluator, CompiledRule, RuleEvaluator 가 SpEL 조건으로 권한을 판단하고 SubjectContext 와 ResourceContext 가 대상 정보를 주며 PermissionDebugService 가 디버그 정보를 만든다.

## AgentExecutionContext.java
- 이 파일을 씀 (1): service:resources/ai/ AgentExecutionResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:security/policyevaluator/ ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, tagLabel.json

## BulkFieldHydrator.java
- 이 파일을 씀 (2): service:resources/ EntityResource.java; service:security/policyevaluator/ ResourceContext.java

## CompiledRule.java
- 이 파일을 씀 (8): service:events/subscription/ AlertUtil.java; service:jdbi3/ PolicyRepository.java; service:resources/policies/ PolicyResource.java; service:search/security/ RBACConditionEvaluator.java; service:security/policyevaluator/ PermissionDebugService.java, PolicyEvaluator.java, SubjectCache.java, SubjectContext.java
- 이 파일이 씀 (8): service:/ Entity.java; service:exception/ CatalogExceptionMessage.java; service:security/ AuthorizationException.java; service:security/policyevaluator/ ExpressionValidator.java, OperationContext.java, ResourceContextInterface.java, RuleEvaluator.java, SubjectContext.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json, resourcePermission.json, rule.json

## CreateResourceContext.java
- 이 파일을 씀 (14): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateClassificationTool.java, CreateContextMemoryTool.java, CreateDataProductTool.java, CreateDomainTool.java, CreateMetricTool.java, CreateTagTool.java, CreateTestCaseTool.java, GlossaryTermTool.java, GlossaryTool.java; service:resources/ EntityResource.java; service:resources/dqtests/ TestCaseResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ RuleEvaluator.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java; service:resources/tags/ TagLabelUtil.java; service:security/policyevaluator/ ResourceContextInterface.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (5): schema:entity/classification/ tag.json; schema:entity/data/ glossaryTerm.json; schema:entity/teams/ team.json; schema:type/ entityReference.json, tagLabel.json

## DomainAccessFilter.java
- 이 파일을 씀 (3): service:csv/ BulkImportVersioning.java; service:jdbi3/ TestCaseRepository.java; service:search/lineage/ LineageDomainFilter.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## ExpressionValidator.java
- 이 파일을 씀 (1): service:security/policyevaluator/ CompiledRule.java
- 이 파일이 씀 (2): service:security/policyevaluator/ RuleEvaluator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ Function.java

## McpExecutionContext.java
- 이 파일을 씀 (1): service:resources/ai/ McpExecutionResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:security/policyevaluator/ ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, tagLabel.json

## OperationContext.java
- 이 파일을 씀 (108): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CreateClassificationTool.java, CreateContextMemoryTool.java, CreateDataProductTool.java, CreateDomainTool.java, CreateMetricTool.java, CreateTagTool.java, CreateTestCaseTool.java, GetAssetContextTool.java, GetCompanyContextTool.java, GetEntityTool.java, GetKnowledgeContentTool.java, GetLineageTool.java, GlossaryTermTool.java, GlossaryTool.java, LineageTool.java, PatchEntityTool.java, RootCauseAnalysisTool.java, SearchCompanyContextTool.java, TestDefinitionsTool.java; service:aicontext/ AIContextBuilder.java, AIContextFinderAccess.java; service:context/ DefaultContextEntityPromptLoader.java; service:jdbi3/ ColumnRepository.java, FeedRepository.java, PolicyRepository.java, TaskRepository.java; service:limits/ AppLimits.java, DefaultLimits.java, Limits.java; service:resources/ ChangeSummaryResource.java, EntityResource.java, EntityTimeSeriesResource.java; service:resources/ai/ AIGovernanceWorkflowService.java, AgentExecutionResource.java, McpExecutionResource.java; service:resources/analytics/ ReportDataResource.java, WebAnalyticEventResource.java; service:resources/apps/ AppResource.java; service:resources/attachments/ AttachmentResource.java; service:resources/audit/ AuditLogResource.java; service:resources/automations/ WorkflowResource.java; service:resources/context/ ContextMemoryResource.java; service:resources/data/ DataContractResource.java; service:resources/databases/ DatabaseResource.java, DatabaseSchemaResource.java, TableResource.java; service:resources/datainsight/ DataInsightChartResource.java; service:resources/datamodels/ DashboardDataModelResource.java; service:resources/domains/ DataProductResource.java, DomainResource.java; service:resources/dqtests/ TestCaseDimensionResultResource.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java, TestSuiteResource.java; service:resources/drive/ ContextFileResource.java; service:resources/drives/ FileResource.java; service:resources/entityProfiles/ EntityProfileResource.java; service:resources/events/ NotificationTemplateResource.java; service:resources/events/subscription/ EventSubscriptionResource.java; service:resources/feeds/ FeedResource.java; service:resources/glossary/ GlossaryResource.java, GlossaryTermResource.java; service:resources/governance/ WorkflowDefinitionResource.java, WorkflowInstanceResource.java, WorkflowInstanceStateResource.java; service:resources/knowledge/ KnowledgePageResource.java; service:resources/lineage/ LineageResource.java, OpenLineageResource.java; service:resources/permissions/ PermissionsResource.java; service:resources/pipelines/ PipelineResource.java; service:resources/policies/ PolicyResource.java; service:resources/query/ QueryCostResource.java, QueryResource.java; service:resources/scim/ ScimResource.java; service:resources/searchindex/ SearchIndexResource.java; service:resources/services/ ServicesOverviewResource.java; service:resources/services/apiservices/ APIServiceResource.java; service:resources/services/dashboard/ DashboardServiceResource.java; service:resources/services/database/ DatabaseServiceResource.java; service:resources/services/drive/ DriveServiceResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/services/llm/ LLMServiceResource.java; service:resources/services/mcp/ McpServiceResource.java; service:resources/services/messaging/ MessagingServiceResource.java; service:resources/services/metadata/ MetadataServiceResource.java; service:resources/services/mlmodel/ MlModelServiceResource.java; service:resources/services/pipeline/ PipelineServiceResource.java; service:resources/services/searchIndexes/ SearchServiceResource.java; service:resources/services/security/ SecurityServiceResource.java; service:resources/services/storage/ StorageServiceResource.java; service:resources/storages/ ContainerResource.java; service:resources/system/ SystemResource.java; service:resources/tags/ TagResource.java; service:resources/tasks/ TaskResource.java; service:resources/teams/ TeamResource.java, UserResource.java; service:resources/topics/ TopicResource.java; service:resources/types/ TypeResource.java; service:resources/usage/ UsageResource.java; service:security/ AuthRequest.java, Authorizer.java, DefaultAuthorizer.java, NoopAuthorizer.java; service:security/policyevaluator/ CompiledRule.java, PermissionDebugService.java, PolicyEvaluator.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ ResourceRegistry.java; service:security/policyevaluator/ ResourceContextInterface.java; service:util/ JsonPatchUtils.java
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourceDescriptor.json

## PermissionDebugInfo.java
- 이 파일을 씀 (2): service:resources/permissions/ PermissionsResource.java; service:security/policyevaluator/ PermissionDebugService.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## PermissionDebugService.java
- 이 파일을 씀 (1): service:resources/permissions/ PermissionsResource.java
- 이 파일이 씀 (14): service:/ Entity.java; service:jdbi3/ EntityRepository.java, PolicyRepository.java, RoleRepository.java, TeamRepository.java, UserRepository.java; service:security/policyevaluator/ CompiledRule.java, OperationContext.java, PermissionDebugInfo.java, PermissionEvaluationDebugInfo.java, ResourceContext.java, RuleEvaluator.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (7): schema:entity/policies/ policy.json; schema:entity/policies/accessControl/ resourceDescriptor.json, rule.json; schema:entity/teams/ role.json, team.json, user.json; schema:type/ entityReference.json

## PermissionEvaluationDebugInfo.java
- 이 파일을 씀 (2): service:resources/permissions/ PermissionsResource.java; service:security/policyevaluator/ PermissionDebugService.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json

## PolicyConditionUpdater.java
- 이 파일을 씀 (7): service:jdbi3/ ClassificationRepository.java, ContainerRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, RoleRepository.java, TagRepository.java, TeamRepository.java
- 이 파일이 씀 (8): service:/ Entity.java; service:jdbi3/ EntityDAO.java, EntityRepository.java, ListFilter.java; service:security/policyevaluator/ SubjectCache.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (3): schema:entity/policies/ policy.json; schema:entity/policies/accessControl/ rule.json; schema:type/ include.json

## PolicyEvaluator.java
- 이 파일을 씀 (4): service:jdbi3/ EntityRepository.java; service:resources/permissions/ PermissionsResource.java; service:security/ DefaultAuthorizer.java, NoopAuthorizer.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ ResourceRegistry.java; service:exception/ CatalogExceptionMessage.java; service:security/ AuthorizationException.java; service:security/policyevaluator/ CompiledRule.java, OperationContext.java, ResourceContextInterface.java, SubjectContext.java
- 쓰는 스키마 (5): schema:entity/policies/ policy.json; schema:entity/policies/accessControl/ resourceDescriptor.json, resourcePermission.json, rule.json; schema:type/ entityReference.json

## PostResourceContext.java
- 이 파일을 씀 (1): service:resources/feeds/ FeedResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:security/policyevaluator/ ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:type/ entityReference.json, include.json, tagLabel.json

## ReportDataContext.java
- 이 파일을 씀 (3): service:resources/analytics/ ReportDataResource.java; service:resources/governance/ WorkflowInstanceResource.java, WorkflowInstanceStateResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:security/policyevaluator/ ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, tagLabel.json

## ResourceContext.java
- 이 파일을 씀 (54): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, GetAssetContextTool.java, GetCompanyContextTool.java, GetEntityTool.java, GetKnowledgeContentTool.java, GetLineageTool.java, LineageTool.java, PatchEntityTool.java, RootCauseAnalysisTool.java, SearchCompanyContextTool.java, TestDefinitionsTool.java; service:aicontext/ AIContextBuilder.java, AIContextFinderAccess.java; service:context/ DefaultContextEntityPromptLoader.java; service:jdbi3/ ColumnRepository.java, FeedRepository.java, ListFilter.java, TaskRepository.java; service:lineage/ LineageHydrator.java; service:resources/ ChangeSummaryResource.java, EntityResource.java; service:resources/ai/ AIGovernanceWorkflowService.java; service:resources/attachments/ AttachmentResource.java; service:resources/audit/ AuditLogResource.java; service:resources/automations/ WorkflowResource.java; service:resources/data/ DataContractResource.java; service:resources/databases/ TableResource.java; service:resources/dqtests/ TestCaseResource.java, TestCaseResultResource.java, TestSuiteResource.java; service:resources/drives/ FileResource.java; service:resources/entityProfiles/ EntityProfileResource.java; service:resources/events/ NotificationTemplateResource.java; service:resources/feeds/ FeedResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/governance/ WorkflowDefinitionResource.java; service:resources/lineage/ LineageResource.java, OpenLineageResource.java; service:resources/permissions/ PermissionsResource.java; service:resources/query/ QueryCostResource.java, QueryResource.java; service:resources/searchindex/ SearchIndexResource.java; service:resources/services/ ServicesOverviewResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/storages/ ContainerResource.java; service:resources/system/ SystemResource.java; service:resources/tasks/ TaskResource.java; service:resources/teams/ UserResource.java; service:resources/topics/ TopicResource.java; service:resources/types/ TypeResource.java; service:resources/usage/ UsageResource.java; service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ PermissionDebugService.java; service:util/ EntityUtil.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java; service:security/policyevaluator/ BulkFieldHydrator.java, ResourceContextInterface.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (5): schema:entity/classification/ tag.json; schema:entity/data/ glossaryTerm.json; schema:type/ entityReference.json, include.json, tagLabel.json

## ResourceContextInterface.java
- 이 파일을 씀 (48): service:jdbi3/ ColumnRepository.java, TaskRepository.java; service:limits/ AppLimits.java, DefaultLimits.java, Limits.java; service:resources/ EntityResource.java, EntityTimeSeriesResource.java; service:resources/ai/ AIGovernanceWorkflowService.java, AgentExecutionResource.java, McpExecutionResource.java; service:resources/analytics/ ReportDataResource.java; service:resources/attachments/ AttachmentResource.java; service:resources/audit/ AuditLogResource.java; service:resources/dqtests/ TestCaseDimensionResultResource.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java, TestSuiteResource.java; service:resources/drive/ ContextFileResource.java; service:resources/events/ NotificationTemplateResource.java; service:resources/feeds/ FeedResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/governance/ WorkflowInstanceResource.java, WorkflowInstanceStateResource.java; service:resources/lineage/ LineageResource.java; service:resources/permissions/ PermissionsResource.java; service:resources/query/ QueryCostResource.java; service:resources/scim/ ScimResource.java; service:resources/tags/ TagResource.java; service:resources/tasks/ TaskResource.java; service:security/ AuthRequest.java, Authorizer.java, DefaultAuthorizer.java, NoopAuthorizer.java; service:security/policyevaluator/ AgentExecutionContext.java, CompiledRule.java, CreateResourceContext.java, McpExecutionContext.java, OperationContext.java, PolicyEvaluator.java, PostResourceContext.java, ReportDataContext.java, ResourceContext.java, RuleEvaluator.java, TaskResourceContext.java, TestCaseResourceContext.java, ThreadResourceContext.java; service:util/ JsonPatchUtils.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, tagLabel.json

## RuleEvaluator.java
- 이 파일을 씀 (4): service:resources/policies/ PolicyResource.java; service:security/policyevaluator/ CompiledRule.java, ExpressionValidator.java, PermissionDebugService.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:security/policyevaluator/ CreateResourceContext.java, ResourceContextInterface.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, Function.java
- 쓰는 스키마 (6): schema:entity/tasks/ task.json; schema:entity/teams/ user.json; schema:type/ assetCertification.json, entityReference.json, include.json, tagLabel.json

## SubjectCache.java
- 이 파일을 씀 (12): service:/ OpenMetadataApplication.java; service:jdbi3/ PersonaRepository.java, PolicyRepository.java, RoleRepository.java, TeamRepository.java, UserRepository.java; service:security/ AuthenticationCodeFlowHandler.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java; service:security/policyevaluator/ PolicyConditionUpdater.java, SubjectContext.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:cache/ Invalidatable.java; service:security/policyevaluator/ CompiledRule.java, SubjectContext.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (7): schema:entity/policies/ policy.json; schema:entity/policies/accessControl/ rule.json; schema:entity/teams/ role.json, team.json, user.json; schema:type/ entityReference.json, include.json

## SubjectContext.java
- 이 파일을 씀 (61): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ FindContextTool.java, GetUserContextTool.java, SearchMetadataTool.java, UserContextSearch.java; service:aicontext/ AIContextBuilder.java, AIContextFinder.java, PersonaContextAccess.java; service:csv/ BulkImportVersioning.java, CsvImportExportJobHandler.java; service:events/lifecycle/ EntityLifecycleEventDispatcher.java, EntityLifecycleEventHandler.java; service:events/lifecycle/handlers/ DomainSyncHandler.java, SearchIndexHandler.java; service:jdbi3/ EntityRepository.java, EntityTimeSeriesRepository.java, LineageRepository.java, TeamRepository.java, TestCaseRepository.java, TestSuiteRepository.java, UserRepository.java; service:resources/ EntityResource.java; service:resources/activity/ ActivityResource.java; service:resources/ai/ AIContextResource.java; service:resources/apps/ AppResource.java; service:resources/audit/ AuditLogResource.java; service:resources/context/ ContextMemoryVisibility.java; service:resources/csv/ CsvAsyncJobResource.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java, TestSuiteResource.java; service:resources/entityProfiles/ EntityProfileResource.java; service:resources/feeds/ FeedResource.java; service:resources/search/ SearchResource.java, VectorSearchResource.java; service:resources/tasks/ TaskResource.java; service:search/ AggregationManagementClient.java, SearchManagementClient.java, SearchRepository.java, SearchResultCsvExporter.java, SearchUtils.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchClient.java, ElasticSearchSearchManager.java; service:search/lineage/ LineageDomainFilter.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchClient.java, OpenSearchSearchManager.java; service:search/security/ ContextMemorySearchVisibility.java, RBACConditionEvaluator.java; service:search/vector/ ElasticSearchVectorService.java, OpenSearchVectorService.java, VectorEmbeddingHandler.java, VectorIndexService.java, VectorSearchQueryBuilder.java; service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ CompiledRule.java, DomainAccessFilter.java, PermissionDebugService.java, PolicyEvaluator.java, RuleEvaluator.java, SubjectCache.java; service:util/ EntityUtil.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:security/policyevaluator/ CompiledRule.java, SubjectCache.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (7): schema:entity/policies/ policy.json; schema:entity/policies/accessControl/ rule.json; schema:entity/teams/ role.json, team.json, user.json; schema:type/ entityReference.json, include.json

## TaskResourceContext.java
- 이 파일을 씀 (3): service:jdbi3/ TaskRepository.java; service:resources/permissions/ PermissionsResource.java; service:resources/tasks/ TaskResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:security/policyevaluator/ ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:entity/tasks/ task.json; schema:type/ entityReference.json, tagLabel.json

## TestCaseResourceContext.java
- 이 파일을 씀 (5): service:jdbi3/ TaskRepository.java; service:resources/dqtests/ TestCaseDimensionResultResource.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java
- 이 파일이 씀 (8): service:/ Entity.java; service:jdbi3/ EntityRepository.java, TestCaseRepository.java, TestSuiteRepository.java; service:resources/feeds/ MessageParser.java; service:security/policyevaluator/ ResourceContextInterface.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:tests/ testCase.json; schema:type/ entityReference.json, include.json, tagLabel.json

## ThreadResourceContext.java
- 이 파일을 씀 (1): service:resources/feeds/ FeedResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:security/policyevaluator/ ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:type/ entityReference.json, include.json, tagLabel.json
