# openmetadata-service/src/main/java/org/openmetadata/service/tasks

태스크 도메인 로직. TaskWorkflowHandler 가 태스크 해결과 워크플로를 잇고, TaskFieldValidator 와 TaskFormSchemaValidator 가 검증하며, DerivedAssigneeRefresh 가 담당자를 갱신한다.

## DatabaseTaskLocks.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:tasks/ TaskLocks.java

## DerivedAssigneeRefresh.java
- 이 파일을 씀 (1): service:tasks/ DerivedAssigneeRefreshJob.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/approval/ ApprovalDecisionService.java, ChangeRequestService.java, ChangeRequestRun.java; service:governance/workflows/ ApprovalStepRuntime.java, WorkflowEventConsumer.java, WorkflowRerun.java; service:governance/workflows/inheritance/ ParentChange.java; service:jdbi3/ TaskRepository.java, EntityRepository.java; service:resources/feeds/ MessageParser.java; service:tasks/ DerivedAssignees.java, TaskWorkflowLifecycleResolver.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/tasks/ task.json; schema:governance/changeRequest/ changeRequest.json; schema:type/ entityReference.json, include.json

## DerivedAssigneeRefreshJob.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowEventConsumer.java
- 이 파일이 씀 (7): service:/ Entity.java; service:governance/workflows/ WorkflowEventConsumer.java; service:governance/workflows/inheritance/ ParentChange.java; service:jobs/ BackgroundJobTypes.java, JobHandler.java; service:tasks/ DerivedAssigneeRefresh.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:jobs/ backgroundJob.json

## DerivedAssignees.java
- 이 파일을 씀 (1): service:tasks/ DerivedAssigneeRefresh.java
- 이 파일이 씀 (5): service:governance/workflows/ ApprovalStepRuntime.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalAssigneeRules.java, AssigneeRule.java; service:resources/feeds/ MessageParser.java
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## IncidentWorkflowStages.java
- 이 파일을 씀 (6): service:events/lifecycle/handlers/ IncidentTcrsSyncHandler.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:jdbi3/ TaskRepository.java, TestCaseResolutionStatusRepository.java; service:migration/utils/v210/ IncidentWorkflowTransitionMigration.java; service:resources/tasks/ TaskResource.java

## TableConstraintSuggestion.java
- 이 파일을 씀 (4): service:jdbi3/ TaskRepository.java; service:resources/tasks/ TaskResource.java; service:tasks/ TaskWorkflowHandler.java, TestCaseSuggestion.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ TableRepository.java; service:tasks/ TaskFieldTarget.java, TaskFormExecutionResolver.java, TaskWorkflowHandler.java, TestCaseSuggestion.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:entity/tasks/ task.json; schema:type/ include.json, suggestionPayload.json

## TaskAssigneeCleanup.java
- 이 파일을 씀 (2): service:jdbi3/ TeamRepository.java, UserRepository.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ TaskRepository.java, EntityRepository.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/tasks/ task.json; schema:type/ entityReference.json, entityRelationship.json, include.json

## TaskFieldTarget.java
- 이 파일을 씀 (3): service:jdbi3/ TaskRepository.java; service:tasks/ TableConstraintSuggestion.java, TaskWorkflowHandler.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:tasks/ TaskFormExecutionResolver.java; service:util/ ChildFieldResolver.java, EntityFieldPath.java, FieldPathUtils.java, FieldProperty.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:type/ include.json

## TaskFieldValidator.java
- 이 파일을 씀 (1): service:jdbi3/ TaskRepository.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:tasks/ TaskFormSchemaValidator.java, TaskWorkflowHandler.java, TaskWorkflowLifecycleResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/services/ databaseService.json; schema:entity/tasks/ task.json; schema:type/ dataAccessRequestPayload.json, entityReference.json, include.json

## TaskFormExecutionResolver.java
- 이 파일을 씀 (4): service:jdbi3/ TaskRepository.java; service:tasks/ TableConstraintSuggestion.java, TaskFieldTarget.java, TaskWorkflowHandler.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ TaskFormSchemaRepository.java; service:tasks/ TaskWorkflowLifecycleResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/feed/ taskFormSchema.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/tasks/ task.json

## TaskFormSchemaValidator.java
- 이 파일을 씀 (2): service:jdbi3/ TaskFormSchemaRepository.java; service:tasks/ TaskFieldValidator.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## TaskIdGenerator.java
- 이 파일을 씀 (1): service:jdbi3/ TaskRepository.java
- 이 파일이 씀 (3): service:/ Entity.java; service:jdbi3/ CollectionDAO.java; service:resources/databases/ DatasourceConfig.java

