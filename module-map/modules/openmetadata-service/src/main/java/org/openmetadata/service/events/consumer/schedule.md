# openmetadata-service/src/main/java/org/openmetadata/service/events/consumer/schedule

알림 작업 스케줄링. AlertJobs 가 Quartz 알림 작업을 만들고 지우며 EventSubscriptionScheduler 가 스케줄러를 초기화하고 AlertReconciler 가 어긋난 작업을 복구한다.

## AlertJobView.java
- 이 파일을 씀 (3): service:events/consumer/schedule/ AlertJobs.java, AlertReconciler.java, EventSubscriptionScheduler.java
- 이 파일이 씀 (2): service:events/consumer/ ConsumerJob.java; service:events/consumer/schedule/ AlertJobs.java

## AlertJobs.java
- 이 파일을 씀 (8): service:apps/ ApplicationHandler.java; service:events/consumer/ AbstractEventConsumer.java, AlertTick.java; service:events/consumer/schedule/ AlertJobView.java, AlertReconciler.java, EventSubscriptionScheduler.java; service:jdbi3/ EventSubscriptionRepository.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (6): service:events/consumer/ AlertRows.java, ConsumerJob.java; service:events/consumer/ledger/ AlertRecord.java; service:events/consumer/schedule/ AlertJobView.java, EventSubscriptionScheduler.java; service:util/ PostCommitActionQueue.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertReconciler.java
- 이 파일을 씀 (1): service:events/consumer/schedule/ EventSubscriptionScheduler.java
- 이 파일이 씀 (9): service:/ Entity.java; service:events/consumer/ AlertRows.java; service:events/consumer/ledger/ AlertRecord.java; service:events/consumer/schedule/ AlertJobView.java, AlertJobs.java, EventSubscriptionScheduler.java, ReconcileRound.java, ReconcilerMetrics.java; service:util/ PerRequestContextCleaner.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AuditLogSchedule.java
- 이 파일을 씀 (2): service:audit/ AuditLogConsumer.java; service:events/consumer/schedule/ EventSubscriptionScheduler.java
- 이 파일이 씀 (2): service:audit/ AuditLogConsumer.java; service:events/consumer/schedule/ EventSubscriptionScheduler.java

## EventSubscriptionScheduler.java
- 이 파일을 씀 (5): service:/ OpenMetadataApplication.java; service:events/consumer/schedule/ AlertJobs.java, AlertReconciler.java, AuditLogSchedule.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:events/consumer/ AlertRows.java, AlertingSettings.java, ServerStopping.java; service:events/consumer/ledger/ AlertProgress.java, AlertRecord.java; service:events/consumer/schedule/ AlertJobView.java, AlertJobs.java, AlertReconciler.java, AuditLogSchedule.java, ReconcileRound.java; service:jdbi3/ HikariCPDataSourceFactory.java, QuartzConnectionProvider.java; service:jdbi3/locator/ ConnectionType.java; service:util/ ChangeEventJsonUtils.java, DIContainer.java, OpenMetadataConnectionBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java
- 쓰는 스키마 (6): schema:events/ eventSubscription.json, eventSubscriptionOffset.json, failedEventResponse.json; schema:events/api/ alertSchedulingInfo.json, typedEvent.json; schema:type/ changeEvent.json

## ReconcileRound.java
- 이 파일을 씀 (3): service:events/consumer/schedule/ AlertReconciler.java, EventSubscriptionScheduler.java, ReconcilerMetrics.java

## ReconcilerMetrics.java
- 이 파일을 씀 (1): service:events/consumer/schedule/ AlertReconciler.java
- 이 파일이 씀 (1): service:events/consumer/schedule/ ReconcileRound.java
