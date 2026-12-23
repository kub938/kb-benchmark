# openmetadata-service/src/main/java/org/openmetadata/service/resources/feeds

피드와 태스크 REST API. FeedResource 가 스레드·게시글·태스크 해결을 처리하고 AnnouncementResource, TaskFormSchemaResource 를 두며 MessageParser 가 엔티티 링크를 파싱한다.

## AnnouncementResource.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ AnnouncementRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:security/ Authorizer.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (6): schema:api/data/ restoreEntity.json; schema:api/feed/ createAnnouncement.json; schema:entity/feed/ announcement.json; schema:type/ entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ announcementsAPI.ts

## FeedMapper.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/impl/ CreateRecognizerFeedbackApprovalTaskImpl.java; service:resources/feeds/ FeedResource.java
- 이 파일이 씀 (1): service:/ Entity.java
- 쓰는 스키마 (3): schema:api/feed/ createThread.json; schema:entity/feed/ thread.json; schema:type/ entityReference.json

## FeedResource.java
- 이 파일을 씀 (1): service:jdbi3/ FeedRepository.java
- 이 파일이 씀 (25): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:jdbi3/ FeedFilter.java, FeedRepository.java, RoleRepository.java; service:resources/ Collection.java; service:resources/feeds/ FeedMapper.java, MessageParser.java, PostMapper.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, PostResourceContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java, ThreadResourceContext.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (10): schema:api/feed/ closeTask.json, createPost.json, createThread.json, resolveTask.json, threadCount.json; schema:entity/feed/ thread.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEventType.json, entityReference.json, tagLabel.json
- API (1): ui:rest/ feedsAPI.ts

## FeedUtil.java
- 이 파일을 씀 (3): service:jdbi3/ FeedRepository.java, TeamRepository.java, UserRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ TaskRepository.java, EntityRepository.java; service:util/ EntityUtil.java
- 쓰는 스키마 (5): schema:entity/feed/ thread.json; schema:entity/tasks/ task.json; schema:type/ entityReference.json, entityRelationship.json, include.json

## MessageParser.java
- 이 파일을 씀 (83): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateTestCaseTool.java; service:/ Entity.java; service:events/subscription/ AlertsRuleEvaluator.java; service:exception/ CatalogExceptionMessage.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/field/ DefaultFieldFormatter.java, FieldFormatter.java, TestCaseResultFormatter.java; service:formatter/util/ FormatterUtil.java; service:governance/workflows/ WorkflowEventConsumer.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateIngestionPipelineDelegate.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, DataCompletenessImpl.java, RollbackEntityImpl.java, SetEntityAttributeImpl.java, SetEntityCertificationImpl.java, SetGlossaryTermStatusImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppDelegate.java, RunAppImpl.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ AutoApproveServiceTaskImpl.java, CreateRecognizerFeedbackApprovalTaskImpl.java, SetApprovalAssigneesImpl.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java, FilterEntityImpl.java; service:jdbi3/ APIEndpointRepository.java, ActivityStreamRepository.java, AnnouncementRepository.java, AssetRepository.java, ClassificationRepository.java, CollectionDAO.java, ContainerRepository.java, DashboardDataModelRepository.java, DashboardRepository.java, DataProductRepository.java, DomainRepository.java, EntityRepository.java, FeedRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, KnowledgePageRepository.java, MlModelRepository.java, PipelineRepository.java, RecognizerFeedbackRepository.java, SearchIndexRepository.java, TableRepository.java, TagRepository.java, TaskRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestSuiteRepository.java, TopicRepository.java; service:migration/utils/V114/ MigrationUtil.java; service:migration/utils/V117/ MigrationUtil.java; service:migration/utils/v110/ MigrationUtil.java; service:migration/utils/v11212/ MigrationUtil.java; service:migration/utils/v1129/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:notifications/recipients/downstream/impl/ TestCaseLineageResolver.java, TestSuiteLineageResolver.java; service:notifications/recipients/strategy/impl/ MentionRecipientResolver.java; service:resources/attachments/ AttachmentResource.java; service:resources/dqtests/ TestCaseDimensionResultResource.java, TestCaseMapper.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultResource.java; service:resources/drive/ ContextFileUploadSupport.java; service:resources/feeds/ FeedResource.java, SuggestionMapper.java; service:resources/tasks/ TaskResource.java; service:search/indexes/ TestCaseIndex.java, TestCaseResultIndex.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ TestCaseResourceContext.java; service:util/ EntityUtil.java, FeedUtils.java, OrphanTestCaseCleanup.java, SubscriptionUtil.java, WebsocketNotificationHandler.java
- 이 파일이 씀 (3): service:/ Entity.java; service:exception/ CatalogExceptionMessage.java; service:util/ FullyQualifiedName.java

## PostMapper.java
- 이 파일을 씀 (1): service:resources/feeds/ FeedResource.java
- 쓰는 스키마 (2): schema:api/feed/ createPost.json; schema:entity/feed/ thread.json

## SuggestionMapper.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:resources/feeds/ MessageParser.java; service:resources/tags/ TagLabelUtil.java; service:util/ UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SuggestionException.java
- 쓰는 스키마 (4): schema:api/feed/ createSuggestion.json; schema:entity/feed/ suggestion.json; schema:type/ include.json, tagLabel.json

## TaskFormSchemaResource.java
- 이 파일이 씀 (9): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ ListFilter.java, TaskFormSchemaRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (4): schema:api/data/ restoreEntity.json; schema:entity/feed/ taskFormSchema.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ taskFormSchemasAPI.ts
