# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/dataRetention

데이터 보존(DataRetention) 앱. DataRetention 이 오래된 변경 이벤트, 워크플로 실행 기록, 활동 스레드, 고아 관계를 지우고 BatchDrain 이 배치 삭제를 반복한다.

## BatchDrain.java
- 이 파일을 씀 (1): service:apps/bundles/dataRetention/ DataRetention.java

## DataRetention.java
- 이 파일을 씀 (1): service:apps/bundles/dataRetention/ DataRetentionExtensionRegistry.java
- 이 파일이 씀 (24): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/ AbstractNativeApplication.java; service:apps/bundles/dataRetention/ BatchDrain.java, DataRetentionExtensionRegistry.java, RetentionStep.java, WorkflowRunRetention.java; service:apps/scheduler/ OmAppJobListener.java; service:jdbi3/ ActivityStreamRepository.java, CollectionDAO.java, EntityTimeSeriesDAO.java, WorkflowDocStoreDAOs.java, ActivityAuditDAOs.java, AiGovernanceDAOs.java, EventSubscriptionDAOs.java, TimeSeriesDAOs.java; service:search/ SearchRepository.java; service:socket/ WebSocketManager.java; service:util/ EntityRelationshipCleanupUtil.java, OrphanIngestionPipelineCleanup.java, OrphanTestCaseCleanup.java, OrphanTestCaseRelationshipCleanup.java, TagUsageCleanup.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/applications/ app.json, appRunRecord.json; schema:entity/applications/configuration/internal/ dataRetentionConfiguration.json; schema:system/ eventPublisherJob.json, indexingError.json

## DataRetentionExtension.java
- 이 파일을 씀 (1): service:apps/bundles/dataRetention/ DataRetentionExtensionRegistry.java
- 이 파일이 씀 (1): service:apps/bundles/dataRetention/ RetentionStep.java
- 쓰는 스키마 (1): schema:entity/applications/configuration/internal/ dataRetentionConfiguration.json

## DataRetentionExtensionRegistry.java
- 이 파일을 씀 (1): service:apps/bundles/dataRetention/ DataRetention.java
- 이 파일이 씀 (3): service:apps/bundles/dataRetention/ DataRetention.java, DataRetentionExtension.java, RetentionStep.java
- 쓰는 스키마 (1): schema:entity/applications/configuration/internal/ dataRetentionConfiguration.json

## RetentionStep.java
- 이 파일을 씀 (3): service:apps/bundles/dataRetention/ DataRetention.java, DataRetentionExtension.java, DataRetentionExtensionRegistry.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## WorkflowRunRetention.java
- 이 파일을 씀 (1): service:apps/bundles/dataRetention/ DataRetention.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ WorkflowDocStoreDAOs.java
- 쓰는 스키마 (1): schema:governance/workflows/ workflowInstance.json
