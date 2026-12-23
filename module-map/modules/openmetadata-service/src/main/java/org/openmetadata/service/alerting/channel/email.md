# openmetadata-service/src/main/java/org/openmetadata/service/alerting/channel/email

이메일 알림 채널. EmailChannel, EmailPublisher 가 사용자·팀에게 HTML 메일을 SmtpTransport 로 보내고 EmailHtmlRenderer, EmailConfigRules 가 본문과 수신자 설정을 검증한다.

## EmailChannel.java
- 이 파일을 씀 (1): service:alerting/channel/builtin/ BuiltInChannels.java
- 이 파일이 씀 (7): service:alerting/channel/ Channel.java, ComposedChannel.java; service:alerting/channel/email/ EmailConfigRules.java, EmailHtmlRenderer.java, EmailPublisher.java, Mailboxes.java, SmtpTransport.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## EmailConfigRules.java
- 이 파일을 씀 (2): service:alerting/channel/email/ EmailChannel.java, SmtpTransport.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/channel/ ConfigRules.java, DestinationConfig.java
- 쓰는 스키마 (2): schema:events/ emailAlertConfig.json, eventSubscription.json

## EmailHtmlRenderer.java
- 이 파일을 씀 (1): service:alerting/channel/email/ EmailChannel.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/channel/email/ EmailMessage.java; service:alerting/content/render/ ChannelRenderer.java, HtmlSanitizer.java, NotificationMessage.java; service:alerting/content/template/ HandlebarsNotificationTemplateProcessor.java, NotificationTemplateProcessor.java; service:util/email/ EmailUtil.java; service:util/resourcepath/ ResourcePathResolver.java; service:util/resourcepath/providers/ EmailEnvelopeResourcePathProvider.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/events/ notificationTemplate.json

## EmailMessage.java
- 이 파일을 씀 (4): service:alerting/ TemplatePreview.java; service:alerting/channel/email/ EmailHtmlRenderer.java, EmailPublisher.java, SmtpTransport.java
- 이 파일이 씀 (1): service:alerting/content/render/ NotificationMessage.java

## EmailOutcome.java
- 이 파일을 씀 (1): service:alerting/channel/email/ EmailPublisher.java
- 이 파일이 씀 (1): service:events/consumer/ EventPublisherException.java

## EmailPublisher.java
- 이 파일을 씀 (1): service:alerting/channel/email/ EmailChannel.java
- 이 파일이 씀 (18): service:/ Entity.java; service:alerting/audience/ EmailRecipient.java, Recipient.java; service:alerting/channel/ Destination.java, IsolatedSends.java; service:alerting/channel/email/ EmailMessage.java, EmailOutcome.java; service:alerting/content/ EventContent.java, HandlebarsNotificationMessageEngine.java; service:alerting/content/render/ ChannelRenderer.java; service:events/consumer/ AlertingSettings.java, EventPublisherException.java, TickMemory.java; service:exception/ CatalogExceptionMessage.java; service:jdbi3/ NotificationTemplateRepository.java; service:util/email/ DefaultEmailSender.java, EmailSender.java, EmailUtil.java
- 쓰는 스키마 (4): schema:events/ emailAlertConfig.json, eventSubscription.json, testDestinationStatus.json; schema:type/ changeEvent.json

## Mailboxes.java
- 이 파일을 씀 (1): service:alerting/channel/email/ EmailChannel.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/audience/ AddressDirectory.java, EmailRecipient.java, Recipient.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (3): schema:entity/teams/ team.json, user.json; schema:events/ eventSubscription.json

## SmtpTransport.java
- 이 파일을 씀 (1): service:alerting/channel/email/ EmailChannel.java
- 이 파일이 씀 (5): service:alerting/channel/ Transport.java; service:alerting/channel/email/ EmailConfigRules.java, EmailMessage.java; service:alerting/content/render/ NotificationMessage.java; service:util/email/ EmailUtil.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json
