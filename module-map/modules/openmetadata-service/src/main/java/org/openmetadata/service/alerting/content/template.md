# openmetadata-service/src/main/java/org/openmetadata/service/alerting/content/template

알림 템플릿 처리기. HandlebarsNotificationTemplateProcessor 가 템플릿을 process, validate 하고 HandlebarsProvider 가 커스텀 헬퍼가 등록된 Handlebars 인스턴스를 제공한다.

## HandlebarsNotificationTemplateProcessor.java
- 이 파일을 씀 (5): service:alerting/ TemplatePreview.java; service:alerting/channel/email/ EmailHtmlRenderer.java; service:alerting/content/ HandlebarsNotificationMessageEngine.java; service:jdbi3/ NotificationTemplateRepository.java; service:migration/utils/v210/ UnsupportedNotificationTemplates.java
- 이 파일이 씀 (5): service:alerting/content/template/ HandlebarsProvider.java, NotificationTemplateProcessor.java; service:alerting/content/template/handlebars/ HandlebarsHelper.java; service:alerting/content/template/sandbox/ TemplateRefusedException.java, TemplateSandbox.java
- 쓰는 스키마 (3): schema:api/ handlebarsHelpers.json; schema:api/events/ notificationTemplateValidationRequest.json, notificationTemplateValidationResponse.json

## HandlebarsProvider.java
- 이 파일을 씀 (1): service:alerting/content/template/ HandlebarsNotificationTemplateProcessor.java
- 이 파일이 씀 (26): service:alerting/content/template/handlebars/ HandlebarsHelper.java; service:alerting/content/template/handlebars/helpers/ AndHelper.java, BuildEntityUrlHelper.java, CamelCaseToTitleHelper.java, EndsWithHelper.java, EqHelper.java, FilterHelper.java, FormatDateHelper.java, GroupEventChangesHelper.java, GtHelper.java, HasFieldInChangesHelper.java, LengthHelper.java, LimitHelper.java, MathHelper.java, NotHelper.java, OrHelper.java, ParseEntityLinkHelper.java, PluckHelper.java, ProcessMentionsHelper.java, RenderTableSampleHelper.java, ResolveDomainHelper.java, SplitHelper.java, StartsWithHelper.java, TextDiffHelper.java, TruncateHelper.java; service:alerting/content/template/sandbox/ TemplateSandbox.java

## NotificationTemplateProcessor.java
- 이 파일을 씀 (6): service:alerting/ TemplatePreview.java; service:alerting/channel/email/ EmailHtmlRenderer.java; service:alerting/content/ HandlebarsNotificationMessageEngine.java; service:alerting/content/template/ HandlebarsNotificationTemplateProcessor.java; service:jdbi3/ NotificationTemplateRepository.java; service:migration/utils/v210/ UnsupportedNotificationTemplates.java
- 쓰는 스키마 (3): schema:api/ handlebarsHelpers.json; schema:api/events/ notificationTemplateValidationRequest.json, notificationTemplateValidationResponse.json
