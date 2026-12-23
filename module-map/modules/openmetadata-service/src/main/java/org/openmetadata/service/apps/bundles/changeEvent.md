# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/changeEvent

변경 이벤트 알림 소비 기반. AbstractEventConsumer 가 이벤트를 읽어 Destination 별로 전달하고 실패와 재시도를 처리하며 AlertFactory 가 Alert 를 만든다.

## AbstractEventConsumer.java
- 이 파일을 씀 (5): service:apps/bundles/changeEvent/ AlertPublisher.java; service:events/scheduled/ EventSubscriptionScheduler.java; service:events/subscription/ AlertUtil.java; service:jdbi3/ EventSubscriptionRepository.java; service:resources/events/subscription/ EventSubscriptionMapper.java
- 이 파일이 씀 (14): service:/ Entity.java; service:apps/bundles/changeEvent/ Alert.java, AlertFactory.java, Consumer.java, Destination.java; service:events/errors/ EventPublisherException.java; service:events/subscription/ AlertUtil.java; service:jdbi3/ AccessControlDAOs.java; service:notifications/recipients/ RecipientResolver.java; service:notifications/recipients/context/ Recipient.java; service:util/ DIContainer.java, PerRequestContextCleaner.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (7): schema:events/ alertMetrics.json, eventSubscription.json, eventSubscriptionOffset.json, failedEvent.json; schema:events/api/ createEventSubscription.json; schema:system/ entityError.json; schema:type/ changeEvent.json

## Alert.java
- 이 파일을 씀 (1): service:apps/bundles/changeEvent/ AbstractEventConsumer.java

## AlertFactory.java
- 이 파일을 씀 (2): service:apps/bundles/changeEvent/ AbstractEventConsumer.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (8): service:apps/bundles/changeEvent/ Destination.java; service:apps/bundles/changeEvent/email/ EmailPublisher.java; service:apps/bundles/changeEvent/feed/ ActivityStreamPublisher.java; service:apps/bundles/changeEvent/gchat/ GChatPublisher.java; service:apps/bundles/changeEvent/generic/ GenericPublisher.java; service:apps/bundles/changeEvent/msteams/ MSTeamsPublisher.java; service:apps/bundles/changeEvent/slack/ SlackEventPublisher.java; service:governance/workflows/ WorkflowEventConsumer.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## AlertPublisher.java
- 이 파일을 씀 (2): service:events/scheduled/ EventSubscriptionScheduler.java; service:resources/events/subscription/ EventSubscriptionMapper.java
- 이 파일이 씀 (6): service:apps/bundles/changeEvent/ AbstractEventConsumer.java, Destination.java; service:events/errors/ EventPublisherException.java; service:notifications/recipients/ RecipientResolver.java; service:notifications/recipients/context/ Recipient.java; service:util/ DIContainer.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## Consumer.java
- 이 파일을 씀 (1): service:apps/bundles/changeEvent/ AbstractEventConsumer.java
- 이 파일이 씀 (2): service:events/errors/ EventPublisherException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## Destination.java
- 이 파일을 씀 (12): service:apps/bundles/changeEvent/ AbstractEventConsumer.java, AlertFactory.java, AlertPublisher.java; service:apps/bundles/changeEvent/email/ EmailPublisher.java; service:apps/bundles/changeEvent/feed/ ActivityStreamPublisher.java; service:apps/bundles/changeEvent/gchat/ GChatPublisher.java; service:apps/bundles/changeEvent/generic/ GenericPublisher.java; service:apps/bundles/changeEvent/msteams/ MSTeamsPublisher.java; service:apps/bundles/changeEvent/slack/ SlackEventPublisher.java; service:governance/workflows/ WorkflowEventConsumer.java; service:resources/events/subscription/ EventSubscriptionResource.java; service:util/ SubscriptionUtil.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:events/errors/ EventPublisherException.java; service:events/subscription/ AlertUtil.java; service:notifications/recipients/context/ Recipient.java
- 쓰는 스키마 (4): schema:events/ eventSubscription.json, statusContext.json, subscriptionStatus.json, testDestinationStatus.json
