# openmetadata-service/src/main/java/org/openmetadata/service/alerting/channel/gchat

Google Chat 알림 채널. GChatChannel, GChatPublisher 가 웹훅으로 카드를 보내고 GChatCardRenderer, GChatCardAssembler 가 마크다운을 카드 위젯으로 바꾼다.

## GChatCardAssembler.java
- 이 파일을 씀 (1): service:alerting/channel/gchat/ GChatCardRenderer.java
- 이 파일이 씀 (2): service:alerting/channel/gchat/ GChatMarkdownFormatter.java, GChatMessageV2.java

## GChatCardRenderer.java
- 이 파일을 씀 (1): service:alerting/channel/gchat/ GChatChannel.java
- 이 파일이 씀 (6): service:alerting/channel/gchat/ GChatCardAssembler.java, GChatMessageV2.java; service:alerting/content/render/ BaseMarkdownChannelRenderer.java, HtmlToMarkdownAdapter.java, NotificationMessage.java, TemplateFormatAdapter.java

## GChatChannel.java
- 이 파일을 씀 (1): service:alerting/channel/builtin/ BuiltInChannels.java
- 이 파일이 씀 (8): service:alerting/channel/ Channel.java, ComposedChannel.java; service:alerting/channel/gchat/ GChatCardRenderer.java, GChatPublisher.java; service:alerting/channel/webhook/ HttpWebhookTransport.java, SecretWebhookConfigRules.java, WebhookAddresses.java, WebhookConfigRules.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ profile.json

## GChatMarkdownFormatter.java
- 이 파일을 씀 (1): service:alerting/channel/gchat/ GChatCardAssembler.java

## GChatMessage.java
- 이 파일을 씀 (2): service:alerting/channel/gchat/ GChatPublisher.java, GChatTestMessage.java

## GChatMessageV2.java
- 이 파일을 씀 (3): service:alerting/channel/gchat/ GChatCardAssembler.java, GChatCardRenderer.java, GChatPublisher.java
- 이 파일이 씀 (1): service:alerting/content/render/ NotificationMessage.java

## GChatPublisher.java
- 이 파일을 씀 (1): service:alerting/channel/gchat/ GChatChannel.java
- 이 파일이 씀 (18): service:/ Entity.java; service:alerting/audience/ Recipient.java, WebhookRecipient.java; service:alerting/channel/ Destination.java, IsolatedSends.java; service:alerting/channel/gchat/ GChatMessage.java, GChatMessageV2.java, GChatTestMessage.java; service:alerting/channel/webhook/ HttpWebhookTransport.java, WebhookRequests.java; service:alerting/content/ EventContent.java, HandlebarsNotificationMessageEngine.java; service:alerting/content/render/ ChannelRenderer.java, NotificationMessage.java; service:events/consumer/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java; service:jdbi3/ NotificationTemplateRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/events/ webhook.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## GChatTestMessage.java
- 이 파일을 씀 (1): service:alerting/channel/gchat/ GChatPublisher.java
- 이 파일이 씀 (2): service:alerting/channel/ ConnectionTestText.java; service:alerting/channel/gchat/ GChatMessage.java
