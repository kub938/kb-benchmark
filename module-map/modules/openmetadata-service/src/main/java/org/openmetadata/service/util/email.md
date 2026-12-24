# openmetadata-service/src/main/java/org/openmetadata/service/util/email

이메일 발송 유틸리티. EmailUtil이 계정 상태, 인증, 비밀번호 재설정, 작업 할당, 변경 이벤트 메일을 보내고 DefaultTemplateProvider가 템플릿을 제공한다.

## DefaultTemplateProvider.java
- 이 파일을 씀 (3): service:jdbi3/ DocumentRepository.java; service:resources/docstore/ DocStoreMapper.java; service:util/email/ EmailUtil.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ DocumentRepository.java; service:util/email/ TemplateProvider.java
- 쓰는 스키마 (3): schema:email/ emailTemplate.json, emailTemplatePlaceholder.json, templateValidationReponse.json

## EmailUtil.java
- 이 파일을 씀 (16): service:apps/bundles/changeEvent/email/ EmailPublisher.java; service:apps/bundles/insights/ DataInsightsReportApp.java; service:formatter/decorators/ EmailMessageDecorator.java, GChatMessageDecorator.java, MSTeamsMessageDecorator.java, SlackMessageDecorator.java; service:jdbi3/ NotificationTemplateRepository.java; service:notifications/ HandlebarsNotificationMessageEngine.java; service:notifications/channels/email/ EmailHtmlRenderer.java; service:notifications/template/handlebars/helpers/ BuildEntityUrlHelper.java; service:resources/events/subscription/ EventSubscriptionResource.java; service:resources/system/ SystemResource.java; service:resources/teams/ UserResource.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java; service:util/ UserUtil.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:apps/bundles/changeEvent/email/ EmailMessage.java; service:events/scheduled/template/ DataInsightDescriptionAndOwnerTemplate.java, DataInsightTotalAssetTemplate.java; service:jdbi3/ SystemRepository.java; service:resources/settings/ SettingsCache.java; service:util/email/ DefaultTemplateProvider.java, TemplateConstants.java, TemplateProvider.java
- 쓰는 스키마 (5): schema:configuration/ openMetadataBaseUrlConfiguration.json; schema:email/ smtpSettings.json; schema:entity/feed/ thread.json; schema:entity/teams/ user.json; schema:settings/ settings.json

## TemplateConstants.java
- 이 파일을 씀 (4): service:apps/bundles/insights/ DataInsightsReportApp.java; service:resources/teams/ UserResource.java; service:security/auth/ BasicAuthenticator.java; service:util/email/ EmailUtil.java

## TemplateProvider.java
- 이 파일을 씀 (3): service:jdbi3/ DocumentRepository.java; service:util/email/ DefaultTemplateProvider.java, EmailUtil.java
- 쓰는 스키마 (1): schema:email/ templateValidationReponse.json
