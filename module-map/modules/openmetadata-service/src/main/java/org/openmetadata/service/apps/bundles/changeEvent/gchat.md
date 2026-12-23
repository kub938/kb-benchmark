# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/changeEvent/gchat

Google Chat 알림. GChatPublisher 가 GChatMessage 카드(Header, Section, Widget)를 만들어 전송한다.

## GChatMessage.java
- 이 파일을 씀 (2): service:apps/bundles/changeEvent/gchat/ GChatPublisher.java; service:formatter/decorators/ GChatMessageDecorator.java

## GChatPublisher.java
- 이 파일을 씀 (1): service:apps/bundles/changeEvent/ AlertFactory.java
- 이 파일이 씀 (15): service:/ Entity.java; service:apps/bundles/changeEvent/ Destination.java; service:apps/bundles/changeEvent/gchat/ GChatMessage.java; service:events/errors/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java; service:formatter/decorators/ GChatMessageDecorator.java, MessageDecorator.java; service:jdbi3/ NotificationTemplateRepository.java; service:notifications/ HandlebarsNotificationMessageEngine.java; service:notifications/channels/ NotificationMessage.java; service:notifications/channels/gchat/ GChatMessageV2.java; service:notifications/recipients/context/ Recipient.java, WebhookRecipient.java; service:util/ SubscriptionUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/events/ webhook.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json
