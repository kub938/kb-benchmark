# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/userTask

(설명 없음)

## CreateRecognizerFeedbackApprovalTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (17): service:governance/workflows/ Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalTaskCompletionValidator.java, AutoApproveServiceTaskImpl.java, CheckFeedbackSubmitterIsReviewerImpl.java, SetApprovalAssigneesImpl.java, SetCandidateUsersImpl.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, ExclusiveGatewayBuilder.java, FieldExtensionBuilder.java, FlowableListenerBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, UserTaskBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/userTask/ createRecognizerFeedbackApprovalTask.json

## CreateTask.java
- 이 파일을 씀 (3): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java; service:governance/workflows/elements/nodes/userTask/impl/ CreateApprovalTaskImpl.java
- 이 파일이 씀 (17): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/nodes/userTask/helper/ WorkflowVariableResolver.java; service:governance/workflows/util/ ChangePreviewUtils.java; service:jdbi3/ CollectionDAO.java, TaskRepository.java; service:resources/feeds/ MessageParser.java; service:tasks/ TaskWorkflowLifecycleResolver.java; service:util/ AsyncService.java, DurationUtil.java, WebsocketNotificationHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (10): schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:type/ changeEvent.json, changeEventType.json, dataAccessRequestPayload.json, entityReference.json, include.json, recognizerFeedback.json, tagLabel.json, tagLabelRecognizerMetadata.json

## UserApprovalTask.java
- 이 파일을 씀 (1): service:governance/workflows/elements/ NodeFactory.java
- 이 파일이 씀 (18): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:governance/workflows/ Workflow.java; service:governance/workflows/elements/ NodeInterface.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalTaskCompletionValidator.java, AutoApproveServiceTaskImpl.java, ExpireOnTimerImpl.java, SetApprovalAssigneesImpl.java, SetCandidateUsersImpl.java; service:governance/workflows/flowable/builders/ EndEventBuilder.java, ExclusiveGatewayBuilder.java, FieldExtensionBuilder.java, FlowableListenerBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, UserTaskBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/userTask/ userApprovalTask.json
