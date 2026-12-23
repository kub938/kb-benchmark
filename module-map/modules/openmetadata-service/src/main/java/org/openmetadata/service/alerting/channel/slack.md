# openmetadata-service/src/main/java/org/openmetadata/service/alerting/channel/slack

Slack 알림 채널. SlackChannel, SlackEventPublisher 가 웹훅으로 Block Kit 메시지를 보내고 SlackBlockKitRenderer, SlackBlockAssembler 가 마크다운을 블록으로 변환한다.

## SlackBlockAssembler.java
- 이 파일을 씀 (1): service:alerting/channel/slack/ SlackBlockKitRenderer.java
- 이 파일이 씀 (2): service:alerting/channel/slack/ SlackMarkdownFormatter.java, SlackTableAttachment.java

## SlackBlockKitRenderer.java
- 이 파일을 씀 (1): service:alerting/channel/slack/ SlackChannel.java
- 이 파일이 씀 (7): service:alerting/channel/slack/ SlackBlockAssembler.java, SlackMessage.java, SlackTableAttachment.java; service:alerting/content/render/ BaseMarkdownChannelRenderer.java, HtmlToMarkdownAdapter.java, NotificationMessage.java, TemplateFormatAdapter.java

## SlackChannel.java
- 이 파일을 씀 (1): service:alerting/channel/builtin/ BuiltInChannels.java
- 이 파일이 씀 (8): service:alerting/channel/ Channel.java, ComposedChannel.java; service:alerting/channel/slack/ SlackBlockKitRenderer.java, SlackEventPublisher.java; service:alerting/channel/webhook/ HttpWebhookTransport.java, SecretWebhookConfigRules.java, WebhookAddresses.java, WebhookConfigRules.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ profile.json

## SlackEventPublisher.java
- 이 파일을 씀 (1): service:alerting/channel/slack/ SlackChannel.java
- 이 파일이 씀 (17): service:/ Entity.java; service:alerting/audience/ Recipient.java, WebhookRecipient.java; service:alerting/channel/ Destination.java, IsolatedSends.java; service:alerting/channel/slack/ SlackMessage.java, SlackTestMessage.java; service:alerting/channel/webhook/ HttpWebhookTransport.java, WebhookRequests.java; service:alerting/content/ EventContent.java, HandlebarsNotificationMessageEngine.java; service:alerting/content/render/ ChannelRenderer.java, NotificationMessage.java; service:events/consumer/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java; service:jdbi3/ NotificationTemplateRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/events/ webhook.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## SlackMarkdownFormatter.java
- 이 파일을 씀 (1): service:alerting/channel/slack/ SlackBlockAssembler.java

## SlackMessage.java
- 이 파일을 씀 (4): service:alerting/channel/slack/ SlackBlockKitRenderer.java, SlackEventPublisher.java, SlackTableAttachment.java, SlackTestMessage.java
- 이 파일이 씀 (1): service:alerting/content/render/ NotificationMessage.java

## SlackTableAttachment.java
- 이 파일을 씀 (2): service:alerting/channel/slack/ SlackBlockAssembler.java, SlackBlockKitRenderer.java
- 이 파일이 씀 (1): service:alerting/channel/slack/ SlackMessage.java

## SlackTestMessage.java
- 이 파일을 씀 (1): service:alerting/channel/slack/ SlackEventPublisher.java
- 이 파일이 씀 (2): service:alerting/channel/ ConnectionTestText.java; service:alerting/channel/slack/ SlackMessage.java
