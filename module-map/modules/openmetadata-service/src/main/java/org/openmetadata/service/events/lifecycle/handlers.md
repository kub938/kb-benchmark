# openmetadata-service/src/main/java/org/openmetadata/service/events/lifecycle/handlers

엔티티 생명주기 핸들러. SearchIndexHandler 가 검색 문서를 갱신하고 DomainSyncHandler 가 도메인을 동기화하며 IncidentTcrsSyncHandler 가 인시던트 상태를 옮긴다.

## DomainSyncHandler.java
- 이 파일을 씀 (1): service:/ Entity.java
- 이 파일이 씀 (6): service:/ Entity.java; service:events/lifecycle/ EntityLifecycleEventHandler.java; service:jdbi3/ AnnouncementRepository.java, TaskRepository.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:type/ changeEventType.json, entityHistory.json, entityReference.json

## IncidentTcrsSyncHandler.java
- 이 파일을 씀 (1): service:jdbi3/ TaskRepository.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ TestCaseRepository.java, TestCaseResolutionStatusRepository.java; service:tasks/ IncidentWorkflowStages.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:entity/tasks/ task.json; schema:entity/teams/ user.json; schema:tests/ assigned.json, resolved.json, testCaseResolutionStatus.json; schema:type/ entityReference.json, include.json, testCaseResolutionPayload.json

## SearchIndexHandler.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (6): service:events/lifecycle/ EntityLifecycleEventHandler.java, EntityUpdateContext.java; service:search/ SearchIndexRetryQueue.java, SearchRepository.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:type/ entityHistory.json, entityReference.json
