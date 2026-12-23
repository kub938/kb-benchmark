# openmetadata-service/src/main/java/org/openmetadata/service/tasks

Task 처리 지원. TaskWorkflowHandler 가 Task 와 워크플로를 연결하고 TaskFieldValidator, TaskFormSchemaValidator, TaskReviewVotes, SuggestionHandler 가 검증과 제안 적용을 맡는다.

## IncidentWorkflowStages.java
- 이 파일을 씀 (2): service:events/lifecycle/handlers/ IncidentTcrsSyncHandler.java; service:jdbi3/ TestCaseResolutionStatusRepository.java

## SuggestionHandler.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/tasks/ task.json; schema:type/ entityReference.json, suggestionPayload.json, tagLabel.json

## TaskAssigneeCleanup.java
- 이 파일을 씀 (2): service:jdbi3/ TeamRepository.java, UserRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ TaskRepository.java, EntityRepository.java; service:util/ EntityUtil.java
- 쓰는 스키마 (4): schema:entity/tasks/ task.json; schema:type/ entityReference.json, entityRelationship.json, include.json

## TaskFieldValidator.java
- 이 파일을 씀 (1): service:jdbi3/ TaskRepository.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:tasks/ TaskFormSchemaValidator.java, TaskWorkflowHandler.java, TaskWorkflowLifecycleResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/services/ databaseService.json; schema:entity/tasks/ task.json; schema:type/ dataAccessRequestPayload.json, entityReference.json, include.json

## TaskFormExecutionResolver.java
- 이 파일을 씀 (2): service:jdbi3/ TaskRepository.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ TaskFormSchemaRepository.java; service:tasks/ TaskWorkflowLifecycleResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/feed/ taskFormSchema.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/tasks/ task.json

## TaskFormSchemaValidator.java
- 이 파일을 씀 (2): service:jdbi3/ TaskFormSchemaRepository.java; service:tasks/ TaskFieldValidator.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## TaskIdGenerator.java
- 이 파일을 씀 (1): service:jdbi3/ TaskRepository.java
- 이 파일이 씀 (3): service:/ Entity.java; service:jdbi3/ CollectionDAO.java; service:resources/databases/ DatasourceConfig.java

## TaskReviewVotes.java
- 이 파일을 씀 (5): service:governance/workflows/ OntologyApprovalWorkflow.java, WorkflowHandler.java; service:jdbi3/ TaskRepository.java; service:ontology/ OntologyReleaseReviewReader.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:type/ entityReference.json

## TaskWorkflowHandler.java
- 이 파일을 씀 (3): service:jdbi3/ TaskRepository.java, TestCaseResultRepository.java; service:tasks/ TaskFieldValidator.java
- 이 파일이 씀 (31): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/review/ MemoryConflictResolution.java; service:events/ ChangeEventHandler.java, ChangeEvents.java; service:exception/ TaskStateConflictException.java; service:governance/approval/ ApprovalDecisionService.java, ChangeRequestReview.java, ChangeRequestTasks.java; service:governance/workflows/ OntologyApprovalWorkflow.java, OntologyReviewReconciler.java, OntologyWorkflowDecision.java, Workflow.java, WorkflowEventConsumer.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ EntityRepository.java, TaskRepository.java, WorkflowInstanceRepository.java; service:rdf/ RdfUpdater.java; service:resources/tags/ TagLabelUtil.java; service:tasks/ TaskFormExecutionResolver.java, TaskReviewVotes.java, TaskWorkflowLifecycleResolver.java; service:util/ EntityFieldUtils.java, FieldPathUtils.java, FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ edge.json; schema:type/ changeEvent.json, changeEventType.json, changeSummaryMap.json, entityReference.json, include.json, tagLabel.json

## TaskWorkflowLifecycleResolver.java
- 이 파일을 씀 (13): service:governance/workflows/ OntologyApprovalWorkflow.java, OntologyReviewReconciler.java; service:governance/workflows/elements/ NodeFactory.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ SetApprovalAssigneesImpl.java; service:governance/workflows/elements/triggers/ NoOpTrigger.java; service:jdbi3/ TaskRepository.java, TestCaseResolutionStatusRepository.java; service:migration/utils/v200/ MigrationUtil.java; service:resources/tasks/ TaskResource.java; service:tasks/ TaskFieldValidator.java, TaskFormExecutionResolver.java, TaskWorkflowHandler.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/workflows/ EntityStatusWorkflows.java; service:jdbi3/ TaskFormSchemaRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements/ WorkflowNodeDefinitionInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/feed/ taskFormSchema.json; schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json; schema:type/ include.json
