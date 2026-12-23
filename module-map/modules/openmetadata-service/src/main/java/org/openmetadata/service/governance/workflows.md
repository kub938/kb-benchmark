# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows

거버넌스 워크플로(Flowable) 실행 기반. WorkflowHandler 가 엔진과 배포를 관리하고 워크플로 인스턴스와 단계 상태, 실패 기록 리스너, 표현식 검증을 둔다.

## IdempotentDdlDataSource.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowHandler.java
- 이 파일이 씀 (1): service:governance/workflows/ IdempotentDdlStatement.java

## IdempotentDdlStatement.java
- 이 파일을 씀 (1): service:governance/workflows/ IdempotentDdlDataSource.java

## MainWorkflowTerminationListener.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeInterface.java
- 이 파일이 씀 (3): service:/ Entity.java; service:governance/workflows/ WorkflowHandler.java; service:jdbi3/ WorkflowInstanceRepository.java

## Workflow.java
- 이 파일을 씀 (61): service:apps/bundles/autoPilot/ AutoPilotApp.java; service:governance/workflows/ WorkflowEventConsumer.java, WorkflowFailureListener.java, WorkflowHandler.java, WorkflowInstanceExecutionIdSetterListener.java, WorkflowInstanceListener.java, WorkflowInstanceStageListener.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ Edge.java, NodeInterface.java; service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java, CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, DataCompletenessTask.java, RejectRecognizerFeedbackTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java, SinkTask.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java, CreateIngestionPipelineDelegate.java, RunIngestionPipelineDelegate.java; service:governance/workflows/elements/nodes/automatedTask/impl/ ApplyRecognizerFeedbackImpl.java, CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, DataCompletenessImpl.java, RejectRecognizerFeedbackImpl.java, RollbackEntityImpl.java, SetEntityAttributeImpl.java, SetEntityCertificationImpl.java, SetGlossaryTermStatusImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppDelegate.java, RunAppTask.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, CreateTask.java, UserApprovalTask.java; service:governance/workflows/elements/nodes/userTask/impl/ AutoApproveServiceTaskImpl.java, CheckFeedbackSubmitterIsReviewerImpl.java, ExpireOnTimerImpl.java, SetApprovalAssigneesImpl.java, SetCandidateUsersImpl.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/ BaseDelegate.java, MainWorkflow.java; service:jdbi3/ TaskRepository.java, WorkflowDefinitionRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java; service:migration/utils/v11212/ MigrationUtil.java; service:migration/utils/v1131/ MigrationUtil.java; service:migration/utils/v170/ MigrationUtil.java; service:migration/utils/v190/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v201/ MigrationUtil.java; service:resources/governance/ WorkflowDefinitionResource.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (2): service:governance/workflows/flowable/ MainWorkflow.java, TriggerWorkflow.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowDefinition.json

## WorkflowEventConsumer.java
- 이 파일을 씀 (3): service:apps/bundles/changeEvent/ AlertFactory.java; service:jdbi3/ TestCaseResultRepository.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (13): service:/ Entity.java; service:apps/bundles/changeEvent/ Destination.java; service:events/errors/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ RecognizerFeedbackRepository.java; service:notifications/recipients/context/ Recipient.java; service:resources/feeds/ MessageParser.java; service:util/ Registry.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:events/ eventSubscription.json; schema:type/ changeEvent.json, changeEventType.json, entityReference.json, include.json, recognizerFeedback.json

## WorkflowExpressionValidator.java
- 이 파일을 씀 (2): service:governance/workflows/elements/ Edge.java; service:jdbi3/ WorkflowDefinitionRepository.java

## WorkflowFailureListener.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowHandler.java
- 이 파일이 씀 (9): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:jdbi3/ WorkflowDefinitionRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, EntityRepository.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json, workflowInstance.json

