# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows

거버넌스 워크플로 실행 엔진. WorkflowHandler 가 Flowable 엔진을 초기화하고 WorkflowInstanceListener, WorkflowFailureListener 가 인스턴스 상태를 기록하며 WorkflowInstanceTerminator 가 종료한다.

## BatchExecutionPlan.java
- 이 파일을 씀 (9): service:governance/workflows/elements/ NodeFactory.java; service:governance/workflows/elements/nodes/automatedTask/ CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java; service:governance/workflows/flowable/ MainWorkflow.java; service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:governance/workflows/ Workflow.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/flowable/builders/ FieldExtensionBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java
- 쓰는 스키마 (3): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ edge.json, nodeSubType.json

## BoundedLockWaitCommand.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowInstanceTerminator.java

## EntityStatusWorkflows.java
- 이 파일을 씀 (4): service:jdbi3/ EntityRepository.java, WorkflowDefinitionRepository.java; service:tasks/ TaskWorkflowLifecycleResolver.java; service:util/ IntakeFormValidator.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/approval/ GovernanceApprovalRegistry.java; service:governance/workflows/ StageOwnership.java, WorkflowEventConsumer.java, WorkflowHandler.java; service:governance/workflows/elements/triggers/impl/ TriggerEntityFilter.java; service:jdbi3/ ListFilter.java, WorkflowDefinitionRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json; schema:type/ include.json

## GovernanceChannels.java
- 이 파일이 씀 (6): service:alerting/audience/ AddressDirectory.java; service:alerting/channel/ Channel.java, ChannelProvider.java, ComposedChannel.java, ConfigRules.java; service:governance/workflows/ WorkflowEventConsumer.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## IdempotentDdlDataSource.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowHandler.java
- 이 파일이 씀 (1): service:governance/workflows/ IdempotentDdlStatement.java

## IdempotentDdlStatement.java
- 이 파일을 씀 (1): service:governance/workflows/ IdempotentDdlDataSource.java

## MainWorkflowTerminationListener.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeInterface.java
- 이 파일이 씀 (3): service:/ Entity.java; service:governance/workflows/ WorkflowHandler.java; service:jdbi3/ WorkflowInstanceRepository.java

## SinkEntityTypeRule.java
- 이 파일을 씀 (3): service:governance/workflows/ WorkflowHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkProviderRegistry.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java, WorkflowTriggerInterface.java
- 쓰는 스키마 (4): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ sinkTask.json; schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json, periodicBatchEntityTrigger.json

## StageOwnership.java
- 이 파일을 씀 (2): service:governance/workflows/ EntityStatusWorkflows.java; service:jdbi3/ EntityRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## SubWorkflowFailureListener.java
- 이 파일을 씀 (3): service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java
- 이 파일이 씀 (3): service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/flowable/builders/ FlowableListenerBuilder.java

## Workflow.java
- 이 파일을 씀 (70): service:apps/bundles/autoPilot/ AutoPilotApp.java; service:governance/approval/ ChangeRequestDelivery.java, ChangeRequestRun.java; service:governance/workflows/ BatchExecutionPlan.java, SubWorkflowFailureListener.java, WorkflowEventConsumer.java, WorkflowFailureListener.java, WorkflowHandler.java, WorkflowInstanceExecutionIdSetterListener.java, WorkflowInstanceListener.java, WorkflowInstanceStageListener.java, WorkflowInstanceTerminator.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ Edge.java, NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java, CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, CollectMetadataTask.java, DataCompletenessTask.java, RejectRecognizerFeedbackTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java, SinkTask.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java, CreateIngestionPipelineDelegate.java, RunIngestionPipelineDelegate.java; service:governance/workflows/elements/nodes/automatedTask/impl/ ApplyRecognizerFeedbackImpl.java, BatchEntities.java, CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, CollectMetadataImpl.java, DataCompletenessImpl.java, RejectRecognizerFeedbackImpl.java, RollbackEntityImpl.java, SetEntityAttributeImpl.java, SetEntityCertificationImpl.java, SetGlossaryTermStatusImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppDelegate.java, RunAppTask.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, CreateTask.java, UserApprovalTask.java; service:governance/workflows/elements/nodes/userTask/impl/ AutoApproveServiceTaskImpl.java, CheckFeedbackSubmitterIsReviewerImpl.java, ExpireOnTimerImpl.java, ResolveHeldChangeImpl.java, SetApprovalAssigneesImpl.java, SetCandidateUsersImpl.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/ BaseDelegate.java, MainWorkflow.java; service:jdbi3/ TaskRepository.java, WorkflowDefinitionRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java; service:migration/utils/v11212/ MigrationUtil.java; service:migration/utils/v1131/ MigrationUtil.java; service:migration/utils/v170/ MigrationUtil.java; service:migration/utils/v190/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v201/ MigrationUtil.java; service:resources/governance/ WorkflowDefinitionResource.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (2): service:governance/workflows/flowable/ MainWorkflow.java, TriggerWorkflow.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowDefinition.json

