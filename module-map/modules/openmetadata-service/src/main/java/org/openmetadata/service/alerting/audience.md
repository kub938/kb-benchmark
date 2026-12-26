# openmetadata-service/src/main/java/org/openmetadata/service/alerting/audience

알림 수신자 결정. RecipientResolver 가 OwnerRecipientResolver, FollowerRecipientResolver, MentionRecipientResolver 등으로 사용자·팀을 찾고 LineageBasedDownstreamHandler 가 하위 이해관계자를 찾는다.

## AddressDirectory.java
- 이 파일을 씀 (19): service:alerting/audience/ AdminRecipientResolver.java, AssigneeRecipientResolver.java, DownstreamHandler.java, ExternalRecipientResolver.java, FollowerRecipientResolver.java, LineageBasedDownstreamHandler.java, MentionRecipientResolver.java, OwnerRecipientResolver.java, Principals.java, RecipientResolutionStrategy.java, RecipientResolver.java, TeamRecipientResolver.java, UserRecipientResolver.java; service:alerting/channel/ Channel.java, ComposedChannel.java; service:alerting/channel/email/ Mailboxes.java; service:alerting/channel/feed/ FeedChannel.java; service:alerting/channel/webhook/ WebhookAddresses.java; service:governance/workflows/ GovernanceChannels.java
- 이 파일이 씀 (2): service:alerting/audience/ Recipient.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (3): schema:entity/teams/ team.json, user.json; schema:events/ eventSubscription.json

## AdminRecipientResolver.java
- 이 파일을 씀 (1): service:alerting/audience/ RecipientResolver.java
- 이 파일이 씀 (10): service:/ Entity.java; service:alerting/audience/ AddressDirectory.java, Lookup.java, RecipientResolutionStrategy.java, Recipients.java; service:jdbi3/ ListFilter.java, UserRepository.java, EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (4): schema:entity/teams/ user.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, include.json

## AssigneeRecipientResolver.java
- 이 파일을 씀 (1): service:alerting/audience/ RecipientResolver.java
- 이 파일이 씀 (10): service:/ Entity.java; service:alerting/audience/ AddressDirectory.java, Lookup.java, Principals.java, RecipientResolutionStrategy.java, Recipients.java, TeamRecipientResolver.java, UserRecipientResolver.java; service:alerting/matching/ AlertsRuleEvaluator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (4): schema:entity/tasks/ task.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, include.json

## ConversationLineageResolver.java
- 이 파일을 씀 (1): service:alerting/audience/ RecipientResolver.java
- 이 파일이 씀 (3): service:/ Entity.java; service:alerting/audience/ EntityLineageResolver.java; service:alerting/matching/ AlertsRuleEvaluator.java
- 쓰는 스키마 (3): schema:entity/feed/ conversation.json; schema:type/ changeEvent.json, entityReference.json

## DataContractLineageResolver.java
- 이 파일을 씀 (1): service:alerting/audience/ RecipientResolver.java
- 이 파일이 씀 (4): service:/ Entity.java; service:alerting/audience/ EntityLineageResolver.java; service:alerting/matching/ AlertsRuleEvaluator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:entity/data/ dataContract.json; schema:type/ changeEvent.json, entityReference.json, include.json

## DefaultLineageResolver.java
- 이 파일을 씀 (1): service:alerting/audience/ RecipientResolver.java
- 이 파일이 씀 (1): service:alerting/audience/ EntityLineageResolver.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, entityReference.json

## DownstreamHandler.java
- 이 파일을 씀 (1): service:alerting/audience/ LineageBasedDownstreamHandler.java
- 이 파일이 씀 (3): service:alerting/audience/ AddressDirectory.java, Recipients.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## EmailRecipient.java
- 이 파일을 씀 (3): service:alerting/audience/ Recipient.java; service:alerting/channel/email/ EmailPublisher.java, Mailboxes.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/audience/ Recipient.java
- 쓰는 스키마 (2): schema:entity/teams/ team.json, user.json

## EntityLineageResolver.java
- 이 파일을 씀 (7): service:alerting/audience/ ConversationLineageResolver.java, DataContractLineageResolver.java, DefaultLineageResolver.java, LineageBasedDownstreamHandler.java, RecipientResolver.java, TestCaseLineageResolver.java, TestSuiteLineageResolver.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, entityReference.json

