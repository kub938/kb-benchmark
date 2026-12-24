# openmetadata-service/src/main/java/org/openmetadata/service/notifications/channels

알림 채널 렌더러의 공통 기반. ChannelRenderer, BaseMarkdownChannelRenderer 가 HTML 을 마크다운으로 바꾸는 HtmlToMarkdownAdapter, HtmlSanitizer, MarkdownParser 와 함께 메시지를 만든다.

## BaseMarkdownChannelRenderer.java
- 이 파일을 씀 (3): service:notifications/channels/gchat/ GChatCardRenderer.java; service:notifications/channels/slack/ SlackBlockKitRenderer.java; service:notifications/channels/teams/ TeamsAdaptiveCardRenderer.java
- 이 파일이 씀 (4): service:notifications/channels/ ChannelRenderer.java, MarkdownParser.java, NotificationMessage.java, TemplateFormatAdapter.java

## ChannelRenderer.java
- 이 파일을 씀 (3): service:notifications/ HandlebarsNotificationMessageEngine.java; service:notifications/channels/ BaseMarkdownChannelRenderer.java; service:notifications/channels/email/ EmailHtmlRenderer.java
- 이 파일이 씀 (1): service:notifications/channels/ NotificationMessage.java

## HtmlSanitizer.java
- 이 파일을 씀 (1): service:notifications/channels/email/ EmailHtmlRenderer.java

## HtmlToMarkdownAdapter.java
- 이 파일을 씀 (3): service:notifications/channels/gchat/ GChatCardRenderer.java; service:notifications/channels/slack/ SlackBlockKitRenderer.java; service:notifications/channels/teams/ TeamsAdaptiveCardRenderer.java
- 이 파일이 씀 (1): service:notifications/channels/ TemplateFormatAdapter.java

## MarkdownParser.java
- 이 파일을 씀 (1): service:notifications/channels/ BaseMarkdownChannelRenderer.java

## NotificationMessage.java
- 이 파일을 씀 (17): service:apps/bundles/changeEvent/email/ EmailPublisher.java; service:apps/bundles/changeEvent/gchat/ GChatPublisher.java; service:apps/bundles/changeEvent/msteams/ MSTeamsPublisher.java, TeamsMessage.java; service:apps/bundles/changeEvent/slack/ SlackEventPublisher.java, SlackMessage.java; service:jdbi3/ NotificationTemplateRepository.java; service:notifications/ HandlebarsNotificationMessageEngine.java, NotificationMessageEngine.java; service:notifications/channels/ BaseMarkdownChannelRenderer.java, ChannelRenderer.java; service:notifications/channels/email/ EmailHtmlRenderer.java, EmailMessage.java; service:notifications/channels/gchat/ GChatCardRenderer.java, GChatMessageV2.java; service:notifications/channels/slack/ SlackBlockKitRenderer.java; service:notifications/channels/teams/ TeamsAdaptiveCardRenderer.java

## TemplateFormatAdapter.java
- 이 파일을 씀 (5): service:notifications/channels/ BaseMarkdownChannelRenderer.java, HtmlToMarkdownAdapter.java; service:notifications/channels/gchat/ GChatCardRenderer.java; service:notifications/channels/slack/ SlackBlockKitRenderer.java; service:notifications/channels/teams/ TeamsAdaptiveCardRenderer.java
