# openmetadata-service/src/main/java/org/openmetadata/service/notifications/recipients

알림 수신자 결정의 진입점. RecipientResolver 가 구독 대상 유형에 따라 전략을 골라 이벤트의 수신자를 이메일과 웹훅 수신자로 풀어낸다.

## RecipientResolver.java
- 이 파일을 씀 (3): service:apps/bundles/changeEvent/ AbstractEventConsumer.java, AlertPublisher.java; service:util/ SubscriptionUtil.java
- 이 파일이 씀 (20): service:/ Entity.java; service:notifications/recipients/context/ Recipient.java; service:notifications/recipients/downstream/ EntityLineageResolver.java; service:notifications/recipients/downstream/impl/ ConversationLineageResolver.java, DataContractLineageResolver.java, DefaultLineageResolver.java, LineageBasedDownstreamHandler.java, TestCaseLineageResolver.java, TestSuiteLineageResolver.java; service:notifications/recipients/strategy/ RecipientResolutionStrategy.java; service:notifications/recipients/strategy/impl/ AdminRecipientResolver.java, AssigneeRecipientResolver.java, ExternalRecipientResolver.java, FollowerRecipientResolver.java, MentionRecipientResolver.java, OwnerRecipientResolver.java, TeamRecipientResolver.java, UserRecipientResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/events/ webhook.json; schema:events/ emailAlertConfig.json, eventSubscription.json; schema:type/ changeEvent.json
