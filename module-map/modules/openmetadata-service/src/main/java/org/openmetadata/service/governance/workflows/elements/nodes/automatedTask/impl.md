# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/automatedTask/impl

자동 실행 노드의 Flowable 구현체. SetEntityAttributeImpl, RollbackEntityImpl, DataCompletenessImpl, CheckEntityAttributesImpl 등이 execute 에서 실제 작업을 한다.

## ApplyRecognizerFeedbackImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java
- 이 파일이 씀 (6): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ RecognizerFeedbackRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ recognizerFeedback.json

## CheckChangeDescriptionTaskImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ CheckChangeDescriptionTask.java
- 이 파일이 씀 (8): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/util/ FieldChangeValueExtractor.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityHistory.json, include.json

## CheckEntityAttributesImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ CheckEntityAttributesTask.java
- 이 파일이 씀 (8): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:resources/feeds/ MessageParser.java; service:rules/ RuleEngine.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityRelationship.json, include.json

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
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/ Workflow.java, WorkflowVariableHandler.java; service:jdbi3/ EntityRepository.java; service:resources/feeds/ MessageParser.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:type/ entityHistory.json, entityReference.json, include.json, status.json

## SetEntityAttributeImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ SetEntityAttributeTask.java
- 이 파일이 씀 (6): service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:resources/feeds/ MessageParser.java; service:util/ EntityFieldUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ include.json

## SetEntityCertificationImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ SetEntityCertificationTask.java
- 이 파일이 씀 (8): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ EntityRepository.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:type/ assetCertification.json, include.json, tagLabel.json

## SetGlossaryTermStatusImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ SetGlossaryTermStatusTask.java
- 이 파일이 씀 (7): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:jdbi3/ GlossaryTermRepository.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/data/ glossaryTerm.json; schema:type/ include.json, status.json
