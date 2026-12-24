# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/util

승인 주기의 변경 내역 유틸리티. ApprovalCycleHistory, ApprovalCycleDiff 가 검토 범위의 버전 변경을 계산하고, ChangePreviewUtils 가 proposedChanges 미리보기를 만든다.

## ApprovalCycle.java
- 이 파일을 씀 (4): service:governance/workflows/ WorkflowHandler.java; service:governance/workflows/elements/nodes/automatedTask/impl/ RollbackEntityImpl.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/util/ ApprovalCycleHistory.java
- 이 파일이 씀 (3): service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## ApprovalCycleDiff.java
- 이 파일을 씀 (1): service:governance/workflows/util/ ApprovalCycleHistory.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/approval/ ApprovalGate.java, MutationOps.java, MutationPlanner.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ entityHistory.json

## ApprovalCycleHistory.java
- 이 파일을 씀 (3): service:governance/workflows/ TriggeringChange.java; service:governance/workflows/elements/nodes/automatedTask/impl/ RollbackEntityImpl.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java, PreconditionFailedException.java; service:governance/approval/ ApprovalGate.java, GovernanceApprovalRegistry.java; service:governance/workflows/ Workflow.java, WorkflowEventConsumer.java, WorkflowVariableHandler.java; service:governance/workflows/util/ ApprovalCycle.java, ApprovalCycleDiff.java, ApprovedBaseline.java; service:jdbi3/ EntityRepository.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityHistory.json, include.json

## ApprovedBaseline.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/automatedTask/impl/ RollbackEntityImpl.java; service:governance/workflows/util/ ApprovalCycleHistory.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/ EntityStatusAdapter.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:type/ entityHistory.json, entityReference.json, status.json

## ChangePreviewUtils.java
- 이 파일을 씀 (4): service:governance/approval/ ApprovalDecisionService.java, ChangeRequestTasks.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:resources/tasks/ TaskResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:resources/ai/ AISkillVisibility.java; service:secrets/masker/ McpServerMasker.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/ai/ aiSkill.json, mcpServer.json; schema:type/ entityHistory.json, entityReference.json, include.json

## FieldChangeValueExtractor.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/impl/ CheckChangeDescriptionTaskImpl.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ entityHistory.json
