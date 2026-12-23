# openmetadata-service/src/main/java/org/openmetadata/service/events/consumer

알림 소비자 실행 틀. AbstractEventConsumer 가 한 틱마다 이벤트를 읽고 커밋하며 ConsumerJob, ConsumerLoader, Consumers 가 소비자를 찾고 AlertTick, TickStopSignal 이 틱 시간을 제어한다.

## AbstractEventConsumer.java
- 이 파일을 씀 (5): service:alerting/ AlertConsumers.java, AlertPublisher.java; service:events/consumer/ AlertTick.java, ConsumerLoader.java, ConsumerProvider.java
- 이 파일이 씀 (16): service:/ Entity.java; service:events/consumer/ AlertTelemetry.java, AlertingSettings.java, ConsumerJob.java, ConsumerKind.java, EventPublisherException.java, ServerStopping.java, TickMemory.java, TickStopSignal.java; service:events/consumer/ledger/ AlertLedger.java, LedgerKeys.java; service:events/consumer/schedule/ AlertJobs.java; service:jdbi3/ AccessControlDAOs.java; service:util/ DIContainer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (4): schema:events/ eventSubscription.json, failedEvent.json; schema:system/ entityError.json; schema:type/ changeEvent.json

## AlertRows.java
- 이 파일을 씀 (5): service:alerting/ AlertDiagnostics.java; service:events/consumer/ AlertTick.java; service:events/consumer/schedule/ AlertJobs.java, AlertReconciler.java, EventSubscriptionScheduler.java
- 이 파일이 씀 (5): service:/ Entity.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ EventSubscriptionRepository.java, EntityRepository.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ include.json

## AlertTelemetry.java
- 이 파일을 씀 (5): service:alerting/ AlertPublisher.java; service:alerting/channel/ IsolatedSends.java; service:events/consumer/ AbstractEventConsumer.java, AlertTick.java; service:events/consumer/ledger/ AlertLedger.java
- 이 파일이 씀 (1): service:events/consumer/ledger/ DestinationOutcome.java

## AlertTick.java
- 이 파일을 씀 (1): service:events/consumer/ ConsumerJob.java
- 이 파일이 씀 (8): service:events/consumer/ AbstractEventConsumer.java, AlertRows.java, AlertTelemetry.java, ConsumerLoader.java; service:events/consumer/ledger/ AlertLedger.java, AlertRecord.java; service:events/consumer/schedule/ AlertJobs.java; service:util/ DIContainer.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertingSettings.java
- 이 파일을 씀 (7): service:alerting/channel/ IsolatedSends.java; service:alerting/channel/email/ EmailPublisher.java; service:alerting/channel/webhook/ GenericPublisher.java; service:alerting/delivery/ ChannelDispatch.java; service:events/consumer/ AbstractEventConsumer.java, TickStopSignal.java; service:events/consumer/schedule/ EventSubscriptionScheduler.java
- 이 파일이 씀 (1): service:config/ AlertingConfiguration.java

## BatchConsumer.java
- 이 파일을 씀 (1): service:events/consumer/ ConsumerKind.java

## ConsumerJob.java
- 이 파일을 씀 (3): service:events/consumer/ AbstractEventConsumer.java; service:events/consumer/schedule/ AlertJobView.java, AlertJobs.java
- 이 파일이 씀 (3): service:events/consumer/ AlertTick.java; service:util/ DIContainer.java, PerRequestContextCleaner.java

## ConsumerKind.java
- 이 파일을 씀 (5): service:alerting/ AlertConsumers.java; service:events/consumer/ AbstractEventConsumer.java, ConsumerLoader.java, ConsumerProvider.java; service:events/consumer/ledger/ AlertProgress.java
- 이 파일이 씀 (3): service:events/consumer/ BatchConsumer.java, ConsumerLoader.java, SelfDrivenConsumer.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## ConsumerLoader.java
- 이 파일을 씀 (2): service:events/consumer/ AlertTick.java, ConsumerKind.java
- 이 파일이 씀 (5): service:events/consumer/ AbstractEventConsumer.java, ConsumerKind.java, ConsumerProvider.java, Consumers.java; service:util/ DIContainer.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## ConsumerProvider.java
- 이 파일을 씀 (3): service:alerting/ AlertConsumers.java; service:events/consumer/ ConsumerLoader.java, Consumers.java
- 이 파일이 씀 (3): service:events/consumer/ AbstractEventConsumer.java, ConsumerKind.java; service:util/ DIContainer.java

## Consumers.java
- 이 파일을 씀 (6): service:alerting/ AlertConsumers.java; service:events/consumer/ ConsumerLoader.java; service:jdbi3/ EventSubscriptionRepository.java; service:migration/utils/v210/ ConsumerIdMigration.java; service:resources/events/subscription/ EventSubscriptionMapper.java, EventSubscriptionResource.java
- 이 파일이 씀 (1): service:events/consumer/ ConsumerProvider.java

## EventPublisherException.java
- 이 파일을 씀 (18): service:alerting/ AlertPublisher.java; service:alerting/channel/ Destination.java, IsolatedSends.java; service:alerting/channel/email/ EmailOutcome.java, EmailPublisher.java; service:alerting/channel/feed/ ActivityStreamPublisher.java; service:alerting/channel/gchat/ GChatPublisher.java; service:alerting/channel/slack/ SlackEventPublisher.java; service:alerting/channel/teams/ MSTeamsPublisher.java; service:alerting/channel/webhook/ GenericPublisher.java, WebhookRequests.java; service:alerting/delivery/ ChannelDispatch.java, ChannelResult.java, TickChannels.java, UnservedDestination.java; service:events/consumer/ AbstractEventConsumer.java; service:governance/workflows/ WorkflowEventConsumer.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## SelfDrivenConsumer.java
- 이 파일을 씀 (1): service:events/consumer/ ConsumerKind.java

## ServerStopping.java
- 이 파일을 씀 (6): service:/ OpenMetadataApplication.java; service:attachments/ AssetServiceFactory.java; service:events/consumer/ AbstractEventConsumer.java, TickStopSignal.java; service:events/consumer/schedule/ EventSubscriptionScheduler.java; service:jobs/ Interruptions.java

## TickMemory.java
- 이 파일을 씀 (3): service:alerting/channel/email/ EmailPublisher.java; service:alerting/delivery/ ChannelDispatch.java; service:events/consumer/ AbstractEventConsumer.java
- 이 파일이 씀 (1): service:events/consumer/ TickStopSignal.java

## TickStopSignal.java
- 이 파일을 씀 (2): service:events/consumer/ AbstractEventConsumer.java, TickMemory.java
- 이 파일이 씀 (2): service:events/consumer/ AlertingSettings.java, ServerStopping.java
