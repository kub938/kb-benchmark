# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/userTask/impl

워크플로 사용자 승인 태스크 구현. SetApprovalAssigneesImpl 이 승인 담당자를 정하고 ExpireOnTimerImpl 이 만료를, ResolveHeldChangeImpl 이 보류된 변경 요청 처리를 맡는다.

## ApprovalTaskCompletionValidator.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (1): service:governance/workflows/ WorkflowHandler.java

## AutoApproveServiceTaskImpl.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (8): service:/ Entity.java; service:governance/approval/ ApprovalDecisionService.java, ChangeRequestRun.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ TaskRepository.java; service:resources/feeds/ MessageParser.java

## CheckFeedbackSubmitterIsReviewerImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java
- 이 파일이 씀 (4): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ recognizerFeedback.json

## CreateApprovalTaskImpl.java
- 이 파일이 씀 (1): service:governance/workflows/elements/nodes/userTask/ CreateTask.java

## CreateRecognizerFeedbackApprovalTaskImpl.java
- 이 파일이 씀 (1): service:governance/workflows/elements/nodes/userTask/ CreateTask.java

## ExpireOnTimerImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/ UserApprovalTask.java
- 이 파일이 씀 (5): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:jdbi3/ TaskRepository.java, EntityRepository.java
- 쓰는 스키마 (3): schema:entity/tasks/ task.json; schema:type/ entityReference.json, include.json

## ResolveHeldChangeImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/ UserApprovalTask.java
- 이 파일이 씀 (5): service:governance/approval/ ChangeApplyService.java, ChangeRequestRun.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java
- 쓰는 스키마 (1): schema:governance/changeRequest/ changeRequest.json

## SetApprovalAssigneesImpl.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (17): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/approval/ ChangeRequestRun.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ EntityRepository.java, ListFilter.java, TaskRepository.java, UserRepository.java; service:resources/feeds/ MessageParser.java; service:tasks/ TaskWorkflowLifecycleResolver.java; service:util/ EntityUtil.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (10): schema:entity/classification/ classification.json, tag.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:entity/domains/ domain.json; schema:entity/tasks/ task.json; schema:entity/teams/ team.json, user.json; schema:type/ entityReference.json, include.json

## SetCandidateUsersImpl.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (4): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
