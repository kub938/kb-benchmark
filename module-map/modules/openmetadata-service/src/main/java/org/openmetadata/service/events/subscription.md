# openmetadata-service/src/main/java/org/openmetadata/service/events/subscription

알림(구독) 규칙을 평가하는 서버 모듈. AlertUtil 이 조건식을 검증하고 shouldTriggerAlert 로 발송 여부를 정하며, AlertsRuleEvaluator 가 소스·소유자·FQN·이벤트 유형 조건을 판정한다. EventsSubscriptionRegistry 와 ResourceEventTypes 는 리소스별 알림 필터 설명자와 지원 이벤트 유형을 제공한다.

## AlertUtil.java
- 이 파일을 씀 (7): service:apps/bundles/changeEvent/ AbstractEventConsumer.java, Destination.java; service:events/scheduled/ EventSubscriptionScheduler.java; service:formatter/decorators/ MessageDecorator.java; service:jdbi3/ EventSubscriptionRepository.java; service:resources/events/subscription/ EventSubscriptionMapper.java, EventSubscriptionResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/changeEvent/ AbstractEventConsumer.java; service:events/subscription/ AlertsRuleEvaluator.java, EventsSubscriptionRegistry.java; service:exception/ CatalogExceptionMessage.java; service:security/policyevaluator/ CompiledRule.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:entity/feed/ thread.json; schema:events/ eventFilterRule.json, eventSubscription.json, eventSubscriptionOffset.json, statusContext.json, subscriptionStatus.json, testDestinationStatus.json; schema:events/api/ createEventSubscription.json; schema:type/ changeEvent.json

## AlertsRuleEvaluator.java
- 이 파일을 씀 (12): service:events/subscription/ AlertUtil.java; service:formatter/decorators/ MessageDecorator.java; service:notifications/recipients/downstream/impl/ DataContractLineageResolver.java, TestCaseLineageResolver.java, TestSuiteLineageResolver.java, ThreadLineageResolver.java; service:notifications/recipients/strategy/impl/ AssigneeRecipientResolver.java, FollowerRecipientResolver.java, MentionRecipientResolver.java, OwnerRecipientResolver.java; service:util/ FeedUtils.java, SubscriptionUtil.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:formatter/util/ FormatterUtil.java; service:jdbi3/ TaskRepository.java; service:resources/feeds/ MessageParser.java; service:util/ EntityUtil.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, Function.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java
- 쓰는 스키마 (15): schema:entity/data/ dataContract.json, pipeline.json; schema:entity/feed/ thread.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/tasks/ task.json; schema:entity/teams/ team.json, user.json; schema:tests/ basic.json, testCase.json, testSuite.json; schema:type/ changeEvent.json, entityHistory.json, entityReference.json, function.json, include.json

## EventsSubscriptionRegistry.java
- 이 파일을 씀 (2): service:events/subscription/ AlertUtil.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (1): service:exception/ CatalogExceptionMessage.java
- 쓰는 스키마 (1): schema:events/ filterResourceDescriptor.json

## ResourceEventTypes.java
- 이 파일을 씀 (1): service:resources/events/subscription/ EventSubscriptionResource.java
- 쓰는 스키마 (1): schema:type/ changeEventType.json
