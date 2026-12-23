# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/changeEvent/email

이메일 알림 전송. EmailPublisher 가 변경 이벤트와 테스트 메시지를 EmailMessage 로 만들어 발송한다.

## EmailMessage.java
- 이 파일을 씀 (2): service:formatter/decorators/ EmailMessageDecorator.java; service:util/email/ EmailUtil.java

## EmailPublisher.java
- 이 파일을 씀 (1): service:apps/bundles/changeEvent/ AlertFactory.java
- 이 파일이 씀 (12): service:/ Entity.java; service:apps/bundles/changeEvent/ Destination.java; service:events/errors/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java; service:jdbi3/ NotificationTemplateRepository.java; service:notifications/ HandlebarsNotificationMessageEngine.java; service:notifications/channels/ NotificationMessage.java; service:notifications/channels/email/ EmailMessage.java; service:notifications/recipients/context/ EmailRecipient.java, Recipient.java; service:util/email/ EmailUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:events/ emailAlertConfig.json, eventSubscription.json, testDestinationStatus.json; schema:type/ changeEvent.json
