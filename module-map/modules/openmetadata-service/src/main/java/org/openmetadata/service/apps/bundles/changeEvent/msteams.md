# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/changeEvent/msteams

Microsoft Teams 알림. MSTeamsPublisher 가 TeamsMessage 어댑티브 카드(ColumnSet, FactSet, Table 등)를 만들어 전송한다.

## MSTeamsPublisher.java
- 이 파일을 씀 (1): service:apps/bundles/changeEvent/ AlertFactory.java
- 이 파일이 씀 (14): service:/ Entity.java; service:apps/bundles/changeEvent/ Destination.java; service:apps/bundles/changeEvent/msteams/ TeamsMessage.java; service:events/errors/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java; service:formatter/decorators/ MSTeamsMessageDecorator.java, MessageDecorator.java; service:jdbi3/ NotificationTemplateRepository.java; service:notifications/ HandlebarsNotificationMessageEngine.java; service:notifications/channels/ NotificationMessage.java; service:notifications/recipients/context/ Recipient.java, WebhookRecipient.java; service:util/ SubscriptionUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/events/ webhook.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## TeamsMessage.java
- 이 파일을 씀 (4): service:apps/bundles/changeEvent/msteams/ MSTeamsPublisher.java; service:formatter/decorators/ MSTeamsMessageDecorator.java; service:notifications/channels/teams/ TeamsAdaptiveCardRenderer.java, TeamsCardAssembler.java
- 이 파일이 씀 (1): service:notifications/channels/ NotificationMessage.java
