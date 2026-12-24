# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows

거버넌스 워크플로(Flowable) 실행 코어. WorkflowHandler 가 엔진을 관리하고, WorkflowEventConsumer 가 변경 이벤트로 실행을 시작하며, 승인 단계와 인스턴스 기록과 종료를 맡는다.

## AIAssetApprovalWorkflow.java
- 이 파일을 씀 (16): service:governance/workflows/ RegistryReviewNotes.java, WorkflowEventConsumer.java, WorkflowHandler.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CheckEntityAttributesImpl.java, SetEntityAttributeImpl.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ AutoApproveServiceTaskImpl.java, SetApprovalAssigneesImpl.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:jdbi3/ EntityRepository.java; service:resources/ EntityResource.java; service:resources/ai/ AIGovernanceWorkflowService.java; service:resources/tasks/ TaskAboutVisibility.java, TaskResource.java; service:security/listaccess/ ListAccess.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (27): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, TaskStateConflictException.java; service:governance/approval/ ChangeRequestRun.java, ChangeRequestTasks.java, GovernanceApprovalRegistry.java; service:governance/workflows/ EntityStatusWorkflows.java, RegistryReviewNotes.java, StageOwnership.java, Workflow.java, WorkflowEventConsumer.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/triggers/ WorkflowTriggerFilters.java; service:jdbi3/ AISkillRepository.java, RegistryDefinition.java, TaskRepository.java, WorkflowInstanceRepository.java, EntityRepository.java, EntityTimeSeriesRepository.java; service:security/ AuthorizationException.java; service:security/policyevaluator/ SubjectContext.java; service:tasks/ TaskReviewVotes.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json, workflowInstance.json; schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json; schema:type/ changeEvent.json, include.json, status.json

## ApprovalStepRuntime.java
- 이 파일을 씀 (3): service:governance/workflows/elements/nodes/userTask/impl/ RecordVotedApprovalImpl.java; service:tasks/ DerivedAssigneeRefresh.java, DerivedAssignees.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:governance/approval/ ChangeRequestRun.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalAssigneeRules.java, AssigneeRule.java, SetApprovalAssigneesImpl.java; service:tasks/ TaskWorkflowLifecycleResolver.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ approvalOutcome.json; schema:type/ entityReference.json

## BatchExecutionPlan.java
- 이 파일을 씀 (9): service:governance/workflows/elements/ NodeFactory.java; service:governance/workflows/elements/nodes/automatedTask/ CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java; service:governance/workflows/flowable/ MainWorkflow.java; service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:governance/workflows/ Workflow.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/flowable/builders/ FieldExtensionBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java
- 쓰는 스키마 (3): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ edge.json, nodeSubType.json

## BoundedLockWaitCommand.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowInstanceTerminator.java

## EntityStatusWorkflows.java
- 이 파일을 씀 (13): service:glossary/ GlossaryTermPropertyGuard.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, LifecycleRestart.java, LifecycleTransitionRuns.java, StatusUpdateTasks.java, WorkflowRerun.java; service:governance/workflows/elements/nodes/automatedTask/impl/ SetEntityAttributeImpl.java; service:governance/workflows/inheritance/ InheritedChange.java; service:jdbi3/ EntityRepository.java, WorkflowDefinitionRepository.java; service:resources/ai/ AIGovernanceWorkflowService.java; service:tasks/ TaskWorkflowLifecycleResolver.java; service:util/ IntakeFormValidator.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/approval/ GovernanceApprovalRegistry.java; service:governance/workflows/ StageOwnership.java, WorkflowEventConsumer.java, WorkflowHandler.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CheckEntityAttributesImpl.java; service:governance/workflows/elements/triggers/impl/ TriggerEntityFilter.java; service:jdbi3/ WorkflowDefinitionRepository.java; service:util/ PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:governance/workflows/ lifecycleConfiguration.json, workflowDefinition.json; schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json

