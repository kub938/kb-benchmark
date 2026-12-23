# openmetadata-service/src/main/java/org/openmetadata/service/events/lifecycle

엔티티 생성, 수정, 삭제 이벤트를 핸들러에 전달한다. EntityLifecycleEventDispatcher 가 분배하고 OrderedLaneExecutor 가 엔티티별 순서를 지키며 비동기로 실행한다.

## EntityLifecycleEventDispatcher.java
- 이 파일을 씀 (12): service:/ Entity.java, OpenMetadataApplication.java; service:jdbi3/ DataProductRepository.java, EntityRepository.java, IngestionPipelineRepository.java, MetricGroupRepository.java, MetricRepository.java, TestCaseRepository.java, TestSuiteRepository.java; service:search/ SearchRepository.java; service:search/vector/ ElasticSearchVectorService.java, OpenSearchVectorService.java
- 이 파일이 씀 (9): service:events/lifecycle/ EntityLifecycleEventHandler.java, EntityUpdateContext.java, OrderedLaneExecutor.java, OrderedLaneTask.java; service:search/ SearchIndexRetryQueue.java; service:security/policyevaluator/ SubjectContext.java; service:util/ PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:type/ changeEventType.json, entityHistory.json, entityReference.json

## EntityLifecycleEventHandler.java
- 이 파일을 씀 (5): service:events/lifecycle/ EntityLifecycleEventDispatcher.java; service:events/lifecycle/handlers/ DomainSyncHandler.java, SearchIndexHandler.java; service:jdbi3/ TestSuiteRepository.java; service:search/vector/ VectorEmbeddingHandler.java
- 이 파일이 씀 (3): service:events/lifecycle/ EntityUpdateContext.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:type/ changeEventType.json, entityHistory.json, entityReference.json

## EntityUpdateContext.java
- 이 파일을 씀 (4): service:events/lifecycle/ EntityLifecycleEventDispatcher.java, EntityLifecycleEventHandler.java; service:events/lifecycle/handlers/ SearchIndexHandler.java; service:jdbi3/ TestCaseRepository.java

## OrderedLaneExecutor.java
- 이 파일을 씀 (2): service:events/lifecycle/ EntityLifecycleEventDispatcher.java, OrderedLaneTask.java
- 이 파일이 씀 (1): service:events/lifecycle/ OrderedLaneTask.java

## OrderedLaneTask.java
- 이 파일을 씀 (2): service:events/lifecycle/ EntityLifecycleEventDispatcher.java, OrderedLaneExecutor.java
- 이 파일이 씀 (1): service:events/lifecycle/ OrderedLaneExecutor.java
