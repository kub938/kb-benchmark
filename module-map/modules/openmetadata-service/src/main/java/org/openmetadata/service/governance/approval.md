# openmetadata-service/src/main/java/org/openmetadata/service/governance/approval

변경 요청 승인 거버넌스. ApprovalGate 가 승인 대상 편집을 가로채고 ChangeRequestService 가 변경 요청을 관리하며 ApprovalDecisionService, ChangeApplyService 가 결정 기록과 반영을 맡는다.

## ApprovalDecisionService.java
- 이 파일을 씀 (6): service:governance/approval/ ChangeApplyService.java; service:governance/workflows/elements/nodes/userTask/ UserApprovalTask.java; service:governance/workflows/elements/nodes/userTask/impl/ AutoApproveServiceTaskImpl.java; service:jdbi3/ WorkflowDefinitionRepository.java; service:tasks/ DerivedAssigneeRefresh.java, TaskWorkflowHandler.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/approval/ ChangeApplyService.java, ChangeRequestReview.java, ChangeRequestService.java, ChangeRequestTasks.java, ChangeSelection.java, MutationPlanner.java, ReviewDisagreement.java; service:governance/workflows/ WorkflowEventConsumer.java; service:governance/workflows/util/ ChangePreviewUtils.java; service:jdbi3/ EntityRepository.java; service:security/ ImpersonationContext.java; service:util/ PostCommitActionQueue.java
- 쓰는 스키마 (6): schema:entity/tasks/ task.json; schema:governance/changeRequest/ approvalDecision.json, changeRequest.json, changeRevision.json, mutationOp.json; schema:type/ include.json

## ApprovalGate.java
- 이 파일을 씀 (20): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:governance/approval/ GovernanceApprovalRegistry.java; service:governance/workflows/util/ ApprovalCycleDiff.java, ApprovalCycleHistory.java; service:jdbi3/ AIApplicationConsumerRepository.java, AIApplicationRepository.java, AISkillRepository.java, AssetEditService.java, DataProductRepository.java, DomainRepository.java, EntityPatchBatch.java, EntityRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, MetricGroupRepository.java, MetricRepository.java; service:resources/ EntityResource.java; service:resources/domains/ DataProductResource.java, DomainResource.java; service:resources/glossary/ GlossaryTermResource.java
- 이 파일이 씀 (24): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/ EntityStatusAdapter.java, EntityLifecycle.java; service:governance/approval/ ApprovedApplication.java, ChangeApplyService.java, ChangeRequestMetrics.java, ChangeRequestService.java, ChangeSelection.java, GovernanceApprovalRegistry.java, MutationOps.java, MutationPlanner.java, StagedChange.java; service:governance/workflows/ WorkflowEventConsumer.java; service:governance/workflows/elements/triggers/ WorkflowTriggerFilters.java; service:jdbi3/ EntityRepository.java; service:resources/tags/ TagLabelUtil.java; service:security/ ChangeActor.java; service:util/ EntityUtil.java, FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, OntologyDefinition.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:governance/changeRequest/ changeRequest.json, mutationOp.json; schema:type/ bulkOperationResult.json, entityHistory.json, entityReference.json, include.json, tagLabel.json

## ApprovedApplication.java
- 이 파일을 씀 (3): service:governance/approval/ ApprovalGate.java, ChangeApplyService.java; service:jdbi3/ EntityRepository.java

## ChangeApplyService.java
- 이 파일을 씀 (6): service:governance/approval/ ApprovalDecisionService.java, ApprovalGate.java, ChangeRequestRecoveryScheduler.java, ChangeRequestService.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalOutcomeRecorder.java, ResolveHeldChangeImpl.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:cache/ EntityCacheBypass.java; service:exception/ EntityNotFoundException.java; service:governance/approval/ ApprovalDecisionService.java, ApprovedApplication.java, ChangeRequestLifecycle.java, ChangeRequestService.java, ChangeSelection.java, MutationPlanner.java; service:governance/workflows/ RegistryReviewNotes.java; service:jdbi3/ EntityRepository.java; service:util/ FreshReadScope.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:governance/changeRequest/ approvalDecision.json, changeApplication.json, changeLifecycleEvent.json, changeRequest.json, changeRevision.json, mutationOp.json; schema:type/ include.json, status.json

## ChangeNames.java
- 이 파일을 씀 (1): service:governance/approval/ ChangeSelection.java
- 이 파일이 씀 (2): service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:governance/changeRequest/ mutationOp.json; schema:type/ entityReference.json, include.json

