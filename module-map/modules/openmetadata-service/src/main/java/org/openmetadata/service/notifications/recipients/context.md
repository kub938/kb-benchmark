# openmetadata-service/src/main/java/org/openmetadata/service/notifications/recipients/context

알림 수신자를 나타내는 모델. Recipient 를 EmailRecipient 와 WebhookRecipient 가 구체화하고 fromUser, fromTeam 으로 사용자와 팀에서 만든다.

## EmailRecipient.java
- 이 파일을 씀 (3): service:apps/bundles/changeEvent/email/ EmailPublisher.java; service:notifications/recipients/context/ Recipient.java; service:notifications/recipients/strategy/impl/ ExternalRecipientResolver.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:notifications/recipients/context/ Recipient.java
- 쓰는 스키마 (2): schema:entity/teams/ team.json, user.json

## Recipient.java
- 이 파일을 씀 (24): service:apps/bundles/changeEvent/ AbstractEventConsumer.java, AlertPublisher.java, Destination.java; service:apps/bundles/changeEvent/email/ EmailPublisher.java; service:apps/bundles/changeEvent/feed/ ActivityStreamPublisher.java; service:apps/bundles/changeEvent/gchat/ GChatPublisher.java; service:apps/bundles/changeEvent/generic/ GenericPublisher.java; service:apps/bundles/changeEvent/msteams/ MSTeamsPublisher.java; service:apps/bundles/changeEvent/slack/ SlackEventPublisher.java; service:governance/workflows/ WorkflowEventConsumer.java; service:notifications/recipients/ RecipientResolver.java; service:notifications/recipients/context/ EmailRecipient.java, WebhookRecipient.java; service:notifications/recipients/downstream/ DownstreamHandler.java; service:notifications/recipients/downstream/impl/ LineageBasedDownstreamHandler.java; service:notifications/recipients/strategy/ RecipientResolutionStrategy.java; service:notifications/recipients/strategy/impl/ AdminRecipientResolver.java, AssigneeRecipientResolver.java, ExternalRecipientResolver.java, FollowerRecipientResolver.java, MentionRecipientResolver.java, OwnerRecipientResolver.java, TeamRecipientResolver.java, UserRecipientResolver.java
- 이 파일이 씀 (2): service:notifications/recipients/context/ EmailRecipient.java, WebhookRecipient.java
- 쓰는 스키마 (3): schema:entity/teams/ team.json, user.json; schema:events/ eventSubscription.json

## WebhookRecipient.java
- 이 파일을 씀 (6): service:apps/bundles/changeEvent/gchat/ GChatPublisher.java; service:apps/bundles/changeEvent/generic/ GenericPublisher.java; service:apps/bundles/changeEvent/msteams/ MSTeamsPublisher.java; service:apps/bundles/changeEvent/slack/ SlackEventPublisher.java; service:notifications/recipients/context/ Recipient.java; service:notifications/recipients/strategy/impl/ ExternalRecipientResolver.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:notifications/recipients/context/ Recipient.java; service:security/ SecurityUtil.java; service:util/ OAuth2TokenManager.java, SubscriptionUtil.java, URLValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/events/ webhook.json; schema:entity/events/authentication/ webhookBearerAuth.json, webhookOAuth2Config.json; schema:entity/teams/ team.json, user.json; schema:events/ eventSubscription.json; schema:type/ profile.json
