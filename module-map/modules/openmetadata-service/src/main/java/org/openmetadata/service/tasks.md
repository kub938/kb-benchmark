# openmetadata-service/src/main/java/org/openmetadata/service/tasks

태스크 워크플로 지원. TaskWorkflowHandler 가 태스크 해결과 승인을 처리하고 TaskFieldValidator, TaskFormSchemaValidator 가 필드와 폼 스키마를 검증하며 TaskReviewVotes 가 다중 승인 투표를 집계한다.

## IncidentWorkflowStages.java
- 이 파일을 씀 (6): service:events/lifecycle/handlers/ IncidentTcrsSyncHandler.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:jdbi3/ TaskRepository.java, TestCaseResolutionStatusRepository.java; service:migration/utils/v210/ IncidentWorkflowTransitionMigration.java; service:resources/tasks/ TaskResource.java

## TaskAssigneeCleanup.java
- 이 파일을 씀 (2): service:jdbi3/ TeamRepository.java, UserRepository.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ TaskRepository.java, EntityRepository.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/tasks/ task.json; schema:type/ entityReference.json, entityRelationship.json, include.json

## TaskFieldTarget.java
- 이 파일을 씀 (2): service:jdbi3/ TaskRepository.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:tasks/ TaskFormExecutionResolver.java; service:util/ ChildFieldResolver.java, EntityFieldPath.java, FieldPathUtils.java, FieldProperty.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:type/ include.json

## TaskFieldValidator.java
- 이 파일을 씀 (1): service:jdbi3/ TaskRepository.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:tasks/ TaskFormSchemaValidator.java, TaskWorkflowHandler.java, TaskWorkflowLifecycleResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/services/ databaseService.json; schema:entity/tasks/ task.json; schema:type/ dataAccessRequestPayload.json, entityReference.json, include.json

## TaskFormExecutionResolver.java
- 이 파일을 씀 (3): service:jdbi3/ TaskRepository.java; service:tasks/ TaskFieldTarget.java, TaskWorkflowHandler.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ TaskFormSchemaRepository.java; service:tasks/ TaskWorkflowLifecycleResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/feed/ taskFormSchema.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/tasks/ task.json

## TaskFormSchemaValidator.java
- 이 파일을 씀 (2): service:jdbi3/ TaskFormSchemaRepository.java; service:tasks/ TaskFieldValidator.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## TaskIdGenerator.java
- 이 파일을 씀 (1): service:jdbi3/ TaskRepository.java
- 이 파일이 씀 (3): service:/ Entity.java; service:jdbi3/ CollectionDAO.java; service:resources/databases/ DatasourceConfig.java

## TaskReviewVotes.java
- 이 파일을 씀 (6): service:governance/workflows/ OntologyApprovalWorkflow.java, WorkflowHandler.java; service:governance/workflows/elements/nodes/userTask/impl/ RecordVotedApprovalImpl.java; service:jdbi3/ TaskRepository.java; service:ontology/ OntologyReleaseReviewReader.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:type/ entityReference.json

## TaskTargetOperations.java
- 이 파일을 씀 (1): service:jdbi3/ TaskRepository.java
- 이 파일이 씀 (5): service:/ Entity.java, ResourceRegistry.java; service:util/ JsonPatchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/tasks/ task.json; schema:type/ entityReference.json, tagLabel.json

## TaskWorkflowHandler.java
- 이 파일을 씀 (3): service:jdbi3/ TaskRepository.java, TestCaseResultRepository.java; service:tasks/ TaskFieldValidator.java
- 이 파일이 씀 (32): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/review/ MemoryConflictResolution.java; service:events/ ChangeEventHandler.java; service:exception/ BadRequestException.java, TaskStateConflictException.java; service:governance/approval/ ApprovalDecisionService.java, ChangeRequestReview.java, ChangeRequestTasks.java; service:governance/workflows/ OntologyApprovalWorkflow.java, OntologyReviewReconciler.java, OntologyWorkflowDecision.java, Workflow.java, WorkflowEventConsumer.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ EntityRepository.java, TaskRepository.java, WorkflowInstanceRepository.java; service:resources/tags/ TagLabelUtil.java; service:tasks/ TaskFieldTarget.java, TaskFormExecutionResolver.java, TaskReviewVotes.java, TaskWorkflowLifecycleResolver.java; service:util/ EntityFieldPath.java, EntityFieldUtils.java, FieldPathUtils.java, FieldProperty.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ edge.json; schema:type/ changeEvent.json, changeEventType.json, changeSummaryMap.json, entityReference.json, include.json, tagLabel.json

## TaskWorkflowLifecycleResolver.java
- 이 파일을 씀 (14): service:governance/workflows/ OntologyApprovalWorkflow.java, OntologyReviewReconciler.java; service:governance/workflows/elements/ NodeFactory.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ SetApprovalAssigneesImpl.java; service:governance/workflows/elements/triggers/ NoOpTrigger.java; service:jdbi3/ TaskRepository.java, TestCaseResolutionStatusRepository.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v210/ IncidentWorkflowTransitionMigration.java; service:resources/tasks/ TaskResource.java; service:tasks/ TaskFieldValidator.java, TaskFormExecutionResolver.java, TaskWorkflowHandler.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/workflows/ EntityStatusWorkflows.java; service:jdbi3/ TaskFormSchemaRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/feed/ taskFormSchema.json; schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json; schema:type/ include.json