## ChangeRequestDelivery.java
- 이 파일을 씀 (2): service:governance/approval/ ChangeRequestRecoveryScheduler.java, ChangeRequestService.java
- 이 파일이 씀 (9): service:/ Entity.java; service:governance/approval/ ChangeRequestKeys.java, ChangeRequestMetrics.java, ChangeRequestService.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ GovernanceDAOs.java; service:resources/feeds/ MessageParser.java
- 쓰는 스키마 (3): schema:governance/changeRequest/ changeRequest.json; schema:governance/workflows/ workflowDefinition.json; schema:type/ include.json

## ChangeRequestKeys.java
- 이 파일을 씀 (5): service:governance/approval/ ChangeRequestDelivery.java, ChangeRequestService.java; service:governance/workflows/ RegistryReviewNotes.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java; service:jdbi3/ GovernanceDAOs.java
- 쓰는 스키마 (1): schema:governance/changeRequest/ changeRequest.json

## ChangeRequestLifecycle.java
- 이 파일을 씀 (2): service:governance/approval/ ChangeApplyService.java, ChangeRequestService.java
- 이 파일이 씀 (4): service:governance/approval/ ChangeRequestMetrics.java, ChangeRequestService.java; service:jdbi3/ GovernanceDAOs.java; service:util/ PostCommitActionQueue.java
- 쓰는 스키마 (2): schema:governance/changeRequest/ changeLifecycleEvent.json, changeRequest.json

## ChangeRequestMappers.java
- 이 파일을 씀 (1): service:jdbi3/ GovernanceDAOs.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:governance/changeRequest/ approvalDecision.json, changeApplication.json, changeLifecycleEvent.json, changeRequest.json, changeRevision.json

## ChangeRequestMetrics.java
- 이 파일을 씀 (5): service:governance/approval/ ApprovalGate.java, ChangeRequestDelivery.java, ChangeRequestLifecycle.java, ChangeRequestRecoveryScheduler.java, ChangeRequestService.java
- 쓰는 스키마 (1): schema:governance/changeRequest/ changeLifecycleEvent.json

## ChangeRequestRecoveryScheduler.java
- 이 파일이 씀 (4): service:governance/approval/ ChangeApplyService.java, ChangeRequestDelivery.java, ChangeRequestMetrics.java, ChangeRequestService.java
- 쓰는 스키마 (1): schema:governance/changeRequest/ changeRequest.json

## ChangeRequestReview.java
- 이 파일을 씀 (4): service:governance/approval/ ApprovalDecisionService.java; service:jdbi3/ TaskRepository.java; service:resources/tasks/ TaskResource.java; service:tasks/ TaskWorkflowHandler.java
- 쓰는 스키마 (2): schema:api/tasks/ resolveTask.json; schema:governance/changeRequest/ approvalDecision.json

## ChangeRequestRun.java
- 이 파일을 씀 (12): service:governance/workflows/ AIAssetApprovalWorkflow.java, ApprovalStepRuntime.java, RegistryReviewNotes.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CheckChangeDescriptionTaskImpl.java, RollbackEntityImpl.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalOutcomeRecorder.java, AutoApproveServiceTaskImpl.java, RecordVotedApprovalImpl.java, ResolveHeldChangeImpl.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:tasks/ DerivedAssigneeRefresh.java
- 이 파일이 씀 (2): service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java

## ChangeRequestService.java
- 이 파일을 씀 (18): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:governance/approval/ ApprovalDecisionService.java, ApprovalGate.java, ChangeApplyService.java, ChangeRequestDelivery.java, ChangeRequestLifecycle.java, ChangeRequestRecoveryScheduler.java, ChangeRequestTasks.java, ChangeRequestVisibility.java; service:governance/workflows/ WorkflowHandler.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CheckChangeDescriptionTaskImpl.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:jdbi3/ DataProductRepository.java, EntityRepository.java, WorkflowDefinitionRepository.java; service:resources/governance/ ChangeRequestResource.java, WorkflowDefinitionResource.java; service:tasks/ DerivedAssigneeRefresh.java
- 이 파일이 씀 (22): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/approval/ ChangeApplyService.java, ChangeRequestDelivery.java, ChangeRequestKeys.java, ChangeRequestLifecycle.java, ChangeRequestMetrics.java, ChangeRequestTasks.java, ChangeSelection.java, GovernanceApprovalRegistry.java, MutationOps.java, MutationPlanner.java, StagedChange.java; service:governance/workflows/ RegistryReviewNotes.java; service:governance/workflows/elements/nodes/userTask/impl/ ApprovalOutcomeRecorder.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, GovernanceDAOs.java, TaskRepository.java; service:util/ AsyncService.java, PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (12): schema:api/governance/ overrideChangeRequest.json, withdrawChangeRequest.json; schema:entity/tasks/ task.json; schema:governance/changeRequest/ approvalDecision.json, changeLifecycleEvent.json, changeRequest.json, changeRequestPreview.json, changeRevision.json, mutationOp.json; schema:governance/workflows/ workflowInstance.json; schema:type/ entityHistory.json, include.json

