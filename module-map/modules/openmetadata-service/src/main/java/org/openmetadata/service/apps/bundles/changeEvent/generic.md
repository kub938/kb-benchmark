# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/changeEvent/generic

GenericPublisher. 일반 웹훅 대상에 변경 이벤트를 JSON 으로 보내고 OAuth2 토큰을 사용하거나 무효화한다.

## GenericPublisher.java
- 이 파일을 씀 (1): service:apps/bundles/changeEvent/ AlertFactory.java
- 이 파일이 씀 (10): service:apps/bundles/changeEvent/ Destination.java; service:events/errors/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java; service:notifications/recipients/context/ Recipient.java, WebhookRecipient.java; service:util/ OAuth2TokenManager.java, SubscriptionUtil.java; service:util/branding/ MessageBrandingResolver.java, MessageBrandingProvider.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/events/ webhook.json; schema:entity/events/authentication/ webhookOAuth2Config.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json
