# openmetadata-service/src/main/java/org/openmetadata/service/notifications/recipients/strategy

수신자 결정 전략의 인터페이스. RecipientResolutionStrategy 가 대상 범주별로 수신자를 풀어내는 resolve 규약을 정한다.

## RecipientResolutionStrategy.java
- 이 파일을 씀 (10): service:notifications/recipients/ RecipientResolver.java; service:notifications/recipients/downstream/impl/ LineageBasedDownstreamHandler.java; service:notifications/recipients/strategy/impl/ AdminRecipientResolver.java, AssigneeRecipientResolver.java, ExternalRecipientResolver.java, FollowerRecipientResolver.java, MentionRecipientResolver.java, OwnerRecipientResolver.java, TeamRecipientResolver.java, UserRecipientResolver.java
- 이 파일이 씀 (2): service:notifications/recipients/context/ Recipient.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json
