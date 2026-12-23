# openmetadata-service/src/main/java/org/openmetadata/service/events/consumer/ledger

알림 처리 이력 원장. AlertLedger, AlertProgress, AlertRecord, DestinationOutcome, HealthStreak 로 알림이 읽은 위치와 대상별 전송 결과, 대기 건수를 기록한다.

## AlertLedger.java
- 이 파일을 씀 (4): service:alerting/ AlertPublisher.java; service:events/consumer/ AbstractEventConsumer.java, AlertTick.java; service:events/consumer/ledger/ AlertRecord.java
- 이 파일이 씀 (8): service:/ Entity.java; service:events/consumer/ AlertTelemetry.java; service:events/consumer/ledger/ AlertRecord.java, DestinationOutcome.java, HealthStreak.java, LedgerKeys.java; service:jdbi3/ EventSubscriptionDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:events/ alertEventInProgress.json, alertGapWait.json, alertHealth.json, alertMetrics.json, destinationHealth.json, eventSubscription.json, eventSubscriptionOffset.json; schema:type/ changeEvent.json

## AlertProgress.java
- 이 파일을 씀 (3): service:alerting/ AlertDiagnostics.java; service:events/consumer/ledger/ UnprocessedEvents.java; service:events/consumer/schedule/ EventSubscriptionScheduler.java
- 이 파일이 씀 (5): service:/ Entity.java; service:events/consumer/ ConsumerKind.java; service:events/consumer/ledger/ AlertRecord.java, PendingCount.java, UnprocessedEvents.java
- 쓰는 스키마 (4): schema:events/ alertMetrics.json, eventSubscription.json, eventSubscriptionOffset.json; schema:type/ changeEvent.json

## AlertRecord.java
- 이 파일을 씀 (9): service:alerting/ AlertDiagnostics.java; service:events/consumer/ AlertTick.java; service:events/consumer/ledger/ AlertLedger.java, AlertProgress.java; service:events/consumer/schedule/ AlertJobs.java, AlertReconciler.java, EventSubscriptionScheduler.java; service:jdbi3/ EventSubscriptionRepository.java; service:migration/utils/v210/ AlertBacklogMigration.java
- 이 파일이 씀 (6): service:/ Entity.java; service:events/consumer/ledger/ AlertLedger.java, LedgerKeys.java; service:jdbi3/ CollectionDAO.java, EventSubscriptionDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:events/ alertHealth.json, alertMetrics.json, destinationHealth.json, eventSubscription.json, eventSubscriptionOffset.json

## DestinationOutcome.java
- 이 파일을 씀 (7): service:alerting/delivery/ ChannelDispatch.java, ChannelResult.java, TickHealth.java, UnservedDestination.java; service:events/consumer/ AlertTelemetry.java; service:events/consumer/ledger/ AlertLedger.java, HealthStreak.java
- 쓰는 스키마 (1): schema:events/ subscriptionStatus.json

## HealthStreak.java
- 이 파일을 씀 (1): service:events/consumer/ledger/ AlertLedger.java
- 이 파일이 씀 (1): service:events/consumer/ledger/ DestinationOutcome.java
- 쓰는 스키마 (2): schema:events/ destinationHealth.json, subscriptionStatus.json

## LedgerKeys.java
- 이 파일을 씀 (3): service:events/consumer/ AbstractEventConsumer.java; service:events/consumer/ledger/ AlertLedger.java, AlertRecord.java

## PendingCount.java
- 이 파일을 씀 (4): service:alerting/ AlertDiagnostics.java, PendingCounts.java; service:events/consumer/ledger/ AlertProgress.java, UnprocessedEvents.java

## UnprocessedEvents.java
- 이 파일을 씀 (1): service:events/consumer/ledger/ AlertProgress.java
- 이 파일이 씀 (6): service:/ Entity.java; service:events/consumer/ledger/ AlertProgress.java, PendingCount.java; service:jdbi3/ AccessControlDAOs.java; service:util/ ChangeEventJsonUtils.java, PerRequestContextCleaner.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json
