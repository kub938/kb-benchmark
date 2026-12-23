# openmetadata-service/src/main/java/org/openmetadata/service/notifications/template

알림 템플릿 엔진을 추상화한 NotificationTemplateProcessor 인터페이스. 템플릿 처리와 검증 규약을 정한다.

## NotificationTemplateProcessor.java
- 이 파일을 씀 (4): service:jdbi3/ NotificationTemplateRepository.java; service:notifications/ HandlebarsNotificationMessageEngine.java; service:notifications/channels/email/ EmailHtmlRenderer.java; service:notifications/template/handlebars/ HandlebarsNotificationTemplateProcessor.java
- 쓰는 스키마 (3): schema:api/ handlebarsHelpers.json; schema:api/events/ notificationTemplateValidationRequest.json, notificationTemplateValidationResponse.json