## ExternalRecipientResolver.java
- 이 파일을 씀 (1): service:alerting/audience/ RecipientResolver.java
- 이 파일이 씀 (5): service:alerting/audience/ AddressDirectory.java, Lookup.java, RecipientResolutionStrategy.java, Recipients.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## FollowerRecipientResolver.java
- 이 파일을 씀 (1): service:alerting/audience/ RecipientResolver.java
- 이 파일이 씀 (11): service:/ Entity.java; service:alerting/audience/ AddressDirectory.java, Lookup.java, Principals.java, RecipientResolutionStrategy.java, Recipients.java, TeamRecipientResolver.java, UserRecipientResolver.java; service:alerting/matching/ AlertsRuleEvaluator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, SubscriptionAction.java
- 쓰는 스키마 (5): schema:entity/feed/ conversation.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, entityReference.json, include.json

## LineageBasedDownstreamHandler.java
- 이 파일을 씀 (1): service:alerting/audience/ RecipientResolver.java
- 이 파일이 씀 (9): service:/ Entity.java; service:alerting/audience/ AddressDirectory.java, DownstreamHandler.java, EntityLineageResolver.java, Lookup.java, RecipientResolutionStrategy.java, Recipients.java; service:util/ LineageGraphExplorer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (3): schema:events/ eventSubscription.json; schema:type/ changeEvent.json, entityReference.json

## Lookup.java
- 이 파일을 씀 (10): service:alerting/audience/ AdminRecipientResolver.java, AssigneeRecipientResolver.java, ExternalRecipientResolver.java, FollowerRecipientResolver.java, LineageBasedDownstreamHandler.java, MentionRecipientResolver.java, OwnerRecipientResolver.java, Recipients.java, TeamRecipientResolver.java, UserRecipientResolver.java
- 이 파일이 씀 (1): service:exception/ EntityNotFoundException.java

## MentionRecipientResolver.java
- 이 파일을 씀 (1): service:alerting/audience/ RecipientResolver.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:alerting/audience/ AddressDirectory.java, Lookup.java, Recipient.java, RecipientResolutionStrategy.java, Recipients.java; service:alerting/matching/ AlertsRuleEvaluator.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (8): schema:entity/feed/ announcement.json, conversation.json; schema:entity/tasks/ task.json; schema:entity/teams/ team.json, user.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, include.json

## OwnerRecipientResolver.java
- 설명: OWNERS 카테고리 수신자 결정 전략. ChangeEvent 경로는 AlertsRuleEvaluator.getEntity 로 이벤트에 실린 엔티티의 owners 만 읽고 저장소를 다시 읽지 않는다. ID 경로(resolve(UUID...))와 stored() 는 Entity.getEntity 로 owners 를 읽는다. RecipientResolver 와 LineageBasedDownstreamHandler 가 호출하고 Principals 로 사용자·팀 수신자를 만든다.
- 이 파일을 씀 (1): service:alerting/audience/ RecipientResolver.java
- 이 파일이 씀 (11): service:/ Entity.java; service:alerting/audience/ AddressDirectory.java, Lookup.java, Principals.java, RecipientResolutionStrategy.java, Recipients.java, TeamRecipientResolver.java, UserRecipientResolver.java; service:alerting/matching/ AlertsRuleEvaluator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, SubscriptionAction.java
- 쓰는 스키마 (5): schema:entity/tasks/ task.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, entityReference.json, include.json

## Principals.java
- 설명: EntityReference 목록에서 user/team ID 를 골라 UserRecipientResolver, TeamRecipientResolver 로 수신자를 만든다. 목록이 null 이면 listOrEmpty 로 빈 결과가 된다. OwnerRecipientResolver 와 FollowerRecipientResolver 가 쓴다.
- 이 파일을 씀 (3): service:alerting/audience/ AssigneeRecipientResolver.java, FollowerRecipientResolver.java, OwnerRecipientResolver.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:alerting/audience/ AddressDirectory.java, Recipients.java, TeamRecipientResolver.java, UserRecipientResolver.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## Recipient.java
- 이 파일을 씀 (19): service:alerting/audience/ AddressDirectory.java, EmailRecipient.java, MentionRecipientResolver.java, Recipients.java, UserRecipientResolver.java, WebhookRecipient.java; service:alerting/channel/ Destination.java; service:alerting/channel/email/ EmailPublisher.java, Mailboxes.java; service:alerting/channel/feed/ ActivityStreamPublisher.java; service:alerting/channel/gchat/ GChatPublisher.java; service:alerting/channel/slack/ SlackEventPublisher.java; service:alerting/channel/teams/ MSTeamsPublisher.java; service:alerting/channel/webhook/ GenericPublisher.java, WebhookAddresses.java; service:alerting/delivery/ Target.java, TargetResolver.java, UnservedDestination.java; service:governance/workflows/ WorkflowEventConsumer.java
- 이 파일이 씀 (2): service:alerting/audience/ EmailRecipient.java, WebhookRecipient.java

