# openmetadata-service/src/main/java/org/openmetadata/service/alerting

알림(Alert) 발송 처리. AlertPublisher 가 이벤트를 대상(destination)별로 보내고, AlertDiagnostics 가 진단 정보를, TemplatePreview·TestSends 가 템플릿 미리보기와 테스트 발송을 맡는다.

## AlertConsumers.java
- 이 파일이 씀 (6): service:alerting/ AlertPublisher.java; service:events/consumer/ AbstractEventConsumer.java, ConsumerKind.java, ConsumerProvider.java, Consumers.java; service:util/ DIContainer.java

## AlertDiagnostics.java
- 이 파일을 씀 (2): service:jdbi3/ EventSubscriptionRepository.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/ PendingCounts.java; service:alerting/matching/ AlertMatching.java; service:events/consumer/ AlertRows.java; service:events/consumer/ledger/ AlertLedger.java, AlertProgress.java, AlertRecord.java, PendingCount.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:events/ destinationHealth.json, eventSubscription.json, subscriptionStatus.json; schema:events/api/ eventSubscriptionDiagnosticInfo.json, eventsRecord.json; schema:type/ changeEvent.json

## AlertLimits.java
- 이 파일을 씀 (3): service:alerting/ TestSends.java; service:jdbi3/ EventSubscriptionRepository.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/channel/ ChannelResolution.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertPublisher.java
- 이 파일을 씀 (1): service:alerting/ AlertConsumers.java
- 이 파일이 씀 (13): service:alerting/channel/ ChannelDelivery.java, Delivery.java, DeliveryMemory.java, Destination.java; service:alerting/delivery/ AlertFactory.java, TickChannels.java, TickHealth.java; service:alerting/matching/ AlertMatching.java; service:events/consumer/ AbstractEventConsumer.java, AlertTelemetry.java, EventPublisherException.java; service:events/consumer/ledger/ AlertLedger.java; service:util/ DIContainer.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## PendingCounts.java
- 이 파일을 씀 (1): service:alerting/ AlertDiagnostics.java
- 이 파일이 씀 (1): service:events/consumer/ledger/ PendingCount.java

## TemplatePreview.java
- 이 파일을 씀 (1): service:resources/events/ NotificationTemplateResource.java
- 이 파일이 씀 (16): service:alerting/ TestSends.java; service:alerting/channel/ Channel.java, Channels.java, DestinationValidation.java; service:alerting/channel/builtin/ BuiltInChannels.java; service:alerting/channel/email/ EmailMessage.java; service:alerting/content/ HandlebarsNotificationMessageEngine.java, TemplateLookup.java; service:alerting/content/preview/ EntityFixtureLoader.java, MockChangeEventFactory.java, MockChangeEventRegistry.java; service:alerting/content/render/ ChannelRenderer.java, NotificationMessage.java, RenderBudgetExceededException.java; service:alerting/content/template/ HandlebarsNotificationTemplateProcessor.java, NotificationTemplateProcessor.java
- 쓰는 스키마 (8): schema:api/events/ notificationTemplateRenderRequest.json, notificationTemplateRenderResponse.json, notificationTemplateSendRequest.json, notificationTemplateValidationRequest.json, notificationTemplateValidationResponse.json; schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## TestSends.java
- 이 파일을 씀 (2): service:alerting/ TemplatePreview.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (1): service:alerting/ AlertLimits.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json
