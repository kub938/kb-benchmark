# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/automatedTask/impl

워크플로 자동 작업 노드 구현. SetEntityAttributeImpl, CheckEntityAttributesImpl, RollbackEntityImpl 등이 엔티티를 수정·검사하고 BatchEntities, BatchParallelism 이 배치를 병렬 처리한다.

## ApplyRecognizerFeedbackImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java
- 이 파일이 씀 (6): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ RecognizerFeedbackRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ recognizerFeedback.json

## BatchEntities.java
- 이 파일을 씀 (6): service:governance/workflows/elements/nodes/automatedTask/impl/ CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, RollbackEntityImpl.java, SetEntityAttributeImpl.java, SetEntityCertificationImpl.java, SetGlossaryTermStatusImpl.java
- 이 파일이 씀 (3): service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/impl/ BatchParallelism.java

## BatchParallelism.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/impl/ BatchEntities.java
- 이 파일이 씀 (2): service:/ OpenMetadataApplicationConfigHolder.java; service:util/ PerRequestContextCleaner.java

## CheckChangeDescriptionTaskImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ CheckChangeDescriptionTask.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/approval/ ChangeRequestRun.java, ChangeRequestService.java; service:governance/workflows/ TriggeringChange.java, Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/impl/ BatchEntities.java; service:governance/workflows/util/ FieldChangeValueExtractor.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityHistory.json, include.json

## CheckEntityAttributesImpl.java
- 이 파일을 씀 (3): service:governance/workflows/ EntityStatusWorkflows.java; service:governance/workflows/elements/nodes/automatedTask/ CheckEntityAttributesTask.java; service:governance/workflows/metadata/ MetadataCollectionService.java
- 이 파일이 씀 (10): service:/ Entity.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/impl/ BatchEntities.java; service:resources/feeds/ MessageParser.java; service:rules/ RuleEngine.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityRelationship.json, include.json

## CollectMetadataImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ CollectMetadataTask.java
- 이 파일이 씀 (8): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ TaskRepository.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:governance/workflows/elements/nodes/automatedTask/ collectMetadataTask.json; schema:type/ include.json, metadataCompletionPayload.json

## DataCompletenessImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ DataCompletenessTask.java
- 이 파일이 씀 (7): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ include.json

## RejectRecognizerFeedbackImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ RejectRecognizerFeedbackTask.java
- 이 파일이 씀 (6): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ RecognizerFeedbackRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ recognizerFeedback.json

## RollbackEntityImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ RollbackEntityTask.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ PreconditionFailedException.java; service:governance/ EntityStatusAdapter.java; service:governance/approval/ ChangeRequestRun.java, MutationPlanner.java; service:governance/workflows/ TriggeringChange.java, Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/impl/ BatchEntities.java; service:governance/workflows/util/ ApprovalCycle.java, ApprovalCycleHistory.java, ApprovedBaseline.java; service:jdbi3/ EntityRepository.java, TaskRepository.java; service:resources/feeds/ MessageParser.java; service:security/ ChangeActor.java; service:util/ EntityETag.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/tasks/ task.json; schema:type/ entityHistory.json, include.json, status.json

## SetEntityAttributeImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ SetEntityAttributeTask.java
- 이 파일이 씀 (16): service:/ Entity.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, EntityStatusWorkflows.java, Workflow.java, WorkflowEventConsumer.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/impl/ BatchEntities.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ AISkillRepository.java, TaskRepository.java, EntityRepository.java; service:resources/feeds/ MessageParser.java; service:util/ EntityFieldUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ include.json

## SetEntityCertificationImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ SetEntityCertificationTask.java
- 이 파일이 씀 (10): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowEventConsumer.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/impl/ BatchEntities.java; service:jdbi3/ EntityRepository.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:type/ assetCertification.json, include.json, tagLabel.json

## SetGlossaryTermStatusImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ SetGlossaryTermStatusTask.java
- 이 파일이 씀 (11): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowEventConsumer.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/impl/ BatchEntities.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:jdbi3/ GlossaryTermRepository.java, EntityRepository.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/data/ glossaryTerm.json; schema:type/ include.json, status.json
