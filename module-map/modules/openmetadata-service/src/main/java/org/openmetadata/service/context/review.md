# openmetadata-service/src/main/java/org/openmetadata/service/context/review

메모리 충돌 검토. MemoryConflictReviewTasks 가 분쟁 중인 Draft 메모리의 검토 태스크를 관리하고 MemoryConflictResolution, MemoryConflictDecision 이 결정을 반영하며 MemoryEvidenceHolds 가 근거 쿼리 폐기 시 보류한다.

## GuardedMemoryPatch.java
- 이 파일을 씀 (2): service:context/review/ MemoryConflictResolution.java, MemoryEvidenceHolds.java
- 이 파일이 씀 (7): service:/ Entity.java; service:context/review/ MemoryChange.java; service:exception/ PreconditionFailedException.java; service:jdbi3/ ContextMemoryRepository.java; service:util/ EntityETag.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ changeSummaryMap.json

## MemoryChange.java
- 이 파일을 씀 (4): service:context/review/ GuardedMemoryPatch.java, MemoryConflictDecision.java, MemoryConflictResolution.java, MemoryEvidenceHolds.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## MemoryConflictDecision.java
- 이 파일을 씀 (1): service:context/review/ MemoryConflictResolution.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/review/ MemoryChange.java; service:exception/ PreconditionFailedException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:type/ entityReference.json, memoryConflictReviewResolution.json

## MemoryConflictResolution.java
- 이 파일을 씀 (3): service:context/review/ MemoryConflictReviewTasks.java; service:resources/tasks/ TaskResource.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (18): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/review/ GuardedMemoryPatch.java, MemoryChange.java, MemoryConflictDecision.java, MemoryConflictReviewTasks.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/ WorkflowEventConsumer.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; service:resources/context/ ContextMemoryVisibility.java; service:security/ AuthorizationException.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/tasks/ task.json; schema:type/ changeSummaryMap.json, entityReference.json, include.json, memoryConflictReviewPayload.json, memoryConflictReviewResolution.json

## MemoryConflictReviewTasks.java
- 이 파일을 씀 (2): service:context/review/ MemoryConflictResolution.java; service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/review/ MemoryConflictResolution.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/ WorkflowEventConsumer.java; service:jdbi3/ TaskRepository.java; service:util/ RestUtil.java, WebsocketNotificationHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/tasks/ task.json; schema:type/ changeEventType.json, changeSummaryMap.json, entityReference.json, include.json, memoryConflictReviewPayload.json

## MemoryEvidenceHolds.java
- 이 파일을 씀 (2): service:jdbi3/ ContextMemoryRepository.java, QueryRepository.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/review/ GuardedMemoryPatch.java, MemoryChange.java; service:exception/ EntityNotFoundException.java, PreconditionFailedException.java; service:governance/workflows/ WorkflowEventConsumer.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/data/ query.json; schema:type/ changeSummaryMap.json, entityReference.json, entityRelationship.json, include.json
