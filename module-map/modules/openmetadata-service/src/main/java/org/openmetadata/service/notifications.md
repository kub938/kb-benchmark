# openmetadata-service/src/main/java/org/openmetadata/service/notifications

알림 메시지 생성의 진입점. HandlebarsNotificationMessageEngine 이 ChangeEvent 로 컨텍스트를 만들고 템플릿을 찾아 채널별 렌더러로 메시지를 만든다.

## HandlebarsNotificationMessageEngine.java
- 이 파일을 씀 (5): service:apps/bundles/changeEvent/email/ EmailPublisher.java; service:apps/bundles/changeEvent/gchat/ GChatPublisher.java; service:apps/bundles/changeEvent/msteams/ MSTeamsPublisher.java; service:apps/bundles/changeEvent/slack/ SlackEventPublisher.java; service:jdbi3/ NotificationTemplateRepository.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ NotificationTemplateRepository.java, EntityRepository.java; service:notifications/ NotificationMessageEngine.java; service:notifications/channels/ ChannelRenderer.java, NotificationMessage.java; service:notifications/channels/email/ EmailHtmlRenderer.java; service:notifications/channels/gchat/ GChatCardRenderer.java; service:notifications/channels/slack/ SlackBlockKitRenderer.java; service:notifications/channels/teams/ TeamsAdaptiveCardRenderer.java; service:notifications/template/ NotificationTemplateProcessor.java; service:notifications/template/handlebars/ HandlebarsNotificationTemplateProcessor.java; service:util/email/ EmailUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, entityReference.json, include.json

## NotificationMessageEngine.java
- 이 파일을 씀 (1): service:notifications/ HandlebarsNotificationMessageEngine.java
- 이 파일이 씀 (1): service:notifications/channels/ NotificationMessage.java
- 쓰는 스키마 (3): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json
