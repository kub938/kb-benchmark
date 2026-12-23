# openmetadata-service/src/main/java/org/openmetadata/service/notifications/channels/email

이메일 알림 렌더러. EmailHtmlRenderer 가 템플릿 결과에 이메일 봉투(envelope) HTML 을 입혀 EmailMessage 로 만든다.

## EmailHtmlRenderer.java
- 이 파일을 씀 (1): service:notifications/ HandlebarsNotificationMessageEngine.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:notifications/channels/ ChannelRenderer.java, HtmlSanitizer.java, NotificationMessage.java; service:notifications/channels/email/ EmailMessage.java; service:notifications/template/ NotificationTemplateProcessor.java; service:notifications/template/handlebars/ HandlebarsNotificationTemplateProcessor.java; service:util/email/ EmailUtil.java; service:util/resourcepath/ ResourcePathResolver.java; service:util/resourcepath/providers/ EmailEnvelopeResourcePathProvider.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/events/ notificationTemplate.json

## EmailMessage.java
- 이 파일을 씀 (3): service:apps/bundles/changeEvent/email/ EmailPublisher.java; service:jdbi3/ NotificationTemplateRepository.java; service:notifications/channels/email/ EmailHtmlRenderer.java
- 이 파일이 씀 (1): service:notifications/channels/ NotificationMessage.java
