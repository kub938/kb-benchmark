# openmetadata-service/src/main/java/org/openmetadata/service/alerting/content/render

알림 내용을 채널별로 변환하는 렌더러. HtmlToMarkdownAdapter, MarkdownParser, HtmlSanitizer, TableCells 와 RenderLimits 로 채팅 메시지 크기를 제한한다.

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
- 이 파일이 씀 (3): service:alerting/content/render/ RenderBudgetExceededException.java, RenderLimits.java, TemplateFormatAdapter.java

## MarkdownParser.java
- 이 파일을 씀 (1): service:alerting/content/render/ BaseMarkdownChannelRenderer.java
- 이 파일이 씀 (3): service:alerting/content/render/ RenderBudgetExceededException.java, RenderLimits.java, TableCells.java

## NotificationMessage.java
- 이 파일을 씀 (19): service:alerting/ TemplatePreview.java; service:alerting/channel/ Transport.java; service:alerting/channel/email/ EmailHtmlRenderer.java, EmailMessage.java, SmtpTransport.java; service:alerting/channel/gchat/ GChatCardRenderer.java, GChatMessageV2.java, GChatPublisher.java; service:alerting/channel/slack/ SlackBlockKitRenderer.java, SlackEventPublisher.java, SlackMessage.java; service:alerting/channel/teams/ MSTeamsPublisher.java, TeamsAdaptiveCardRenderer.java, TeamsMessage.java; service:alerting/channel/webhook/ HttpWebhookTransport.java; service:alerting/content/ HandlebarsNotificationMessageEngine.java, NotificationMessageEngine.java; service:alerting/content/render/ BaseMarkdownChannelRenderer.java, ChannelRenderer.java

## RenderBudgetExceededException.java
- 이 파일을 씀 (3): service:alerting/ TemplatePreview.java; service:alerting/content/render/ HtmlToMarkdownAdapter.java, MarkdownParser.java

## RenderLimits.java
- 이 파일을 씀 (2): service:alerting/content/render/ HtmlToMarkdownAdapter.java, MarkdownParser.java

## TableCells.java
- 이 파일을 씀 (1): service:alerting/content/render/ MarkdownParser.java

## TemplateFormatAdapter.java
- 이 파일을 씀 (5): service:alerting/channel/gchat/ GChatCardRenderer.java; service:alerting/channel/slack/ SlackBlockKitRenderer.java; service:alerting/channel/teams/ TeamsAdaptiveCardRenderer.java; service:alerting/content/render/ BaseMarkdownChannelRenderer.java, HtmlToMarkdownAdapter.java
