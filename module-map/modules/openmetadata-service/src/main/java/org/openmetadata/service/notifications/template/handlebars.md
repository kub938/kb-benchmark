# openmetadata-service/src/main/java/org/openmetadata/service/notifications/template/handlebars

Handlebars 알림 템플릿 처리기. HandlebarsNotificationTemplateProcessor 가 템플릿을 처리하고 검증하며, HandlebarsProvider 가 모든 사용자 정의 헬퍼를 등록한 인스턴스를 제공한다.

## HandlebarsHelper.java
- 이 파일을 씀 (26): service:notifications/template/handlebars/ HandlebarsNotificationTemplateProcessor.java, HandlebarsProvider.java; service:notifications/template/handlebars/helpers/ AndHelper.java, BuildEntityUrlHelper.java, CamelCaseToTitleHelper.java, EndsWithHelper.java, EqHelper.java, FilterHelper.java, FormatDateHelper.java, GroupEventChangesHelper.java, GtHelper.java, HasFieldInChangesHelper.java, LengthHelper.java, LimitHelper.java, MathHelper.java, NotHelper.java, OrHelper.java, ParseEntityLinkHelper.java, PluckHelper.java, ProcessMentionsHelper.java, RenderTableSampleHelper.java, ResolveDomainHelper.java, SplitHelper.java, StartsWithHelper.java, TextDiffHelper.java, TruncateHelper.java

## HandlebarsNotificationTemplateProcessor.java
- 이 파일을 씀 (3): service:jdbi3/ NotificationTemplateRepository.java; service:notifications/ HandlebarsNotificationMessageEngine.java; service:notifications/channels/email/ EmailHtmlRenderer.java
- 이 파일이 씀 (3): service:notifications/template/ NotificationTemplateProcessor.java; service:notifications/template/handlebars/ HandlebarsHelper.java, HandlebarsProvider.java
- 쓰는 스키마 (2): schema:api/events/ notificationTemplateValidationRequest.json, notificationTemplateValidationResponse.json

## HandlebarsProvider.java
- 이 파일을 씀 (1): service:notifications/template/handlebars/ HandlebarsNotificationTemplateProcessor.java
- 이 파일이 씀 (25): service:notifications/template/handlebars/ HandlebarsHelper.java; service:notifications/template/handlebars/helpers/ AndHelper.java, BuildEntityUrlHelper.java, CamelCaseToTitleHelper.java, EndsWithHelper.java, EqHelper.java, FilterHelper.java, FormatDateHelper.java, GroupEventChangesHelper.java, GtHelper.java, HasFieldInChangesHelper.java, LengthHelper.java, LimitHelper.java, MathHelper.java, NotHelper.java, OrHelper.java, ParseEntityLinkHelper.java, PluckHelper.java, ProcessMentionsHelper.java, RenderTableSampleHelper.java, ResolveDomainHelper.java, SplitHelper.java, StartsWithHelper.java, TextDiffHelper.java, TruncateHelper.java