## GovernanceChannels.java
- 이 파일이 씀 (6): service:alerting/audience/ AddressDirectory.java; service:alerting/channel/ Channel.java, ChannelProvider.java, ComposedChannel.java, ConfigRules.java; service:governance/workflows/ WorkflowEventConsumer.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## IdempotentDdlDataSource.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowHandler.java
- 이 파일이 씀 (1): service:governance/workflows/ IdempotentDdlStatement.java

## IdempotentDdlStatement.java
- 이 파일을 씀 (1): service:governance/workflows/ IdempotentDdlDataSource.java

## LifecycleRestart.java
- 이 파일을 씀 (2): service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (9): service:/ Entity.java; service:governance/workflows/ EntityStatusWorkflows.java, Workflow.java, WorkflowEventConsumer.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:util/ AsyncService.java, PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, include.json

## LifecycleTransitionRules.java
- 이 파일을 씀 (1): service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ lifecycleConfiguration.json; schema:type/ status.json

## LifecycleTransitionRuns.java
- 이 파일을 씀 (1): service:jdbi3/ EntityRepository.java
- 이 파일이 씀 (8): service:/ Entity.java; service:governance/ EntityStatusAdapter.java; service:governance/workflows/ EntityStatusWorkflows.java, WorkflowEventConsumer.java, WorkflowRunTermination.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ TaskRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:type/ include.json

## MainWorkflowTerminationListener.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeInterface.java
- 이 파일이 씀 (3): service:/ Entity.java; service:governance/workflows/ WorkflowHandler.java; service:jdbi3/ WorkflowInstanceRepository.java

## OntologyApprovalWorkflow.java
- 이 파일을 씀 (6): service:governance/workflows/ OntologyReviewReconciler.java; service:jdbi3/ OntologyReleaseRepository.java, TaskRepository.java; service:ontology/ OntologyReleaseReviewReader.java; service:resources/tasks/ TaskResource.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (13): service:/ Entity.java; service:exception/ BadRequestException.java; service:governance/workflows/ OntologyReviewReconciler.java, OntologyWorkflowDecision.java, WorkflowHandler.java; service:jdbi3/ OntologyEntityRepository.java, OntologyReleaseRepository.java, TaskRepository.java, EntityRepository.java; service:tasks/ TaskReviewVotes.java, TaskWorkflowLifecycleResolver.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/tasks/ task.json; schema:type/ entityReference.json, include.json, ontologyApprovalRule.json, ontologyReviewTarget.json

## OntologyReviewReconciler.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:governance/workflows/ OntologyApprovalWorkflow.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (19): service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java, WorkflowInstanceConflictException.java; service:governance/workflows/ OntologyApprovalWorkflow.java, OntologyWorkflowDecision.java, Workflow.java, WorkflowEventConsumer.java, WorkflowHandler.java, WorkflowInstanceTerminator.java; service:jdbi3/ CollectionDAO.java, TaskRepository.java, WorkflowInstanceRepository.java, CoreRelationshipDAOs.java, EntityRepository.java; service:security/ AuthorizationException.java; service:tasks/ TaskWorkflowLifecycleResolver.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:type/ include.json

## OntologyWorkflowDecision.java
- 이 파일을 씀 (5): service:governance/workflows/ OntologyApprovalWorkflow.java, OntologyReviewReconciler.java, WorkflowHandler.java; service:jdbi3/ OntologyReleaseRepository.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (2): service:exception/ BadRequestException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:type/ ontologyReviewTarget.json

## RegistryReviewNotes.java
- 이 파일을 씀 (5): service:governance/approval/ ChangeApplyService.java, ChangeRequestService.java; service:governance/workflows/ AIAssetApprovalWorkflow.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:resources/ai/ AIGovernanceWorkflowService.java
- 이 파일이 씀 (13): service:/ Entity.java; service:exception/ PreconditionFailedException.java; service:governance/approval/ ChangeRequestKeys.java, ChangeRequestRun.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, Workflow.java, WorkflowVariableHandler.java; service:jdbi3/ EntityRepository.java; service:security/ ChangeActor.java; service:util/ EntityETag.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/tasks/ task.json; schema:governance/changeRequest/ changeRequest.json; schema:type/ changeEventType.json, include.json, status.json

