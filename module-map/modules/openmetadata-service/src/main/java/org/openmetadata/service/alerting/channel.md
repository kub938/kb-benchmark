# openmetadata-service/src/main/java/org/openmetadata/service/alerting/channel

알림 목적지 전송 채널. Channel 과 Transport 로 전송 방식을 나누고, DestinationSecrets 와 ConfigSecrets 가 웹훅 비밀값을 암호화하고 마스킹하며, DestinationValidation 이 설정을 검증한다.

## Channel.java
- 이 파일을 씀 (17): service:alerting/ TemplatePreview.java; service:alerting/channel/ ChannelProvider.java, ChannelResolution.java, Channels.java, ComposedChannel.java, DestinationValidation.java; service:alerting/channel/builtin/ BuiltInChannels.java; service:alerting/channel/email/ EmailChannel.java; service:alerting/channel/feed/ FeedChannel.java; service:alerting/channel/gchat/ GChatChannel.java; service:alerting/channel/slack/ SlackChannel.java; service:alerting/channel/teams/ TeamsChannel.java; service:alerting/channel/webhook/ WebhookChannel.java; service:alerting/delivery/ AlertFactory.java, ChannelDispatch.java, TickChannels.java; service:governance/workflows/ GovernanceChannels.java
- 이 파일이 씀 (5): service:alerting/audience/ AddressDirectory.java; service:alerting/channel/ ConfigRules.java, Destination.java, Transport.java; service:alerting/content/render/ ChannelRenderer.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## ChannelDelivery.java
- 이 파일을 씀 (2): service:alerting/ AlertPublisher.java; service:alerting/delivery/ TickChannels.java
- 이 파일이 씀 (1): service:alerting/channel/ Delivery.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## ChannelProvider.java
- 이 파일을 씀 (3): service:alerting/channel/ Channels.java; service:alerting/channel/builtin/ BuiltInChannels.java; service:governance/workflows/ GovernanceChannels.java
- 이 파일이 씀 (1): service:alerting/channel/ Channel.java

## ChannelResolution.java
- 이 파일을 씀 (8): service:alerting/ AlertLimits.java; service:alerting/channel/ Channels.java, DestinationLabels.java, DestinationSecretGuards.java, DestinationSecrets.java, DestinationValidation.java; service:alerting/delivery/ AlertFactory.java, TickChannels.java
- 이 파일이 씀 (3): service:alerting/channel/ Channel.java, Channels.java, Destination.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## Channels.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java; service:alerting/ TemplatePreview.java; service:alerting/channel/ ChannelResolution.java; service:alerting/channel/builtin/ BuiltInChannels.java
- 이 파일이 씀 (4): service:alerting/channel/ Channel.java, ChannelProvider.java, ChannelResolution.java, Transport.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## ComposedChannel.java
- 이 파일을 씀 (7): service:alerting/channel/email/ EmailChannel.java; service:alerting/channel/feed/ FeedChannel.java; service:alerting/channel/gchat/ GChatChannel.java; service:alerting/channel/slack/ SlackChannel.java; service:alerting/channel/teams/ TeamsChannel.java; service:alerting/channel/webhook/ WebhookChannel.java; service:governance/workflows/ GovernanceChannels.java
- 이 파일이 씀 (6): service:alerting/audience/ AddressDirectory.java; service:alerting/channel/ Channel.java, ConfigRules.java, Destination.java, Transport.java; service:alerting/content/render/ ChannelRenderer.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## ConfigRules.java
- 이 파일을 씀 (8): service:alerting/channel/ Channel.java, ComposedChannel.java, DestinationValidation.java; service:alerting/channel/email/ EmailConfigRules.java; service:alerting/channel/feed/ FeedChannel.java; service:alerting/channel/webhook/ WebhookConfigRules.java; service:alerting/delivery/ ChannelDispatch.java; service:governance/workflows/ GovernanceChannels.java
- 이 파일이 씀 (2): service:alerting/channel/ Destination.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## ConfigSecrets.java
- 이 파일을 씀 (2): service:alerting/channel/ DestinationSecrets.java, ProfileWebhookSecrets.java
- 이 파일이 씀 (2): service:fernet/ Fernet.java; service:secrets/masker/ PasswordEntityMasker.java

## ConnectionFailures.java
- 이 파일을 씀 (1): service:alerting/channel/ IsolatedSends.java

## ConnectionTestText.java
- 이 파일을 씀 (3): service:alerting/channel/gchat/ GChatTestMessage.java; service:alerting/channel/slack/ SlackTestMessage.java; service:alerting/channel/teams/ TeamsTestMessage.java
- 이 파일이 씀 (2): service:util/branding/ MessageBrandingResolver.java, MessageBrandingProvider.java

## Delivery.java
- 이 파일을 씀 (4): service:alerting/ AlertPublisher.java; service:alerting/channel/ ChannelDelivery.java; service:alerting/delivery/ ChannelResult.java, TickChannels.java

## DeliveryMemory.java
- 이 파일을 씀 (3): service:alerting/ AlertPublisher.java; service:alerting/channel/ IsolatedSends.java; service:alerting/delivery/ ChannelDispatch.java