## TaskLocks.java
- 이 파일을 씀 (2): service:tasks/ DatabaseTaskLocks.java, TaskResolutionScope.java

## TaskResolutionScope.java
- 이 파일을 씀 (7): service:/ OpenMetadataApplication.java; service:governance/approval/ ChangeRequestTasks.java; service:governance/workflows/ WorkflowInstanceTerminator.java, WorkflowTaskCloser.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:jdbi3/ TaskRepository.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (2): service:exception/ TaskStateConflictException.java; service:tasks/ TaskLocks.java

## TaskReviewVotes.java
- 이 파일을 씀 (7): service:governance/workflows/ AIAssetApprovalWorkflow.java, OntologyApprovalWorkflow.java, WorkflowHandler.java; service:governance/workflows/elements/nodes/userTask/impl/ RecordVotedApprovalImpl.java; service:jdbi3/ TaskRepository.java; service:ontology/ OntologyReleaseReviewReader.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:type/ entityReference.json

## TaskTargetOperations.java
- 이 파일을 씀 (1): service:jdbi3/ TaskRepository.java
- 이 파일이 씀 (5): service:/ Entity.java, ResourceRegistry.java; service:util/ JsonPatchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/tasks/ task.json; schema:type/ entityReference.json, tagLabel.json

## TaskWorkflowHandler.java
- 이 파일을 씀 (5): service:jdbi3/ TaskRepository.java, TestCaseResultRepository.java; service:tasks/ TableConstraintSuggestion.java, TaskFieldValidator.java, TestCaseSuggestion.java
- 이 파일이 씀 (41): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/review/ MemoryConflictResolution.java; service:events/ ChangeEventHandler.java; service:exception/ BadRequestException.java, TaskStateConflictException.java; service:governance/approval/ ApprovalDecisionService.java, ChangeRequestReview.java, ChangeRequestTasks.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, LifecycleRestart.java, OntologyApprovalWorkflow.java, OntologyReviewReconciler.java, OntologyWorkflowDecision.java, StatusUpdateTasks.java, Workflow.java, WorkflowEventConsumer.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ DataContractRepository.java, EntityRepository.java, GeneratedTestScope.java, TaskRepository.java, TestCaseRepository.java, WorkflowInstanceRepository.java; service:resources/tags/ TagLabelUtil.java; service:tasks/ TableConstraintSuggestion.java, TaskFieldTarget.java, TaskFormExecutionResolver.java, TaskResolutionScope.java, TaskReviewVotes.java, TaskWorkflowLifecycleResolver.java, TestCaseSuggestion.java; service:util/ EntityFieldPath.java, EntityFieldUtils.java, FieldPathUtils.java, FieldProperty.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (13): schema:entity/data/ table.json; schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ edge.json; schema:tests/ testCase.json, testSuite.json; schema:type/ changeEvent.json, changeEventType.json, changeSummaryMap.json, entityReference.json, include.json, tagLabel.json, testCaseProposal.json

## TaskWorkflowLifecycleResolver.java
- 이 파일을 씀 (16): service:governance/workflows/ ApprovalStepRuntime.java, OntologyApprovalWorkflow.java, OntologyReviewReconciler.java; service:governance/workflows/elements/ NodeFactory.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ SetApprovalAssigneesImpl.java; service:governance/workflows/elements/triggers/ NoOpTrigger.java; service:jdbi3/ TaskRepository.java, TestCaseResolutionStatusRepository.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v210/ IncidentWorkflowTransitionMigration.java; service:resources/tasks/ TaskResource.java; service:tasks/ DerivedAssigneeRefresh.java, TaskFieldValidator.java, TaskFormExecutionResolver.java, TaskWorkflowHandler.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/ EntityStatusWorkflows.java; service:jdbi3/ TaskFormSchemaRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/feed/ taskFormSchema.json; schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json; schema:type/ include.json

## TestCaseSuggestion.java
- 이 파일을 씀 (5): service:jdbi3/ TaskRepository.java; service:ontology/ OntologyCheckProposals.java, OntologyCheckReconciler.java; service:tasks/ TableConstraintSuggestion.java, TaskWorkflowHandler.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:resources/dqtests/ TestCaseMapper.java; service:resources/feeds/ MessageParser.java; service:tasks/ TableConstraintSuggestion.java, TaskWorkflowHandler.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java
- 쓰는 스키마 (6): schema:api/tests/ createTestCase.json; schema:entity/data/ table.json; schema:entity/tasks/ task.json; schema:tests/ testCase.json; schema:type/ include.json, testCaseProposal.json