## SinkEntityTypeRule.java
- 이 파일을 씀 (3): service:governance/workflows/ WorkflowHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkProviderRegistry.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java, WorkflowTriggerInterface.java
- 쓰는 스키마 (4): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ sinkTask.json; schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json, periodicBatchEntityTrigger.json

## StageOwnership.java
- 이 파일을 씀 (4): service:governance/workflows/ AIAssetApprovalWorkflow.java, EntityStatusWorkflows.java; service:jdbi3/ EntityRepository.java, LLMModelRepository.java
- 이 파일이 씀 (3): service:exception/ CatalogExceptionMessage.java; service:security/ AuthorizationException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## StatusUpdateTasks.java
- 이 파일을 씀 (3): service:jdbi3/ TaskRepository.java; service:resources/tasks/ TaskResource.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/workflows/ EntityStatusWorkflows.java; service:jdbi3/ EntityRepository.java, ListFilter.java, TaskRepository.java, UserRepository.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (7): schema:entity/tasks/ task.json; schema:entity/teams/ team.json, user.json; schema:governance/workflows/ lifecycleConfiguration.json, workflowDefinition.json; schema:type/ entityReference.json, include.json

## SubWorkflowFailureListener.java
- 이 파일을 씀 (3): service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java
- 이 파일이 씀 (3): service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/flowable/builders/ FlowableListenerBuilder.java

## TriggeringChange.java
- 이 파일을 씀 (7): service:governance/workflows/ WorkflowHandler.java, WorkflowRerun.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CheckChangeDescriptionTaskImpl.java, RollbackEntityImpl.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/inheritance/ ParentChange.java
- 이 파일이 씀 (6): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/inheritance/ InheritedChange.java; service:governance/workflows/util/ ApprovalCycleHistory.java; service:jdbi3/ EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:type/ changeEventType.json, entityHistory.json

## Workflow.java
- 이 파일을 씀 (85): service:apps/bundles/autoPilot/ AutoPilotApp.java; service:governance/approval/ ChangeRequestDelivery.java, ChangeRequestRun.java, ChangeRequestVisibility.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, ApprovalStepRuntime.java, BatchExecutionPlan.java, LifecycleRestart.java, OntologyReviewReconciler.java, RegistryReviewNotes.java, SubWorkflowFailureListener.java, WorkflowEventConsumer.java, WorkflowFailureListener.java, WorkflowHandler.java, WorkflowInstanceExecutionIdSetterListener.java, WorkflowInstanceListener.java, WorkflowInstanceStageListener.java, WorkflowInstanceTerminator.java, WorkflowRunTermination.java, WorkflowSignalDispatcher.java, WorkflowTriggeringBots.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ Edge.java, NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java, CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, CollectMetadataTask.java, DataCompletenessTask.java, RejectRecognizerFeedbackTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java, SinkTask.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java, CreateIngestionPipelineDelegate.java, RunIngestionPipelineDelegate.java; service:governance/workflows/elements/nodes/automatedTask/impl/ ApplyRecognizerFeedbackImpl.java, BatchEntities.java, CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, CollectMetadataImpl.java, DataCompletenessImpl.java, RejectRecognizerFeedbackImpl.java, RollbackEntityImpl.java, SetEntityAttributeImpl.java, SetEntityCertificationImpl.java, SetGlossaryTermStatusImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppDelegate.java, RunAppTask.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, CreateTask.java, UserApprovalTask.java; service:governance/workflows/elements/nodes/userTask/impl/ AutoApproveServiceTaskImpl.java, CheckFeedbackSubmitterIsReviewerImpl.java, ExpireOnTimerImpl.java, RecordVotedApprovalImpl.java, ResolveHeldChangeImpl.java, SetApprovalAssigneesImpl.java, SetCandidateUsersImpl.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/ BaseDelegate.java, MainWorkflow.java; service:governance/workflows/inheritance/ InheritedChangeDispatcher.java; service:governance/workflows/util/ ApprovalCycle.java, ApprovalCycleHistory.java; service:jdbi3/ TaskRepository.java, WorkflowDefinitionRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java; service:migration/utils/v11212/ MigrationUtil.java; service:migration/utils/v1131/ MigrationUtil.java; service:migration/utils/v170/ MigrationUtil.java; service:migration/utils/v190/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v201/ MigrationUtil.java; service:migration/utils/v208/ WorkflowRedeployMigration.java; service:migration/utils/v210/ GlossaryAutomationReviewMigration.java, IncidentWorkflowTransitionMigration.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (2): service:governance/workflows/flowable/ MainWorkflow.java, TriggerWorkflow.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowDefinition.json

