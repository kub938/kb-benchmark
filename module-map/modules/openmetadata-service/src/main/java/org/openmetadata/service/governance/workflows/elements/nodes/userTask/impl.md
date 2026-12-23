# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/userTask/impl

승인 사용자 작업 구현. SetApprovalAssigneesImpl 이 담당자를 정하고, OwnerCascade 가 소유자 대체 규칙을 적용하며, ApprovalOutcomeRecorder 가 단계별 결정을 기록하고 ExpireOnTimerImpl 이 만료를 처리한다.

## ApprovalOutcomeRecorder.java
- 이 파일을 씀 (3): service:governance/approval/ ChangeRequestService.java; service:governance/workflows/elements/nodes/userTask/impl/ AutoApproveServiceTaskImpl.java, RecordVotedApprovalImpl.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/approval/ ChangeApplyService.java, ChangeRequestRun.java; service:governance/workflows/ WorkflowHandler.java; service:jdbi3/ TaskRepository.java, WorkflowInstanceRepository.java
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:governance/workflows/ approvalOutcome.json

## ApprovalTaskCompletionValidator.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (2): service:governance/workflows/ WorkflowHandler.java; service:governance/workflows/elements/nodes/userTask/impl/ RecordVotedApprovalImpl.java

## AutoApproveServiceTaskImpl.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (9): service:/ Entity.java; service:governance/approval/ ApprovalDecisionService.java, ChangeRequestRun.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalOutcomeRecorder.java; service:jdbi3/ TaskRepository.java; service:resources/feeds/ MessageParser.java
- 쓰는 스키마 (1): schema:governance/workflows/ approvalOutcome.json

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

## OwnerCascade.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/impl/ SetApprovalAssigneesImpl.java
- 이 파일이 씀 (2): service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:entity/domains/ domain.json; schema:type/ entityReference.json, include.json

## RecordVotedApprovalImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/impl/ ApprovalTaskCompletionValidator.java
- 이 파일이 씀 (6): service:governance/approval/ ChangeRequestRun.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalOutcomeRecorder.java; service:tasks/ TaskReviewVotes.java
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## ResolveHeldChangeImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/ UserApprovalTask.java
- 이 파일이 씀 (5): service:governance/approval/ ChangeApplyService.java, ChangeRequestRun.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java
- 쓰는 스키마 (1): schema:governance/changeRequest/ changeRequest.json

## SetApprovalAssigneesImpl.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (17): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/userTask/impl/ OwnerCascade.java; service:jdbi3/ EntityRepository.java, ListFilter.java, TaskRepository.java, UserRepository.java; service:resources/feeds/ MessageParser.java; service:tasks/ TaskWorkflowLifecycleResolver.java; service:util/ EntityUtil.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (9): schema:entity/classification/ classification.json, tag.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:entity/tasks/ task.json; schema:entity/teams/ team.json, user.json; schema:type/ entityReference.json, include.json

## SetCandidateUsersImpl.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (4): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
