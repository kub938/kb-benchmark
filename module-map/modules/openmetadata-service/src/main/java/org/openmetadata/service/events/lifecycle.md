# openmetadata-service/src/main/java/org/openmetadata/service/events/lifecycle

엔티티 생명주기 이벤트 디스패처. EntityLifecycleEventDispatcher 가 생성, 수정, 삭제 이벤트를 핸들러에 전달하고, OrderedLaneExecutor 가 엔티티별 순서를 지키며 비동기로 실행한다.

## EntityLifecycleEventDispatcher.java
- 이 파일을 씀 (15): service:/ Entity.java, OpenMetadataApplication.java; service:events/lifecycle/ EntityLifecycleEventHandler.java; service:jdbi3/ ContextMemoryRepository.java, DataProductRepository.java, EntityRepository.java, IngestionPipelineRepository.java, MetricGroupRepository.java, MetricRepository.java, TestCaseRepository.java, TestSuiteRepository.java; service:search/ SearchRepository.java; service:search/vector/ AbstractVectorIndexService.java, ChildChunkAccessRefresh.java, VectorEmbeddingHandler.java
- 이 파일이 씀 (10): service:events/lifecycle/ EntityLifecycleEventHandler.java, EntityUpdateContext.java, OrderedLaneBatchTask.java, OrderedLaneExecutor.java, OrderedLaneTask.java; service:search/ SearchIndexRetryQueue.java; service:security/policyevaluator/ SubjectContext.java; service:util/ PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:type/ changeEventType.json, entityHistory.json, entityReference.json

## EntityLifecycleEventHandler.java
- 이 파일을 씀 (5): service:events/lifecycle/ EntityLifecycleEventDispatcher.java; service:events/lifecycle/handlers/ DomainSyncHandler.java, SearchIndexHandler.java; service:jdbi3/ TestSuiteRepository.java; service:search/vector/ VectorEmbeddingHandler.java
- 이 파일이 씀 (4): service:events/lifecycle/ EntityLifecycleEventDispatcher.java, EntityUpdateContext.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:type/ changeEventType.json, entityHistory.json, entityReference.json

## EntityUpdateContext.java
- 이 파일을 씀 (4): service:events/lifecycle/ EntityLifecycleEventDispatcher.java, EntityLifecycleEventHandler.java; service:events/lifecycle/handlers/ SearchIndexHandler.java; service:jdbi3/ TestCaseRepository.java

## OrderedLaneBatchTask.java
- 이 파일을 씀 (2): service:events/lifecycle/ EntityLifecycleEventDispatcher.java, OrderedLaneExecutor.java
- 이 파일이 씀 (1): service:events/lifecycle/ OrderedLaneExecutor.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## OrderedLaneExecutor.java
- 이 파일을 씀 (3): service:events/lifecycle/ EntityLifecycleEventDispatcher.java, OrderedLaneBatchTask.java, OrderedLaneTask.java
- 이 파일이 씀 (3): service:events/lifecycle/ OrderedLaneBatchTask.java, OrderedLaneTask.java; service:util/ PerRequestContextCleaner.java

## OrderedLaneTask.java
- 이 파일을 씀 (2): service:events/lifecycle/ EntityLifecycleEventDispatcher.java, OrderedLaneExecutor.java
- 이 파일이 씀 (1): service:events/lifecycle/ OrderedLaneExecutor.java
