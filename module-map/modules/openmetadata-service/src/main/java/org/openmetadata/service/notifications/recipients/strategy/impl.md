# openmetadata-service/src/main/java/org/openmetadata/service/notifications/recipients/strategy/impl

수신자 범주별 결정 구현. 관리자, 담당자(Assignee), 외부, 팔로워, 멘션, 소유자, 팀, 사용자 Resolver 가 각자 수신자를 찾는다. 소유자는 상속 소유권도 처리한다.

## AdminRecipientResolver.java
- 이 파일을 씀 (1): service:notifications/recipients/ RecipientResolver.java
- 이 파일이 씀 (8): service:/ Entity.java; service:jdbi3/ ListFilter.java, UserRepository.java, EntityRepository.java; service:notifications/recipients/context/ Recipient.java; service:notifications/recipients/strategy/ RecipientResolutionStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (4): schema:entity/teams/ user.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, include.json

## AssigneeRecipientResolver.java
- 이 파일을 씀 (1): service:notifications/recipients/ RecipientResolver.java
- 이 파일이 씀 (7): service:/ Entity.java; service:events/subscription/ AlertsRuleEvaluator.java; service:notifications/recipients/context/ Recipient.java; service:notifications/recipients/strategy/ RecipientResolutionStrategy.java; service:notifications/recipients/strategy/impl/ TeamRecipientResolver.java, UserRecipientResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (5): schema:entity/tasks/ task.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, entityReference.json, include.json

## ExternalRecipientResolver.java
- 이 파일을 씀 (1): service:notifications/recipients/ RecipientResolver.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:notifications/recipients/context/ EmailRecipient.java, Recipient.java, WebhookRecipient.java; service:notifications/recipients/strategy/ RecipientResolutionStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/events/ webhook.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## FollowerRecipientResolver.java
- 이 파일을 씀 (1): service:notifications/recipients/ RecipientResolver.java
- 이 파일이 씀 (8): service:/ Entity.java; service:events/subscription/ AlertsRuleEvaluator.java; service:notifications/recipients/context/ Recipient.java; service:notifications/recipients/strategy/ RecipientResolutionStrategy.java; service:notifications/recipients/strategy/impl/ TeamRecipientResolver.java, UserRecipientResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, SubscriptionAction.java
- 쓰는 스키마 (5): schema:entity/feed/ conversation.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, entityReference.json, include.json

## MentionRecipientResolver.java
- 이 파일을 씀 (1): service:notifications/recipients/ RecipientResolver.java
- 이 파일이 씀 (6): service:/ Entity.java; service:events/subscription/ AlertsRuleEvaluator.java; service:notifications/recipients/context/ Recipient.java; service:notifications/recipients/strategy/ RecipientResolutionStrategy.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (9): schema:entity/feed/ announcement.json, conversation.json, conversationReply.json; schema:entity/tasks/ task.json; schema:entity/teams/ team.json, user.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, include.json

## OwnerRecipientResolver.java
- 이 파일을 씀 (1): service:notifications/recipients/ RecipientResolver.java
- 이 파일이 씀 (8): service:/ Entity.java; service:events/subscription/ AlertsRuleEvaluator.java; service:notifications/recipients/context/ Recipient.java; service:notifications/recipients/strategy/ RecipientResolutionStrategy.java; service:notifications/recipients/strategy/impl/ TeamRecipientResolver.java, UserRecipientResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, SubscriptionAction.java
- 쓰는 스키마 (5): schema:entity/feed/ conversation.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, entityReference.json, include.json

## TeamRecipientResolver.java
- 이 파일을 씀 (4): service:notifications/recipients/ RecipientResolver.java; service:notifications/recipients/strategy/impl/ AssigneeRecipientResolver.java, FollowerRecipientResolver.java, OwnerRecipientResolver.java
- 이 파일이 씀 (4): service:/ Entity.java; service:notifications/recipients/context/ Recipient.java; service:notifications/recipients/strategy/ RecipientResolutionStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (4): schema:entity/teams/ team.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, include.json

## UserRecipientResolver.java
- 이 파일을 씀 (4): service:notifications/recipients/ RecipientResolver.java; service:notifications/recipients/strategy/impl/ AssigneeRecipientResolver.java, FollowerRecipientResolver.java, OwnerRecipientResolver.java
- 이 파일이 씀 (4): service:/ Entity.java; service:notifications/recipients/context/ Recipient.java; service:notifications/recipients/strategy/ RecipientResolutionStrategy.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (4): schema:entity/teams/ user.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, include.json
