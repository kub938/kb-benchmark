# openmetadata-service/src/main/java/org/openmetadata/service/events/consumer/ledger

알림 처리 기록 원장. AlertLedger 가 틱 결과를, AlertRecord 가 행 생성·삭제를, AlertProgress 가 읽은 이벤트와 남은 이벤트를, HealthStreak 가 목적지 연속 실패를 기록한다.

## AlertLedger.java
- 이 파일을 씀 (5): service:alerting/ AlertDiagnostics.java, AlertPublisher.java; service:events/consumer/ AbstractEventConsumer.java, AlertTick.java; service:events/consumer/ledger/ AlertRecord.java
- 이 파일이 씀 (8): service:/ Entity.java; service:events/consumer/ AlertTelemetry.java; service:events/consumer/ledger/ AlertRecord.java, DestinationOutcome.java, HealthStreak.java, LedgerKeys.java; service:jdbi3/ EventSubscriptionDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:events/ alertEventInProgress.json, alertGapWait.json, alertHealth.json, alertMetrics.json, destinationHealth.json, eventSubscription.json, eventSubscriptionOffset.json; schema:type/ changeEvent.json

## AlertProgress.java
- 이 파일을 씀 (2): service:alerting/ AlertDiagnostics.java; service:events/consumer/schedule/ EventSubscriptionScheduler.java
- 이 파일이 씀 (5): service:/ Entity.java; service:events/consumer/ ConsumerKind.java; service:events/consumer/ledger/ AlertRecord.java, UnprocessedEvents.java; service:util/ ChangeEventJsonUtils.java
- 쓰는 스키마 (4): schema:events/ alertMetrics.json, eventSubscription.json, eventSubscriptionOffset.json; schema:type/ changeEvent.json

## AlertRecord.java
- 이 파일을 씀 (9): service:alerting/ AlertDiagnostics.java; service:events/consumer/ AlertTick.java; service:events/consumer/ledger/ AlertLedger.java, AlertProgress.java; service:events/consumer/schedule/ AlertJobs.java, AlertReconciler.java, EventSubscriptionScheduler.java; service:jdbi3/ EventSubscriptionRepository.java; service:migration/utils/v210/ AlertBacklogMigration.java
- 이 파일이 씀 (6): service:/ Entity.java; service:events/consumer/ledger/ AlertLedger.java, LedgerKeys.java; service:jdbi3/ CollectionDAO.java, EventSubscriptionDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:events/ alertHealth.json, alertMetrics.json, eventSubscription.json, eventSubscriptionOffset.json

## DestinationOutcome.java
- 이 파일을 씀 (7): service:alerting/delivery/ ChannelDispatch.java, ChannelResult.java, TickHealth.java, UnservedDestination.java; service:events/consumer/ AlertTelemetry.java; service:events/consumer/ledger/ AlertLedger.java, HealthStreak.java
- 쓰는 스키마 (1): schema:events/ subscriptionStatus.json

## HealthStreak.java
- 이 파일을 씀 (1): service:events/consumer/ledger/ AlertLedger.java
- 이 파일이 씀 (1): service:events/consumer/ledger/ DestinationOutcome.java
- 쓰는 스키마 (2): schema:events/ destinationHealth.json, subscriptionStatus.json

## LedgerKeys.java
- 이 파일을 씀 (3): service:events/consumer/ AbstractEventConsumer.java; service:events/consumer/ledger/ AlertLedger.java, AlertRecord.java

## UnprocessedEvents.java
- 이 파일을 씀 (1): service:events/consumer/ledger/ AlertProgress.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ AccessControlDAOs.java; service:util/ ChangeEventJsonUtils.java, PerRequestContextCleaner.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json
