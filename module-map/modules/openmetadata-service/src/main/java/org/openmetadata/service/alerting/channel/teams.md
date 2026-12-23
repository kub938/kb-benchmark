# openmetadata-service/src/main/java/org/openmetadata/service/alerting/channel/teams

Microsoft Teams 알림 채널. TeamsChannel, MSTeamsPublisher 가 웹훅으로 어댑티브 카드를 보내고 TeamsAdaptiveCardRenderer, TeamsCardAssembler 가 카드 본문을 만든다.

## MSTeamsPublisher.java
- 이 파일을 씀 (1): service:alerting/channel/teams/ TeamsChannel.java
- 이 파일이 씀 (17): service:/ Entity.java; service:alerting/audience/ Recipient.java, WebhookRecipient.java; service:alerting/channel/ Destination.java, IsolatedSends.java; service:alerting/channel/teams/ TeamsMessage.java, TeamsTestMessage.java; service:alerting/channel/webhook/ HttpWebhookTransport.java, WebhookRequests.java; service:alerting/content/ EventContent.java, HandlebarsNotificationMessageEngine.java; service:alerting/content/render/ ChannelRenderer.java, NotificationMessage.java; service:events/consumer/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java; service:jdbi3/ NotificationTemplateRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/events/ webhook.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## TeamsAdaptiveCardRenderer.java
- 이 파일을 씀 (1): service:alerting/channel/teams/ TeamsChannel.java
- 이 파일이 씀 (6): service:alerting/channel/teams/ TeamsCardAssembler.java, TeamsMessage.java; service:alerting/content/render/ BaseMarkdownChannelRenderer.java, HtmlToMarkdownAdapter.java, NotificationMessage.java, TemplateFormatAdapter.java

## TeamsCardAssembler.java
- 이 파일을 씀 (1): service:alerting/channel/teams/ TeamsAdaptiveCardRenderer.java
- 이 파일이 씀 (3): service:alerting/channel/teams/ TeamsMarkdownFormatter.java, TeamsMarkdownLinks.java, TeamsMessage.java

## TeamsChannel.java
- 이 파일을 씀 (1): service:alerting/channel/builtin/ BuiltInChannels.java
- 이 파일이 씀 (8): service:alerting/channel/ Channel.java, ComposedChannel.java; service:alerting/channel/teams/ MSTeamsPublisher.java, TeamsAdaptiveCardRenderer.java; service:alerting/channel/webhook/ HttpWebhookTransport.java, SecretWebhookConfigRules.java, WebhookAddresses.java, WebhookConfigRules.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ profile.json

## TeamsMarkdownFormatter.java
- 이 파일을 씀 (1): service:alerting/channel/teams/ TeamsCardAssembler.java
- 이 파일이 씀 (1): service:alerting/channel/teams/ TeamsMarkdownLinks.java

## TeamsMarkdownLinks.java
- 이 파일을 씀 (2): service:alerting/channel/teams/ TeamsCardAssembler.java, TeamsMarkdownFormatter.java

## TeamsMessage.java
- 이 파일을 씀 (4): service:alerting/channel/teams/ MSTeamsPublisher.java, TeamsAdaptiveCardRenderer.java, TeamsCardAssembler.java, TeamsTestMessage.java
- 이 파일이 씀 (1): service:alerting/content/render/ NotificationMessage.java

## TeamsTestMessage.java
- 이 파일을 씀 (1): service:alerting/channel/teams/ MSTeamsPublisher.java
- 이 파일이 씀 (2): service:alerting/channel/ ConnectionTestText.java; service:alerting/channel/teams/ TeamsMessage.java
