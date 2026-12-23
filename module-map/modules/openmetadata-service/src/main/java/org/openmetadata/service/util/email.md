# openmetadata-service/src/main/java/org/openmetadata/service/util/email

이메일 발송. EmailUtil 이 계정 상태, 비밀번호 재설정, 초대, 알림 메일을 만들고 DefaultEmailSender 가 SMTP 로 보내며 DefaultTemplateProvider 가 템플릿을 읽고 MailQueues 가 종류별 큐를 둔다.

## DefaultEmailSender.java
- 이 파일을 씀 (1): service:alerting/channel/email/ EmailPublisher.java
- 이 파일이 씀 (2): service:util/email/ EmailSender.java, EmailUtil.java

## DefaultTemplateProvider.java
- 이 파일을 씀 (4): service:jdbi3/ DocumentRepository.java; service:resources/docstore/ DocStoreMapper.java, DocStoreResource.java; service:util/email/ EmailUtil.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ DocumentRepository.java; service:util/email/ TemplateProvider.java
- 쓰는 스키마 (3): schema:email/ emailTemplate.json, emailTemplatePlaceholder.json, templateValidationReponse.json

## EmailSender.java
- 이 파일을 씀 (2): service:alerting/channel/email/ EmailPublisher.java; service:util/email/ DefaultEmailSender.java

## EmailUtil.java
- 이 파일을 씀 (12): service:alerting/channel/email/ EmailHtmlRenderer.java, EmailPublisher.java, SmtpTransport.java; service:alerting/content/ HandlebarsNotificationMessageEngine.java; service:alerting/content/template/handlebars/helpers/ BuildEntityUrlHelper.java; service:apps/bundles/insights/ DataInsightsReportApp.java; service:resources/system/ SystemResource.java; service:resources/teams/ UserResource.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java; service:util/ UserUtil.java; service:util/email/ DefaultEmailSender.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/insights/template/ DataInsightDescriptionAndOwnerTemplate.java, DataInsightTotalAssetTemplate.java; service:resources/settings/ SettingsCache.java; service:util/email/ DefaultTemplateProvider.java, MailQueues.java, TemplateConstants.java, TemplateProvider.java
- 쓰는 스키마 (4): schema:configuration/ openMetadataBaseUrlConfiguration.json; schema:email/ smtpSettings.json; schema:entity/teams/ user.json; schema:settings/ settings.json

## MailQueues.java
- 이 파일을 씀 (1): service:util/email/ EmailUtil.java

## TemplateConstants.java
- 이 파일을 씀 (4): service:apps/bundles/insights/ DataInsightsReportApp.java; service:resources/teams/ UserResource.java; service:security/auth/ BasicAuthenticator.java; service:util/email/ EmailUtil.java

## TemplateProvider.java
- 이 파일을 씀 (3): service:jdbi3/ DocumentRepository.java; service:util/email/ DefaultTemplateProvider.java, EmailUtil.java
- 쓰는 스키마 (1): schema:email/ templateValidationReponse.json
