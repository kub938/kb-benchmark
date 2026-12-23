# openmetadata-service/src/main/java/org/openmetadata/service/alerting/channel/webhook

웹훅 알림 채널. WebhookChannel, GenericPublisher 가 변경 이벤트를 JSON 으로 HTTP 엔드포인트에 보내며 WebhookRequests 가 헤더·서명·OAuth2 토큰을, WebhookConfigRules 가 설정 검증을 맡는다.

## GenericPublisher.java
- 이 파일을 씀 (1): service:alerting/channel/webhook/ WebhookChannel.java
- 이 파일이 씀 (13): service:alerting/audience/ Recipient.java, WebhookRecipient.java; service:alerting/channel/ Destination.java, IsolatedSends.java; service:alerting/channel/webhook/ HttpWebhookTransport.java, WebhookRequests.java; service:events/consumer/ AlertingSettings.java, EventPublisherException.java; service:exception/ CatalogExceptionMessage.java; service:util/ OAuth2TokenManager.java; service:util/branding/ MessageBrandingResolver.java, MessageBrandingProvider.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/events/ webhook.json; schema:entity/events/authentication/ webhookOAuth2Config.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## HttpWebhookTransport.java
- 이 파일을 씀 (8): service:alerting/channel/gchat/ GChatChannel.java, GChatPublisher.java; service:alerting/channel/slack/ SlackChannel.java, SlackEventPublisher.java; service:alerting/channel/teams/ MSTeamsPublisher.java, TeamsChannel.java; service:alerting/channel/webhook/ GenericPublisher.java, WebhookChannel.java
- 이 파일이 씀 (6): service:alerting/channel/ Transport.java; service:alerting/channel/webhook/ WebhookConfigRules.java, WebhookRequests.java; service:alerting/content/render/ NotificationMessage.java; service:util/http/ OutboundHttpClients.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/events/ webhook.json; schema:events/ eventSubscription.json

## SecretWebhookConfigRules.java
- 이 파일을 씀 (4): service:alerting/channel/gchat/ GChatChannel.java; service:alerting/channel/slack/ SlackChannel.java; service:alerting/channel/teams/ TeamsChannel.java; service:alerting/channel/webhook/ WebhookChannel.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/channel/webhook/ WebhookConfigRules.java; service:fernet/ Fernet.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/events/ webhook.json; schema:entity/events/authentication/ webhookBearerAuth.json, webhookOAuth2Config.json; schema:events/ eventSubscription.json

## WebhookAddresses.java
- 이 파일을 씀 (4): service:alerting/channel/gchat/ GChatChannel.java; service:alerting/channel/slack/ SlackChannel.java; service:alerting/channel/teams/ TeamsChannel.java; service:alerting/channel/webhook/ WebhookChannel.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/audience/ AddressDirectory.java, Recipient.java, WebhookRecipient.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/events/ webhook.json; schema:entity/teams/ team.json, user.json; schema:events/ eventSubscription.json; schema:type/ profile.json

## WebhookChannel.java
- 이 파일을 씀 (1): service:alerting/channel/builtin/ BuiltInChannels.java
- 이 파일이 씀 (7): service:alerting/channel/ Channel.java, ComposedChannel.java; service:alerting/channel/webhook/ GenericPublisher.java, HttpWebhookTransport.java, SecretWebhookConfigRules.java, WebhookAddresses.java, WebhookConfigRules.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ profile.json

## WebhookConfigRules.java
- 이 파일을 씀 (6): service:alerting/channel/gchat/ GChatChannel.java; service:alerting/channel/slack/ SlackChannel.java; service:alerting/channel/teams/ TeamsChannel.java; service:alerting/channel/webhook/ HttpWebhookTransport.java, SecretWebhookConfigRules.java, WebhookChannel.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/channel/ ConfigRules.java, DestinationConfig.java; service:util/ URLValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/events/ webhook.json; schema:entity/events/authentication/ webhookOAuth2Config.json; schema:events/ eventSubscription.json

## WebhookRequests.java
- 이 파일을 씀 (5): service:alerting/channel/gchat/ GChatPublisher.java; service:alerting/channel/slack/ SlackEventPublisher.java; service:alerting/channel/teams/ MSTeamsPublisher.java; service:alerting/channel/webhook/ GenericPublisher.java, HttpWebhookTransport.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/channel/ Destination.java; service:events/consumer/ EventPublisherException.java; service:fernet/ Fernet.java; service:security/ SecurityUtil.java; service:util/ OAuth2TokenManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/events/ webhook.json; schema:entity/events/authentication/ webhookBearerAuth.json, webhookOAuth2Config.json; schema:events/ statusContext.json, testDestinationStatus.json; schema:type/ changeEvent.json
