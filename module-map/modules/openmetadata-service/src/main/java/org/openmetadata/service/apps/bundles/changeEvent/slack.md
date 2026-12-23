# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/changeEvent/slack

Slack 알림. SlackEventPublisher 가 SlackMessage 와 SlackAttachment, Field 로 변경 이벤트 메시지를 만들어 전송한다.

## Field.java
- 이 파일을 씀 (1): service:apps/bundles/changeEvent/slack/ SlackAttachment.java

## SlackAttachment.java
- 이 파일이 씀 (1): service:apps/bundles/changeEvent/slack/ Field.java

## SlackEventPublisher.java
- 이 파일을 씀 (1): service:apps/bundles/changeEvent/ AlertFactory.java
- 이 파일이 씀 (14): service:/ Entity.java; service:apps/bundles/changeEvent/ Destination.java; service:apps/bundles/changeEvent/slack/ SlackMessage.java; service:events/errors/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java; service:formatter/decorators/ SlackMessageDecorator.java, MessageDecorator.java; service:jdbi3/ NotificationTemplateRepository.java; service:notifications/ HandlebarsNotificationMessageEngine.java; service:notifications/channels/ NotificationMessage.java; service:notifications/recipients/context/ Recipient.java, WebhookRecipient.java; service:util/ SubscriptionUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/events/ webhook.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## SlackMessage.java
- 이 파일을 씀 (4): service:apps/bundles/changeEvent/slack/ SlackEventPublisher.java; service:formatter/decorators/ SlackMessageDecorator.java; service:notifications/channels/slack/ SlackBlockKitRenderer.java, SlackTableAttachment.java
- 이 파일이 씀 (1): service:notifications/channels/ NotificationMessage.java
