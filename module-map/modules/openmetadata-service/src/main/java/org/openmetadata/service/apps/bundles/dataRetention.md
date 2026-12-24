# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/dataRetention

DataRetention 앱. 오래된 변경 이벤트, 활동 스레드, 고아 관계와 태그 사용, 테스트 케이스와 결과 등을 정리한다.

## DataRetention.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/ AbstractNativeApplication.java; service:apps/scheduler/ OmAppJobListener.java; service:jdbi3/ CollectionDAO.java, EntityTimeSeriesDAO.java, FeedRepository.java; service:search/ SearchRepository.java; service:socket/ WebSocketManager.java; service:util/ EntityRelationshipCleanupUtil.java, OrphanIngestionPipelineCleanup.java, OrphanTestCaseCleanup.java, OrphanTestCaseRelationshipCleanup.java, TagUsageCleanup.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/applications/ app.json, appRunRecord.json; schema:entity/applications/configuration/internal/ dataRetentionConfiguration.json; schema:system/ eventPublisherJob.json, indexingError.json