## WorkflowEventConsumer.java
- 이 파일을 씀 (32): service:context/review/ ExtractedMemoryApprover.java, MemoryConflictResolution.java, MemoryConflictReviewTasks.java, MemoryEvidenceHolds.java; service:governance/approval/ ApprovalDecisionService.java, ApprovalGate.java, ChangeRequestTasks.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, EntityStatusWorkflows.java, GovernanceChannels.java, LifecycleRestart.java, LifecycleTransitionRuns.java, OntologyReviewReconciler.java, WorkflowHandler.java; service:governance/workflows/elements/nodes/automatedTask/impl/ SetEntityAttributeImpl.java, SetEntityCertificationImpl.java, SetGlossaryTermStatusImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppImpl.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/inheritance/ InheritedChangeDispatcher.java, InheritedChangeFanOut.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:governance/workflows/util/ ApprovalCycleHistory.java; service:jdbi3/ AISkillRepository.java, ContextMemoryRepository.java, GlossaryTermPendingLabels.java, TaskRepository.java, TestCaseResultRepository.java; service:ontology/ OntologyCheckReconciler.java; service:tasks/ DerivedAssigneeRefresh.java, DerivedAssigneeRefreshJob.java, TaskWorkflowHandler.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:alerting/audience/ Recipient.java; service:alerting/channel/ Destination.java; service:events/consumer/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:governance/approval/ GovernanceApprovalRegistry.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/triggers/ WorkflowTriggerFilters.java; service:governance/workflows/inheritance/ InheritedChangeFanOut.java, ParentChange.java; service:jdbi3/ RecognizerFeedbackRepository.java; service:resources/feeds/ MessageParser.java; service:tasks/ DerivedAssigneeRefreshJob.java; service:util/ Registry.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:entity/teams/ user.json; schema:events/ eventSubscription.json; schema:type/ basic.json, changeEvent.json, changeEventType.json, entityHistory.json, entityReference.json, include.json, recognizerFeedback.json

## WorkflowExpressionValidator.java
- 이 파일을 씀 (4): service:governance/workflows/elements/ Edge.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java; service:governance/workflows/elements/nodes/userTask/ UserApprovalTask.java; service:jdbi3/ WorkflowDefinitionRepository.java

## WorkflowFailureListener.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowHandler.java
- 이 파일이 씀 (10): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:jdbi3/ WorkflowDefinitionRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, EntityRepository.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json, workflowInstance.json

