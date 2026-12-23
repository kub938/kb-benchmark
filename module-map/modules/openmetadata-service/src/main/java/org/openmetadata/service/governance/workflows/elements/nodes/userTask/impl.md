# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/userTask/impl

승인 노드의 Flowable 리스너와 델리게이트 구현. 담당자와 검토자를 정하는 SetApprovalAssigneesImpl, 완료 검증, 자동 승인, 타이머 만료 처리가 있다.

## ApprovalTaskCompletionValidator.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (1): service:governance/workflows/ WorkflowHandler.java

## AutoApproveServiceTaskImpl.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (6): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ TaskRepository.java; service:resources/feeds/ MessageParser.java

## CheckFeedbackSubmitterIsReviewerImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java
- 이 파일이 씀 (4): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ recognizerFeedback.json

## CreateApprovalTaskImpl.java
- 이 파일이 씀 (1): service:governance/workflows/elements/nodes/userTask/ CreateTask.java

## CreateRecognizerFeedbackApprovalTaskImpl.java
- 이 파일이 씀 (11): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ CollectionDAO.java, FeedRepository.java; service:resources/feeds/ FeedMapper.java, MessageParser.java; service:util/ WebsocketNotificationHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:entity/classification/ tag.json; schema:entity/feed/ thread.json; schema:type/ changeEvent.json, changeEventType.json, entityReference.json, include.json, recognizerFeedback.json, tagLabel.json, tagLabelRecognizerMetadata.json

## ExpireOnTimerImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/ UserApprovalTask.java
- 이 파일이 씀 (5): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:jdbi3/ TaskRepository.java, EntityRepository.java
- 쓰는 스키마 (3): schema:entity/tasks/ task.json; schema:type/ entityReference.json, include.json

## SetApprovalAssigneesImpl.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (15): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ EntityRepository.java, ListFilter.java, TaskRepository.java, UserRepository.java; service:resources/feeds/ MessageParser.java; service:tasks/ TaskWorkflowLifecycleResolver.java; service:util/ EntityUtil.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (9): schema:entity/classification/ classification.json, tag.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:entity/tasks/ task.json; schema:entity/teams/ team.json, user.json; schema:type/ entityReference.json, include.json

## SetCandidateUsersImpl.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (4): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
