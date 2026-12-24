# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/flowable/builders

Flowable BPMN 요소 빌더. ServiceTask, UserTask, CallActivity, 게이트웨이, 시작과 종료 이벤트, 시그널, 리스너, 필드 확장을 만드는 build 를 제공한다.

## CallActivityBuilder.java
- 이 파일을 씀 (3): service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java
- 이 파일이 씀 (1): service:governance/workflows/flowable/builders/ FlowableElementBuilder.java

## EndEventBuilder.java
- 이 파일을 씀 (19): service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java, CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, CollectMetadataTask.java, DataCompletenessTask.java, RejectRecognizerFeedbackTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java, SinkTask.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppTask.java; service:governance/workflows/elements/nodes/endEvent/ EndEvent.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java
- 이 파일이 씀 (1): service:governance/workflows/flowable/builders/ FlowableElementBuilder.java

## ExclusiveGatewayBuilder.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (1): service:governance/workflows/flowable/builders/ FlowableElementBuilder.java

## FieldExtensionBuilder.java
- 이 파일을 씀 (18): service:governance/workflows/ BatchExecutionPlan.java; service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java, CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, CollectMetadataTask.java, DataCompletenessTask.java, RejectRecognizerFeedbackTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java, SinkTask.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppTask.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, PeriodicBatchEntityTrigger.java

## FlowableElementBuilder.java
- 이 파일을 씀 (30): service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java, CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, CollectMetadataTask.java, DataCompletenessTask.java, RejectRecognizerFeedbackTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java, SinkTask.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppTask.java; service:governance/workflows/elements/nodes/endEvent/ EndEvent.java; service:governance/workflows/elements/nodes/gateway/ ParallelGateway.java; service:governance/workflows/elements/nodes/startEvent/ StartEvent.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java; service:governance/workflows/flowable/builders/ CallActivityBuilder.java, EndEventBuilder.java, ExclusiveGatewayBuilder.java, IntermediateCatchEventBuilder.java, ParallelGatewayBuilder.java, ServiceTaskBuilder.java, StartEventBuilder.java, SubProcessBuilder.java, UserTaskBuilder.java

## FlowableListenerBuilder.java
- 이 파일을 씀 (5): service:governance/workflows/ SubWorkflowFailureListener.java; service:governance/workflows/elements/ NodeInterface.java, TriggerInterface.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java

## IntermediateCatchEventBuilder.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:governance/workflows/flowable/builders/ FlowableElementBuilder.java

## MultiInstanceLoopCharacteristicsBuilder.java
- 이 파일을 씀 (1): service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java

## ParallelGatewayBuilder.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/gateway/ ParallelGateway.java
- 이 파일이 씀 (1): service:governance/workflows/flowable/builders/ FlowableElementBuilder.java

## ServiceTaskBuilder.java
- 이 파일을 씀 (17): service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java, CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, CollectMetadataTask.java, DataCompletenessTask.java, RejectRecognizerFeedbackTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java, SinkTask.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppTask.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, PeriodicBatchEntityTrigger.java
- 이 파일이 씀 (1): service:governance/workflows/flowable/builders/ FlowableElementBuilder.java

## SignalBuilder.java
- 이 파일을 씀 (1): service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java

## StartEventBuilder.java
- 이 파일을 씀 (19): service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java, CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, CollectMetadataTask.java, DataCompletenessTask.java, RejectRecognizerFeedbackTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java, SinkTask.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppTask.java; service:governance/workflows/elements/nodes/startEvent/ StartEvent.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, NoOpTrigger.java, PeriodicBatchEntityTrigger.java
- 이 파일이 씀 (1): service:governance/workflows/flowable/builders/ FlowableElementBuilder.java

## SubProcessBuilder.java
- 이 파일을 씀 (15): service:governance/workflows/elements/nodes/automatedTask/ ApplyRecognizerFeedbackTask.java, CheckChangeDescriptionTask.java, CheckEntityAttributesTask.java, CollectMetadataTask.java, DataCompletenessTask.java, RejectRecognizerFeedbackTask.java, RollbackEntityTask.java, SetEntityAttributeTask.java, SetEntityCertificationTask.java, SetGlossaryTermStatusTask.java, SinkTask.java; service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline/ CreateAndRunIngestionPipelineTask.java; service:governance/workflows/elements/nodes/automatedTask/runApp/ RunAppTask.java; service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (1): service:governance/workflows/flowable/builders/ FlowableElementBuilder.java

## UserTaskBuilder.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateRecognizerFeedbackApprovalTask.java, UserApprovalTask.java
- 이 파일이 씀 (1): service:governance/workflows/flowable/builders/ FlowableElementBuilder.java