## WorkflowHandler.java
- 이 파일을 씀 (65): service:/ OpenMetadataApplication.java; service:apps/bundles/autoPilot/ AutoPilotApp.java; service:governance/approval/ ChangeRequestDelivery.java, ChangeRequestTasks.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, ApprovalStepRuntime.java, EntityStatusWorkflows.java, LifecycleRestart.java, MainWorkflowTerminationListener.java, OntologyApprovalWorkflow.java, OntologyReviewReconciler.java, WorkflowEventConsumer.java, WorkflowFailureListener.java, WorkflowInstanceExecutionIdSetterListener.java, WorkflowInstanceListener.java, WorkflowInstanceStageListener.java, WorkflowInstanceTerminator.java, WorkflowRunTermination.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateIngestionPipelineDelegate.java, RunIngestionPipelineDelegate.java; service:governance/workflows/elements/nodes/automatedTask/impl/ ApplyRecognizerFeedbackImpl.java, CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, DataCompletenessImpl.java, RejectRecognizerFeedbackImpl.java, RollbackEntityImpl.java, SetEntityAttributeImpl.java, SetEntityCertificationImpl.java, SetGlossaryTermStatusImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppDelegate.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalOutcomeRecorder.java, ApprovalTaskCompletionValidator.java, AutoApproveServiceTaskImpl.java, CheckFeedbackSubmitterIsReviewerImpl.java, RecordVotedApprovalImpl.java, ResolveHeldChangeImpl.java, SetApprovalAssigneesImpl.java, SetCandidateUsersImpl.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java, FilterEntityImpl.java; service:governance/workflows/flowable/ BaseDelegate.java; service:governance/workflows/inheritance/ InheritedChangeDispatcher.java, InheritedChangeFanOut.java; service:jdbi3/ EntityRepository.java, OntologyReleaseRepository.java, SystemRepository.java, TaskRepository.java, TestCaseResolutionStatusRepository.java, WorkflowDefinitionRepository.java; service:migration/api/ MigrationProcessImpl.java; service:migration/utils/v11212/ MigrationUtil.java; service:migration/utils/v1131/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v201/ MigrationUtil.java; service:migration/utils/v208/ WorkflowRedeployMigration.java; service:migration/utils/v210/ GlossaryAutomationReviewMigration.java, IncidentWorkflowTransitionMigration.java; service:resources/governance/ WorkflowDefinitionResource.java; service:resources/tasks/ TaskAboutVisibility.java; service:tasks/ TaskWorkflowHandler.java; service:util/ FlowableCleanup.java, OpenMetadataOperations.java
- 이 파일이 씀 (41): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:exception/ UnhandledServerException.java; service:governance/approval/ ChangeRequestService.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, IdempotentDdlDataSource.java, OntologyWorkflowDecision.java, SinkEntityTypeRule.java, TriggeringChange.java, Workflow.java, WorkflowEventConsumer.java, WorkflowFailureListener.java, WorkflowSignalDispatcher.java, WorkflowTaskCloser.java, WorkflowThreadCleanupListener.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java; service:governance/workflows/flowable/ MainWorkflow.java; service:governance/workflows/flowable/sql/ SqlMapper.java, UnlockExecutionSql.java, UnlockJobSql.java; service:governance/workflows/util/ ApprovalCycle.java; service:jdbi3/ CollectionDAO.java, DeadlockRetry.java, HikariCPDataSourceFactory.java, SystemRepository.java, TaskRepository.java, WorkflowDefinitionRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, EntityRepository.java, WorkflowDocStoreDAOs.java; service:jdbi3/locator/ ConnectionType.java; service:resources/services/ingestionpipelines/ IngestionPipelineMapper.java; service:tasks/ TaskReviewVotes.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowTriggerInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:configuration/ workflowSettings.json; schema:entity/tasks/ task.json; schema:entity/teams/ user.json; schema:governance/workflows/ workflowDefinition.json, workflowInstance.json; schema:type/ entityReference.json, include.json

## WorkflowIdEncoder.java

## WorkflowInstanceExecutionIdSetterListener.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeInterface.java
- 이 파일이 씀 (3): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java

## WorkflowInstanceListener.java
- 이 파일을 씀 (4): service:governance/workflows/ WorkflowStopRequests.java; service:governance/workflows/elements/ TriggerInterface.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java, FilterEntityImpl.java
- 이 파일이 씀 (5): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:jdbi3/ WorkflowInstanceRepository.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowInstance.json

## WorkflowInstanceStageListener.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeInterface.java
- 이 파일이 씀 (5): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ WorkflowInstanceStateRepository.java

## WorkflowInstanceTerminator.java
- 이 파일을 씀 (3): service:governance/workflows/ OntologyReviewReconciler.java; service:jdbi3/ TaskRepository.java; service:resources/governance/ WorkflowInstanceResource.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ WorkflowInstanceConflictException.java; service:governance/workflows/ BoundedLockWaitCommand.java, Workflow.java, WorkflowHandler.java, WorkflowTaskCloser.java; service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java; service:jdbi3/ DeadlockRetry.java, TaskRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, EntityTimeSeriesRepository.java; service:tasks/ TaskResolutionScope.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowInstance.json