## RecipientResolutionStrategy.java
- 이 파일을 씀 (10): service:alerting/audience/ AdminRecipientResolver.java, AssigneeRecipientResolver.java, ExternalRecipientResolver.java, FollowerRecipientResolver.java, LineageBasedDownstreamHandler.java, MentionRecipientResolver.java, OwnerRecipientResolver.java, RecipientResolver.java, TeamRecipientResolver.java, UserRecipientResolver.java
- 이 파일이 씀 (3): service:alerting/audience/ AddressDirectory.java, Recipients.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## RecipientResolver.java
- 이 파일을 씀 (2): service:alerting/delivery/ ChannelDispatch.java, TickChannels.java
- 이 파일이 씀 (20): service:/ Entity.java; service:alerting/audience/ AddressDirectory.java, AdminRecipientResolver.java, AssigneeRecipientResolver.java, ConversationLineageResolver.java, DataContractLineageResolver.java, DefaultLineageResolver.java, EntityLineageResolver.java, ExternalRecipientResolver.java, FollowerRecipientResolver.java, LineageBasedDownstreamHandler.java, MentionRecipientResolver.java, OwnerRecipientResolver.java, RecipientResolutionStrategy.java, Recipients.java, TeamRecipientResolver.java, TestCaseLineageResolver.java, TestSuiteLineageResolver.java, UserRecipientResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## Recipients.java
- 이 파일을 씀 (15): service:alerting/audience/ AdminRecipientResolver.java, AssigneeRecipientResolver.java, DownstreamHandler.java, ExternalRecipientResolver.java, FollowerRecipientResolver.java, LineageBasedDownstreamHandler.java, MentionRecipientResolver.java, OwnerRecipientResolver.java, Principals.java, RecipientResolutionStrategy.java, RecipientResolver.java, TeamRecipientResolver.java, UserRecipientResolver.java; service:alerting/delivery/ ChannelDispatch.java, TargetResolver.java
- 이 파일이 씀 (2): service:alerting/audience/ Lookup.java, Recipient.java

## TeamRecipientResolver.java
- 이 파일을 씀 (5): service:alerting/audience/ AssigneeRecipientResolver.java, FollowerRecipientResolver.java, OwnerRecipientResolver.java, Principals.java, RecipientResolver.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:alerting/audience/ AddressDirectory.java, Lookup.java, RecipientResolutionStrategy.java, Recipients.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (4): schema:entity/teams/ team.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, include.json

## TestCaseLineageResolver.java
- 이 파일을 씀 (1): service:alerting/audience/ RecipientResolver.java
- 이 파일이 씀 (5): service:/ Entity.java; service:alerting/audience/ EntityLineageResolver.java; service:alerting/matching/ AlertsRuleEvaluator.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:tests/ testCase.json; schema:type/ changeEvent.json, entityReference.json, include.json

## TestSuiteLineageResolver.java
- 이 파일을 씀 (1): service:alerting/audience/ RecipientResolver.java
- 이 파일이 씀 (5): service:/ Entity.java; service:alerting/audience/ EntityLineageResolver.java; service:alerting/matching/ AlertsRuleEvaluator.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (6): schema:tests/ basic.json, testCase.json, testSuite.json; schema:type/ changeEvent.json, entityReference.json, include.json

## UserRecipientResolver.java
- 이 파일을 씀 (5): service:alerting/audience/ AssigneeRecipientResolver.java, FollowerRecipientResolver.java, OwnerRecipientResolver.java, Principals.java, RecipientResolver.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:alerting/audience/ AddressDirectory.java, Lookup.java, Recipient.java, RecipientResolutionStrategy.java, Recipients.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (4): schema:entity/teams/ user.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, include.json

## WebhookRecipient.java
- 이 파일을 씀 (6): service:alerting/audience/ Recipient.java; service:alerting/channel/gchat/ GChatPublisher.java; service:alerting/channel/slack/ SlackEventPublisher.java; service:alerting/channel/teams/ MSTeamsPublisher.java; service:alerting/channel/webhook/ GenericPublisher.java, WebhookAddresses.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/audience/ Recipient.java; service:util/ URLValidator.java
- 쓰는 스키마 (2): schema:entity/events/ webhook.json; schema:type/ profile.json