## ChangeRequestTasks.java
- 이 파일을 씀 (6): service:governance/approval/ ApprovalDecisionService.java, ChangeRequestService.java; service:governance/workflows/ AIAssetApprovalWorkflow.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:jdbi3/ TaskRepository.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/approval/ ChangeRequestService.java; service:governance/workflows/ WorkflowEventConsumer.java, WorkflowHandler.java; service:governance/workflows/util/ ChangePreviewUtils.java; service:jdbi3/ TaskRepository.java, EntityRepository.java; service:tasks/ TaskResolutionScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/tasks/ task.json; schema:entity/teams/ team.json; schema:governance/changeRequest/ changeRequest.json; schema:governance/workflows/ workflowInstance.json; schema:type/ entityReference.json, include.json

## ChangeRequestVisibility.java
- 이 파일을 씀 (3): service:resources/domains/ DomainResource.java; service:resources/governance/ ChangeRequestResource.java; service:resources/tasks/ TaskResource.java
- 이 파일이 씀 (13): service:/ Entity.java; service:exception/ EntityNotFoundException.java, EntityRelationshipNotFoundException.java; service:governance/approval/ ChangeRequestService.java; service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:jdbi3/ TaskRepository.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (6): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/tasks/ task.json; schema:governance/changeRequest/ changeRequest.json, changeRevision.json; schema:type/ entityReference.json, include.json

## ChangeSelection.java
- 이 파일을 씀 (5): service:governance/approval/ ApprovalDecisionService.java, ApprovalGate.java, ChangeApplyService.java, ChangeRequestService.java, ReviewDisagreement.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:governance/approval/ ChangeNames.java, MutationPlanner.java
- 쓰는 스키마 (3): schema:governance/changeRequest/ approvalDecision.json, changeRequest.json, mutationOp.json

## GovernanceApprovalRegistry.java
- 이 파일을 씀 (15): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:governance/approval/ ApprovalGate.java, ChangeRequestService.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, EntityStatusWorkflows.java, WorkflowEventConsumer.java, WorkflowRerun.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/flowable/ MainWorkflow.java; service:governance/workflows/inheritance/ InheritedChangeFanOut.java; service:governance/workflows/util/ ApprovalCycleHistory.java; service:jdbi3/ WorkflowDefinitionRepository.java; service:resources/types/ TypeResource.java
- 이 파일이 씀 (10): service:/ Entity.java; service:governance/approval/ ApprovalGate.java; service:governance/workflows/ WorkflowTriggeringBots.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, WorkflowTriggerFilters.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:util/ EntityUtil.java, PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:type/ include.json

## MutationOps.java
- 이 파일을 씀 (3): service:governance/approval/ ApprovalGate.java, ChangeRequestService.java; service:governance/workflows/util/ ApprovalCycleDiff.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/changeRequest/ mutationOp.json; schema:type/ entityHistory.json

## MutationPlanner.java
- 이 파일을 씀 (8): service:governance/approval/ ApprovalDecisionService.java, ApprovalGate.java, ChangeApplyService.java, ChangeRequestService.java, ChangeSelection.java, ReviewDisagreement.java; service:governance/workflows/elements/nodes/automatedTask/impl/ RollbackEntityImpl.java; service:governance/workflows/util/ ApprovalCycleDiff.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:governance/changeRequest/ mutationOp.json

## ReviewDisagreement.java
- 이 파일을 씀 (1): service:governance/approval/ ApprovalDecisionService.java
- 이 파일이 씀 (2): service:governance/approval/ ChangeSelection.java, MutationPlanner.java
- 쓰는 스키마 (3): schema:governance/changeRequest/ approvalDecision.json, changeRequest.json, mutationOp.json

## StagedChange.java
- 이 파일을 씀 (5): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:governance/approval/ ApprovalGate.java, ChangeRequestService.java; service:jdbi3/ DataProductRepository.java, EntityRepository.java
- 쓰는 스키마 (1): schema:governance/changeRequest/ mutationOp.json
