# openmetadata-service/src/main/java/org/openmetadata/service/alerting/content/render

채널별 메시지 렌더링. ChannelRenderer, BaseMarkdownChannelRenderer 가 템플릿 결과를 채널 형식으로 바꾸고 HtmlToMarkdownAdapter, HtmlSanitizer, MarkdownParser 가 HTML·마크다운을 처리한다.

## BaseMarkdownChannelRenderer.java
- 이 파일을 씀 (3): service:alerting/channel/gchat/ GChatCardRenderer.java; service:alerting/channel/slack/ SlackBlockKitRenderer.java; service:alerting/channel/teams/ TeamsAdaptiveCardRenderer.java
- 이 파일이 씀 (4): service:alerting/content/render/ ChannelRenderer.java, MarkdownParser.java, NotificationMessage.java, TemplateFormatAdapter.java

## ChannelRenderer.java
- 이 파일을 씀 (12): service:alerting/ TemplatePreview.java; service:alerting/channel/ Channel.java, ComposedChannel.java; service:alerting/channel/builtin/ BuiltInChannels.java; service:alerting/channel/email/ EmailHtmlRenderer.java, EmailPublisher.java; service:alerting/channel/gchat/ GChatPublisher.java; service:alerting/channel/slack/ SlackEventPublisher.java; service:alerting/channel/teams/ MSTeamsPublisher.java; service:alerting/content/ HandlebarsNotificationMessageEngine.java, NotificationMessageEngine.java; service:alerting/content/render/ BaseMarkdownChannelRenderer.java
- 이 파일이 씀 (1): service:alerting/content/render/ NotificationMessage.java

## HtmlSanitizer.java
- 이 파일을 씀 (1): service:alerting/channel/email/ EmailHtmlRenderer.java

## HtmlToMarkdownAdapter.java
- 이 파일을 씀 (3): service:alerting/channel/gchat/ GChatCardRenderer.java; service:alerting/channel/slack/ SlackBlockKitRenderer.java; service:alerting/channel/teams/ TeamsAdaptiveCardRenderer.java
- 이 파일이 씀 (1): service:alerting/content/render/ TemplateFormatAdapter.java

## MarkdownParser.java
- 이 파일을 씀 (1): service:alerting/content/render/ BaseMarkdownChannelRenderer.java

## NotificationMessage.java
- 이 파일을 씀 (19): service:alerting/ TemplatePreview.java; service:alerting/channel/ Transport.java; service:alerting/channel/email/ EmailHtmlRenderer.java, EmailMessage.java, SmtpTransport.java; service:alerting/channel/gchat/ GChatCardRenderer.java, GChatMessageV2.java, GChatPublisher.java; service:alerting/channel/slack/ SlackBlockKitRenderer.java, SlackEventPublisher.java, SlackMessage.java; service:alerting/channel/teams/ MSTeamsPublisher.java, TeamsAdaptiveCardRenderer.java, TeamsMessage.java; service:alerting/channel/webhook/ HttpWebhookTransport.java; service:alerting/content/ HandlebarsNotificationMessageEngine.java, NotificationMessageEngine.java; service:alerting/content/render/ BaseMarkdownChannelRenderer.java, ChannelRenderer.java

## TemplateFormatAdapter.java
- 이 파일을 씀 (5): service:alerting/channel/gchat/ GChatCardRenderer.java; service:alerting/channel/slack/ SlackBlockKitRenderer.java; service:alerting/channel/teams/ TeamsAdaptiveCardRenderer.java; service:alerting/content/render/ BaseMarkdownChannelRenderer.java, HtmlToMarkdownAdapter.java