## WorkflowEventConsumer.java
- 이 파일을 씀 (14): service:context/review/ MemoryConflictResolution.java, MemoryConflictReviewTasks.java, MemoryEvidenceHolds.java; service:governance/approval/ ApprovalDecisionService.java, ApprovalGate.java, ChangeRequestTasks.java; service:governance/workflows/ EntityStatusWorkflows.java, GovernanceChannels.java; service:governance/workflows/elements/nodes/automatedTask/impl/ SetEntityAttributeImpl.java, SetGlossaryTermStatusImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppImpl.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ TestCaseResultRepository.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (13): service:/ Entity.java; service:alerting/audience/ Recipient.java; service:alerting/channel/ Destination.java; service:events/consumer/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ RecognizerFeedbackRepository.java; service:resources/feeds/ MessageParser.java; service:util/ Registry.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/teams/ user.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, changeEventType.json, entityReference.json, include.json, recognizerFeedback.json

## WorkflowExpressionValidator.java
- 이 파일을 씀 (2): service:governance/workflows/elements/ Edge.java; service:jdbi3/ WorkflowDefinitionRepository.java

## WorkflowFailureListener.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowHandler.java
- 이 파일이 씀 (9): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:jdbi3/ WorkflowDefinitionRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, EntityRepository.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json, workflowInstance.json

## WorkflowHandler.java
- 이 파일을 씀 (47): service:/ OpenMetadataApplication.java; service:apps/bundles/autoPilot/ AutoPilotApp.java; service:governance/approval/ ChangeRequestDelivery.java, ChangeRequestTasks.java; service:governance/workflows/ EntityStatusWorkflows.java, MainWorkflowTerminationListener.java, WorkflowEventConsumer.java, WorkflowFailureListener.java, WorkflowInstanceExecutionIdSetterListener.java, WorkflowInstanceListener.java, WorkflowInstanceStageListener.java, WorkflowInstanceTerminator.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateIngestionPipelineDelegate.java, RunIngestionPipelineDelegate.java; service:governance/workflows/elements/nodes/automatedTask/impl/ ApplyRecognizerFeedbackImpl.java, CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, DataCompletenessImpl.java, RejectRecognizerFeedbackImpl.java, SetEntityAttributeImpl.java, SetEntityCertificationImpl.java, SetGlossaryTermStatusImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppDelegate.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalTaskCompletionValidator.java, AutoApproveServiceTaskImpl.java, CheckFeedbackSubmitterIsReviewerImpl.java, ResolveHeldChangeImpl.java, SetApprovalAssigneesImpl.java, SetCandidateUsersImpl.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/ BaseDelegate.java; service:jdbi3/ EntityRepository.java, SystemRepository.java, TaskRepository.java, WorkflowDefinitionRepository.java; service:migration/api/ MigrationProcessImpl.java; service:migration/utils/v11212/ MigrationUtil.java; service:migration/utils/v1131/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v201/ MigrationUtil.java; service:resources/governance/ WorkflowDefinitionResource.java; service:tasks/ TaskWorkflowHandler.java; service:util/ FlowableCleanup.java, OpenMetadataOperations.java
- 이 파일이 씀 (31): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:exception/ UnhandledServerException.java; service:governance/workflows/ IdempotentDdlDataSource.java, SinkEntityTypeRule.java, Workflow.java, WorkflowFailureListener.java, WorkflowSignalDispatcher.java, WorkflowThreadCleanupListener.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java; service:governance/workflows/flowable/sql/ SqlMapper.java, UnlockExecutionSql.java, UnlockJobSql.java; service:jdbi3/ CollectionDAO.java, DeadlockRetry.java, HikariCPDataSourceFactory.java, SystemRepository.java, TaskRepository.java, WorkflowDefinitionRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, EntityRepository.java, WorkflowDocStoreDAOs.java; service:jdbi3/locator/ ConnectionType.java; service:resources/services/ingestionpipelines/ IngestionPipelineMapper.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowTriggerInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:configuration/ workflowSettings.json; schema:entity/teams/ user.json; schema:governance/workflows/ workflowDefinition.json, workflowInstance.json; schema:type/ entityReference.json, include.json

