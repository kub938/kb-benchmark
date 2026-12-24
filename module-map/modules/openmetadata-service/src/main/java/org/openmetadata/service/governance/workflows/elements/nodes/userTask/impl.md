# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/userTask/impl

승인 사용자 태스크 구현. AssigneeRule, ApprovalAssigneeRules, SetApprovalAssigneesImpl 이 승인자를 정하고, ApprovalOutcomeRecorder 가 투표 결과를 기록한다.

## ApprovalAssigneeRules.java
- 이 파일을 씀 (3): service:governance/workflows/ ApprovalStepRuntime.java; service:governance/workflows/elements/nodes/userTask/impl/ SetApprovalAssigneesImpl.java; service:tasks/ DerivedAssignees.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/elements/nodes/userTask/impl/ AssigneeRule.java, OwnerCascade.java; service:jdbi3/ EntityRepository.java, ListFilter.java, UserRepository.java; service:resources/feeds/ MessageParser.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (8): schema:entity/classification/ classification.json, tag.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:entity/teams/ team.json, user.json; schema:type/ entityReference.json, include.json

## ApprovalOutcomeRecorder.java
- 이 파일을 씀 (3): service:governance/approval/ ChangeRequestService.java; service:governance/workflows/elements/nodes/userTask/impl/ AutoApproveServiceTaskImpl.java, RecordVotedApprovalImpl.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/approval/ ChangeApplyService.java, ChangeRequestRun.java; service:governance/workflows/ WorkflowHandler.java; service:jdbi3/ TaskRepository.java, WorkflowInstanceRepository.java
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:governance/workflows/ approvalOutcome.json

## ApprovalTaskCompletionValidator.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (2): service:governance/workflows/ WorkflowHandler.java; service:governance/workflows/elements/nodes/userTask/impl/ RecordVotedApprovalImpl.java

## AssigneeRule.java
- 이 파일을 씀 (4): service:governance/workflows/ ApprovalStepRuntime.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalAssigneeRules.java, SetApprovalAssigneesImpl.java; service:tasks/ DerivedAssignees.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## AutoApproveServiceTaskImpl.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (10): service:governance/approval/ ApprovalDecisionService.java, ChangeRequestRun.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalOutcomeRecorder.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:governance/workflows/ approvalOutcome.json; schema:type/ include.json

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
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/impl/ ApprovalAssigneeRules.java
- 이 파일이 씀 (2): service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:entity/domains/ domain.json; schema:type/ entityReference.json, include.json

## RecordVotedApprovalImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/impl/ ApprovalTaskCompletionValidator.java
- 이 파일이 씀 (7): service:governance/approval/ ChangeRequestRun.java; service:governance/workflows/ ApprovalStepRuntime.java, Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalOutcomeRecorder.java; service:tasks/ TaskReviewVotes.java
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:governance/workflows/ approvalOutcome.json

## ResolveHeldChangeImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/userTask/ UserApprovalTask.java
- 이 파일이 씀 (5): service:governance/approval/ ChangeApplyService.java, ChangeRequestRun.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java
- 쓰는 스키마 (1): schema:governance/changeRequest/ changeRequest.json

## SetApprovalAssigneesImpl.java
- 이 파일을 씀 (3): service:governance/workflows/ ApprovalStepRuntime.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (14): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalAssigneeRules.java, AssigneeRule.java; service:jdbi3/ TaskRepository.java, EntityRepository.java; service:resources/feeds/ MessageParser.java; service:tasks/ TaskWorkflowLifecycleResolver.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:type/ entityReference.json

## SetCandidateUsersImpl.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (4): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