## WorkflowHandler.java
- 이 파일을 씀 (42): service:/ OpenMetadataApplication.java; service:apps/bundles/autoPilot/ AutoPilotApp.java; service:governance/workflows/ MainWorkflowTerminationListener.java, WorkflowEventConsumer.java, WorkflowFailureListener.java, WorkflowInstanceExecutionIdSetterListener.java, WorkflowInstanceListener.java, WorkflowInstanceStageListener.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateIngestionPipelineDelegate.java, RunIngestionPipelineDelegate.java; service:governance/workflows/elements/nodes/automatedTask/impl/ ApplyRecognizerFeedbackImpl.java, CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, DataCompletenessImpl.java, RejectRecognizerFeedbackImpl.java, SetEntityAttributeImpl.java, SetEntityCertificationImpl.java, SetGlossaryTermStatusImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppDelegate.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalTaskCompletionValidator.java, AutoApproveServiceTaskImpl.java, CheckFeedbackSubmitterIsReviewerImpl.java, SetApprovalAssigneesImpl.java, SetCandidateUsersImpl.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/ BaseDelegate.java; service:jdbi3/ EntityRepository.java, SystemRepository.java, TaskRepository.java, WorkflowDefinitionRepository.java; service:migration/api/ MigrationProcessImpl.java; service:migration/utils/v11212/ MigrationUtil.java; service:migration/utils/v1131/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v201/ MigrationUtil.java; service:resources/governance/ WorkflowDefinitionResource.java; service:tasks/ TaskWorkflowHandler.java; service:util/ FlowableCleanup.java, OpenMetadataOperations.java
- 이 파일이 씀 (28): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:exception/ UnhandledServerException.java; service:governance/workflows/ IdempotentDdlDataSource.java, Workflow.java, WorkflowFailureListener.java, WorkflowThreadCleanupListener.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/flowable/sql/ SqlMapper.java, UnlockExecutionSql.java, UnlockJobSql.java; service:jdbi3/ CollectionDAO.java, DeadlockRetry.java, HikariCPDataSourceFactory.java, SystemRepository.java, TaskRepository.java, WorkflowDefinitionRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, EntityRepository.java, WorkflowDocStoreDAOs.java; service:jdbi3/locator/ ConnectionType.java; service:resources/services/ingestionpipelines/ IngestionPipelineMapper.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowTriggerInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:configuration/ workflowSettings.json; schema:entity/teams/ user.json; schema:governance/workflows/ workflowDefinition.json, workflowInstance.json; schema:type/ entityReference.json, include.json

## WorkflowIdEncoder.java

## WorkflowInstanceExecutionIdSetterListener.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeInterface.java
- 이 파일이 씀 (3): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java

## WorkflowInstanceListener.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ TriggerInterface.java
- 이 파일이 씀 (4): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java; service:jdbi3/ WorkflowInstanceRepository.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowInstance.json

## WorkflowInstanceStageListener.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeInterface.java
- 이 파일이 씀 (5): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ WorkflowInstanceStateRepository.java

## WorkflowThreadCleanupListener.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowHandler.java
- 이 파일이 씀 (1): service:util/ PerRequestContextCleaner.java

## WorkflowVariableHandler.java
- 이 파일을 씀 (37): service:apps/bundles/autoPilot/ AutoPilotApp.java; service:governance/workflows/ WorkflowEventConsumer.java, WorkflowHandler.java, WorkflowInstanceExecutionIdSetterListener.java, WorkflowInstanceStageListener.java; service:governance/workflows/elements/ Edge.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java, CreateIngestionPipelineDelegate.java, RunIngestionPipelineDelegate.java; service:governance/workflows/elements/nodes/automatedTask/impl/ ApplyRecognizerFeedbackImpl.java, CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, DataCompletenessImpl.java, RejectRecognizerFeedbackImpl.java, RollbackEntityImpl.java, SetEntityAttributeImpl.java, SetEntityCertificationImpl.java, SetGlossaryTermStatusImpl.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppDelegate.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ AutoApproveServiceTaskImpl.java, CheckFeedbackSubmitterIsReviewerImpl.java, ExpireOnTimerImpl.java, SetApprovalAssigneesImpl.java, SetCandidateUsersImpl.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/ BaseDelegate.java, MainWorkflow.java; service:jdbi3/ TaskRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java; service:migration/utils/v11212/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ include.json
