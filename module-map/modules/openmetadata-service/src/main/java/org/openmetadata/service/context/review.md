# openmetadata-service/src/main/java/org/openmetadata/service/context/review

Context 메모리 충돌 검토. MemoryConflictResolution 이 검토 작업의 결정을 적용하고, MemoryConflictReviewTasks 가 검토 작업을 열고 닫으며, ExtractedMemoryApprover 가 추출된 메모리를 승인한다.

## ExtractedMemoryApprover.java
- 이 파일을 씀 (1): service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (12): service:context/center/ MemoryReviewHolds.java; service:context/review/ GuardedMemoryPatch.java, MemoryChange.java, MemoryConflictDecision.java; service:exception/ EntityNotFoundException.java, PreconditionFailedException.java; service:governance/workflows/ WorkflowEventConsumer.java; service:jdbi3/ ContextMemoryRepository.java; service:resources/context/ ContextMemoryVisibility.java, ContextMemoryWriteAccess.java; service:security/ AuthorizationException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:api/context/ extractedMemoryApproval.json; schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:type/ changeSummaryMap.json, entityReference.json, memoryConflictReviewResolution.json

## GuardedMemoryPatch.java
- 이 파일을 씀 (3): service:context/review/ ExtractedMemoryApprover.java, MemoryConflictResolution.java, MemoryEvidenceHolds.java
- 이 파일이 씀 (7): service:/ Entity.java; service:context/review/ MemoryChange.java; service:exception/ PreconditionFailedException.java; service:jdbi3/ ContextMemoryRepository.java; service:util/ EntityETag.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ changeSummaryMap.json

## MemoryChange.java
- 이 파일을 씀 (5): service:context/review/ ExtractedMemoryApprover.java, GuardedMemoryPatch.java, MemoryConflictDecision.java, MemoryConflictResolution.java, MemoryEvidenceHolds.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## MemoryConflictDecision.java
- 이 파일을 씀 (2): service:context/review/ ExtractedMemoryApprover.java, MemoryConflictResolution.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/review/ MemoryChange.java; service:exception/ PreconditionFailedException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:type/ entityReference.json, memoryConflictReviewResolution.json

## MemoryConflictResolution.java
- 이 파일을 씀 (3): service:context/review/ MemoryConflictReviewTasks.java; service:resources/tasks/ TaskResource.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ ArchivedWithSources.java; service:context/review/ GuardedMemoryPatch.java, MemoryChange.java, MemoryConflictDecision.java, MemoryConflictReviewTasks.java; service:exception/ EntityNotFoundException.java, PreconditionFailedException.java, TaskStateConflictException.java; service:governance/workflows/ WorkflowEventConsumer.java; service:jdbi3/ ContextMemoryRepository.java; service:resources/context/ ContextMemoryVisibility.java; service:security/ AuthorizationException.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/tasks/ task.json; schema:type/ changeSummaryMap.json, entityReference.json, include.json, memoryConflictReviewPayload.json, memoryConflictReviewResolution.json

## MemoryConflictReviewTasks.java
- 이 파일을 씀 (2): service:context/review/ MemoryConflictResolution.java; service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/review/ MemoryConflictResolution.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/ WorkflowEventConsumer.java; service:jdbi3/ ContextMemoryRepository.java, TaskRepository.java; service:util/ RestUtil.java, WebsocketNotificationHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/tasks/ task.json; schema:type/ changeEventType.json, changeSummaryMap.json, entityReference.json, include.json, memoryConflictReviewPayload.json

## MemoryEvidenceHolds.java
- 이 파일을 씀 (2): service:jdbi3/ ContextMemoryRepository.java, QueryRepository.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/review/ GuardedMemoryPatch.java, MemoryChange.java; service:exception/ EntityNotFoundException.java, PreconditionFailedException.java; service:governance/workflows/ WorkflowEventConsumer.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/data/ query.json; schema:type/ changeSummaryMap.json, entityReference.json, entityRelationship.json, include.json