## Destination.java
- 이 파일을 씀 (19): service:alerting/ AlertPublisher.java; service:alerting/channel/ Channel.java, ChannelResolution.java, ComposedChannel.java, ConfigRules.java, IsolatedSends.java; service:alerting/channel/email/ EmailPublisher.java; service:alerting/channel/feed/ ActivityStreamPublisher.java; service:alerting/channel/gchat/ GChatPublisher.java; service:alerting/channel/slack/ SlackEventPublisher.java; service:alerting/channel/teams/ MSTeamsPublisher.java; service:alerting/channel/webhook/ GenericPublisher.java, WebhookRequests.java; service:alerting/delivery/ AlertFactory.java, ChannelDispatch.java, TickChannels.java, UnservedDestination.java; service:governance/workflows/ WorkflowEventConsumer.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/audience/ Recipient.java; service:alerting/channel/ DestinationStatuses.java, SendStatus.java; service:alerting/content/ EventContent.java; service:events/consumer/ EventPublisherException.java
- 쓰는 스키마 (4): schema:events/ eventSubscription.json, statusContext.json, subscriptionStatus.json, testDestinationStatus.json

## DestinationConfig.java
- 이 파일을 씀 (3): service:alerting/channel/email/ EmailConfigRules.java; service:alerting/channel/webhook/ WebhookConfigRules.java; service:migration/utils/v210/ AlertBacklogMigration.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## DestinationIds.java
- 이 파일을 씀 (1): service:jdbi3/ EventSubscriptionRepository.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## DestinationLabels.java
- 이 파일을 씀 (1): service:alerting/channel/ DestinationSecretGuards.java
- 이 파일이 씀 (1): service:alerting/channel/ ChannelResolution.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## DestinationSecretGuards.java
- 이 파일을 씀 (3): service:alerting/channel/ DestinationSecrets.java; service:jdbi3/ EventSubscriptionRepository.java; service:resources/events/subscription/ DestinationTestSecrets.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/channel/ ChannelResolution.java, DestinationLabels.java, DestinationSecrets.java; service:fernet/ Fernet.java; service:secrets/masker/ PasswordEntityMasker.java; service:util/ JsonPatchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## DestinationSecrets.java
- 이 파일을 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java; service:alerting/channel/ DestinationSecretGuards.java, DestinationValidation.java; service:alerting/channel/webhook/ WebhookConfigRules.java; service:alerting/delivery/ ChannelDispatch.java; service:jdbi3/ EventSubscriptionRepository.java; service:resources/events/subscription/ DestinationTestSecrets.java, EventSubscriptionResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/channel/ ChannelResolution.java, ConfigSecrets.java, DestinationSecretGuards.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ entityHistory.json

## DestinationStatuses.java
- 이 파일을 씀 (3): service:alerting/channel/ Destination.java; service:alerting/delivery/ TickHealth.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 쓰는 스키마 (3): schema:events/ statusContext.json, subscriptionStatus.json, testDestinationStatus.json

## DestinationValidation.java
- 이 파일을 씀 (3): service:alerting/ TemplatePreview.java; service:jdbi3/ EventSubscriptionRepository.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/channel/ Channel.java, ChannelResolution.java, DestinationSecrets.java, ConfigRules.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## IsolatedSends.java
- 이 파일을 씀 (6): service:alerting/channel/email/ EmailPublisher.java; service:alerting/channel/gchat/ GChatPublisher.java; service:alerting/channel/slack/ SlackEventPublisher.java; service:alerting/channel/teams/ MSTeamsPublisher.java; service:alerting/channel/webhook/ GenericPublisher.java; service:alerting/delivery/ ChannelDispatch.java
- 이 파일이 씀 (6): service:alerting/channel/ ConnectionFailures.java, DeliveryMemory.java, Destination.java; service:events/consumer/ AlertTelemetry.java, AlertingSettings.java, EventPublisherException.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## ProfileWebhookSecrets.java
- 이 파일을 씀 (7): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java; service:alerting/channel/webhook/ WebhookAddresses.java; service:jdbi3/ TeamRepository.java, UserRepository.java; service:resources/teams/ TeamResource.java, UserResource.java; service:util/ UserUtil.java
- 이 파일이 씀 (5): service:alerting/channel/ ConfigSecrets.java, WebhookSecrets.java; service:fernet/ Fernet.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/teams/ team.json, user.json; schema:type/ entityHistory.json, profile.json

## SendStatus.java
- 이 파일을 씀 (2): service:alerting/channel/ Destination.java; service:alerting/delivery/ ChannelDispatch.java
- 쓰는 스키마 (1): schema:events/ subscriptionStatus.json

## Transport.java
- 이 파일을 씀 (5): service:alerting/channel/ Channel.java, Channels.java, ComposedChannel.java; service:alerting/channel/email/ SmtpTransport.java; service:alerting/channel/webhook/ HttpWebhookTransport.java
- 이 파일이 씀 (1): service:alerting/content/render/ NotificationMessage.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## WebhookSecrets.java
- 이 파일을 씀 (2): service:alerting/channel/ ProfileWebhookSecrets.java; service:alerting/channel/webhook/ SecretWebhookConfigRules.java