## WorkflowIdEncoder.java

## WorkflowInstanceExecutionIdSetterListener.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeInterface.java
- 이 파일이 씀 (3): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java

## WorkflowInstanceListener.java
- 이 파일을 씀 (2): service:governance/workflows/ WorkflowStopRequests.java; service:governance/workflows/elements/ TriggerInterface.java
- 이 파일이 씀 (4): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java; service:jdbi3/ WorkflowInstanceRepository.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowInstance.json

## WorkflowInstanceStageListener.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeInterface.java
- 이 파일이 씀 (5): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ WorkflowInstanceStateRepository.java

## WorkflowInstanceTerminator.java
- 이 파일을 씀 (1): service:resources/governance/ WorkflowInstanceResource.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ WorkflowInstanceConflictException.java; service:governance/workflows/ BoundedLockWaitCommand.java, Workflow.java, WorkflowHandler.java, WorkflowTaskCloser.java; service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java; service:jdbi3/ DeadlockRetry.java, TaskRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, EntityTimeSeriesRepository.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowInstance.json

## WorkflowSignalDispatcher.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowHandler.java
- 이 파일이 씀 (1): service:jdbi3/ DeadlockRetry.java

## WorkflowStopRequests.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java
- 이 파일이 씀 (3): service:/ Entity.java; service:governance/workflows/ WorkflowInstanceListener.java; service:jdbi3/ WorkflowInstanceRepository.java

## WorkflowTaskCloser.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowInstanceTerminator.java
- 이 파일이 씀 (1): service:jdbi3/ TaskRepository.java
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## WorkflowThreadCleanupListener.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowHandler.java
- 이 파일이 씀 (1): service:util/ PerRequestContextCleaner.java

## WorkflowTriggerFieldsRegistry.java
- 이 파일을 씀 (2): service:governance/workflows/elements/triggers/ WorkflowTriggerFilters.java; service:resources/types/ TypeResource.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## WorkflowVariableHandler.java
- 이 파일을 씀 (44): service:apps/bundles/autoPilot/ AutoPilotApp.java; service:governance/approval/ ChangeRequestDelivery.java, ChangeRequestRun.java; service:governance/workflows/ SubWorkflowFailureListener.java, WorkflowEventConsumer.java, WorkflowHandler.java, WorkflowInstanceExecutionIdSetterListener.java, WorkflowInstanceStageListener.java; service:governance/workflows/elements/ Edge.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java, CreateIngestionPipelineDelegate.java, RunIngestionPipelineDelegate.java; service:governance/workflows/elements/nodes/automatedTask/impl/ ApplyRecognizerFeedbackImpl.java, BatchEntities.java, CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, CollectMetadataImpl.java, DataCompletenessImpl.java, RejectRecognizerFeedbackImpl.java, RollbackEntityImpl.java, SetEntityAttributeImpl.java, SetEntityCertificationImpl.java, SetGlossaryTermStatusImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppDelegate.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java, UserApprovalTask.java; service:governance/workflows/elements/nodes/userTask/impl/ AutoApproveServiceTaskImpl.java, CheckFeedbackSubmitterIsReviewerImpl.java, ExpireOnTimerImpl.java, ResolveHeldChangeImpl.java, SetApprovalAssigneesImpl.java, SetCandidateUsersImpl.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/ BaseDelegate.java, MainWorkflow.java; service:jdbi3/ TaskRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java; service:migration/utils/v11212/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ include.json
