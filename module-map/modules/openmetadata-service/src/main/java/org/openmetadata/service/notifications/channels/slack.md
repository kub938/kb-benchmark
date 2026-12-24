# openmetadata-service/src/main/java/org/openmetadata/service/notifications/channels/slack

Slack 알림 렌더러. SlackBlockKitRenderer 가 SlackBlockAssembler 로 Block Kit 블록을 만들고, 표는 SlackTableAttachment 로 보내며 SlackMarkdownFormatter 가 mrkdwn 을 이스케이프한다.

## SlackBlockAssembler.java
- 이 파일을 씀 (1): service:notifications/channels/slack/ SlackBlockKitRenderer.java
- 이 파일이 씀 (2): service:notifications/channels/slack/ SlackMarkdownFormatter.java, SlackTableAttachment.java

## SlackBlockKitRenderer.java
- 이 파일을 씀 (1): service:notifications/ HandlebarsNotificationMessageEngine.java
- 이 파일이 씀 (7): service:apps/bundles/changeEvent/slack/ SlackMessage.java; service:notifications/channels/ BaseMarkdownChannelRenderer.java, HtmlToMarkdownAdapter.java, NotificationMessage.java, TemplateFormatAdapter.java; service:notifications/channels/slack/ SlackBlockAssembler.java, SlackTableAttachment.java

## SlackMarkdownFormatter.java
- 이 파일을 씀 (1): service:notifications/channels/slack/ SlackBlockAssembler.java

## SlackTableAttachment.java
- 이 파일을 씀 (2): service:notifications/channels/slack/ SlackBlockAssembler.java, SlackBlockKitRenderer.java
- 이 파일이 씀 (1): service:apps/bundles/changeEvent/slack/ SlackMessage.java
