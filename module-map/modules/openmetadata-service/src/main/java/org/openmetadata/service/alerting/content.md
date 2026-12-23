# openmetadata-service/src/main/java/org/openmetadata/service/alerting/content

알림 메시지 내용 생성. EventContent 와 HandlebarsNotificationMessageEngine 이 이벤트에 맞는 템플릿을 마크다운으로 렌더링하고 TemplateLookup 이 템플릿을 읽어 온다.

## EventContent.java
- 이 파일을 씀 (8): service:alerting/channel/ Destination.java; service:alerting/channel/email/ EmailPublisher.java; service:alerting/channel/gchat/ GChatPublisher.java; service:alerting/channel/slack/ SlackEventPublisher.java; service:alerting/channel/teams/ MSTeamsPublisher.java; service:alerting/content/ HandlebarsNotificationMessageEngine.java; service:alerting/delivery/ ChannelDispatch.java, TickChannels.java
- 이 파일이 씀 (3): service:alerting/content/ HandlebarsNotificationMessageEngine.java; service:alerting/content/attachment/ Attachment.java, AttachmentProviders.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## HandlebarsNotificationMessageEngine.java
- 이 파일을 씀 (6): service:alerting/ TemplatePreview.java; service:alerting/channel/email/ EmailPublisher.java; service:alerting/channel/gchat/ GChatPublisher.java; service:alerting/channel/slack/ SlackEventPublisher.java; service:alerting/channel/teams/ MSTeamsPublisher.java; service:alerting/content/ EventContent.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/content/ EventContent.java, NotificationMessageEngine.java, TemplateLookup.java; service:alerting/content/render/ ChannelRenderer.java, NotificationMessage.java; service:alerting/content/template/ HandlebarsNotificationTemplateProcessor.java, NotificationTemplateProcessor.java; service:alerting/content/template/sandbox/ TemplateRefusedException.java; service:util/email/ EmailUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, entityReference.json

## NotificationMessageEngine.java
- 이 파일을 씀 (1): service:alerting/content/ HandlebarsNotificationMessageEngine.java
- 이 파일이 씀 (2): service:alerting/content/render/ ChannelRenderer.java, NotificationMessage.java
- 쓰는 스키마 (3): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## TemplateLookup.java
- 이 파일을 씀 (3): service:alerting/ TemplatePreview.java; service:alerting/content/ HandlebarsNotificationMessageEngine.java; service:jdbi3/ NotificationTemplateRepository.java
- 쓰는 스키마 (1): schema:entity/events/ notificationTemplate.json
