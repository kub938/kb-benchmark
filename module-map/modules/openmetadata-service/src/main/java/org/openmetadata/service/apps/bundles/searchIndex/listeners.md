# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/searchIndex/listeners

재색인 진행 리스너. LoggingProgressListener 는 로그로, QuartzProgressListener 는 Quartz 작업 상태로, SlackProgressListener 는 Slack 으로 알린다.

## LoggingProgressListener.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ ReindexingOrchestrator.java
- 이 파일이 씀 (4): service:apps/bundles/searchIndex/ ReindexingConfiguration.java, ReindexingJobContext.java, ReindexingJobLogger.java, ReindexingProgressListener.java
- 쓰는 스키마 (2): schema:system/ eventPublisherJob.json, indexingError.json

## QuartzProgressListener.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ QuartzOrchestratorContext.java
- 이 파일이 씀 (8): service:apps/bundles/searchIndex/ QuartzOrchestratorContext.java, ReindexingConfiguration.java, ReindexingJobContext.java, ReindexingProgressListener.java; service:apps/bundles/searchIndex/distributed/ DistributedJobContext.java; service:apps/scheduler/ OmAppJobListener.java; service:socket/ WebSocketManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/applications/ app.json, appRunRecord.json; schema:system/ eventPublisherJob.json, indexingError.json

## SlackProgressListener.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/ ReindexingOrchestrator.java
- 이 파일이 씀 (4): service:apps/bundles/searchIndex/ ReindexingConfiguration.java, ReindexingJobContext.java, ReindexingProgressListener.java, SlackWebApiClient.java
- 쓰는 스키마 (2): schema:system/ eventPublisherJob.json, indexingError.json