## WorkflowRerun.java
- 이 파일을 씀 (1): service:tasks/ DerivedAssigneeRefresh.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/approval/ GovernanceApprovalRegistry.java; service:governance/workflows/ EntityStatusWorkflows.java, TriggeringChange.java; service:governance/workflows/elements/triggers/ WorkflowTriggerFilters.java; service:governance/workflows/inheritance/ InheritedChange.java, InheritedFields.java, ParentChange.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (5): schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json; schema:type/ entityHistory.json, include.json

## WorkflowRunTermination.java
- 이 파일을 씀 (1): service:governance/workflows/ LifecycleTransitionRuns.java
- 이 파일이 씀 (5): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java; service:jdbi3/ TaskRepository.java; service:util/ AsyncService.java
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## WorkflowSignalDispatcher.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowHandler.java
- 이 파일이 씀 (4): service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:jdbi3/ DeadlockRetry.java

## WorkflowStopRequests.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/elements/triggers/impl/ FetchEntitiesImpl.java
- 이 파일이 씀 (3): service:/ Entity.java; service:governance/workflows/ WorkflowInstanceListener.java; service:jdbi3/ WorkflowInstanceRepository.java

## WorkflowTaskCloser.java
- 이 파일을 씀 (2): service:governance/workflows/ WorkflowHandler.java, WorkflowInstanceTerminator.java
- 이 파일이 씀 (4): service:jdbi3/ TaskRepository.java, EntityRepository.java; service:tasks/ TaskResolutionScope.java; service:util/ EntityUtil.java
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## WorkflowThreadCleanupListener.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowHandler.java
- 이 파일이 씀 (1): service:util/ PerRequestContextCleaner.java

## WorkflowTriggerFieldsRegistry.java
- 이 파일을 씀 (2): service:governance/workflows/elements/triggers/ WorkflowTriggerFilters.java; service:resources/types/ TypeResource.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## WorkflowTriggeringBots.java
- 이 파일을 씀 (2): service:governance/approval/ GovernanceApprovalRegistry.java; service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:governance/workflows/ Workflow.java; service:jdbi3/ EntityRepository.java
- 쓰는 스키마 (4): schema:entity/ bot.json; schema:type/ basic.json, entityRelationship.json, include.json

## WorkflowVariableHandler.java
- 이 파일을 씀 (56): service:apps/bundles/autoPilot/ AutoPilotApp.java; service:governance/approval/ ChangeRequestDelivery.java, ChangeRequestRun.java, ChangeRequestVisibility.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, ApprovalStepRuntime.java, LifecycleRestart.java, RegistryReviewNotes.java, SubWorkflowFailureListener.java, WorkflowEventConsumer.java, WorkflowFailureListener.java, WorkflowHandler.java, WorkflowInstanceExecutionIdSetterListener.java, WorkflowInstanceStageListener.java, WorkflowSignalDispatcher.java; service:governance/workflows/elements/ Edge.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java, CreateIngestionPipelineDelegate.java, RunIngestionPipelineDelegate.java; service:governance/workflows/elements/nodes/automatedTask/impl/ ApplyRecognizerFeedbackImpl.java, BatchEntities.java, CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, CollectMetadataImpl.java, DataCompletenessImpl.java, RejectRecognizerFeedbackImpl.java, RollbackEntityImpl.java, SetEntityAttributeImpl.java, SetEntityCertificationImpl.java, SetGlossaryTermStatusImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppDelegate.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java, UserApprovalTask.java; service:governance/workflows/elements/nodes/userTask/impl/ AutoApproveServiceTaskImpl.java, CheckFeedbackSubmitterIsReviewerImpl.java, ExpireOnTimerImpl.java, RecordVotedApprovalImpl.java, ResolveHeldChangeImpl.java, SetApprovalAssigneesImpl.java, SetCandidateUsersImpl.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/ BaseDelegate.java, MainWorkflow.java; service:governance/workflows/inheritance/ InheritedChangeDispatcher.java; service:governance/workflows/util/ ApprovalCycle.java, ApprovalCycleHistory.java; service:jdbi3/ TaskRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java; service:migration/utils/v11212/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ include.json, recognizerFeedback.json
