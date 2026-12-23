# openmetadata-service/src/main/java/org/openmetadata/service/alerting/matching

알림 규칙 일치 판정. AlertMatching 이 이벤트가 알림 소스·조건·워터마크에 맞는지 정하고 AlertsRuleEvaluator 가 소유자, FQN, 이벤트 유형, 테스트 결과를 SpEL 로 비교한다.

## AlertMatching.java
- 이 파일을 씀 (3): service:alerting/ AlertDiagnostics.java, AlertPublisher.java; service:alerting/definition/ StoredRules.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:alerting/matching/ AlertsRuleEvaluator.java; service:exception/ CatalogExceptionMessage.java; service:security/policyevaluator/ CompiledRule.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (8): schema:entity/data/ pipeline.json; schema:entity/feed/ conversation.json, thread.json; schema:events/ eventFilterRule.json, eventSubscription.json; schema:events/api/ createEventSubscription.json; schema:type/ changeEvent.json, entityHistory.json

## AlertsRuleEvaluator.java
- 이 파일을 씀 (10): service:alerting/audience/ AssigneeRecipientResolver.java, ConversationLineageResolver.java, DataContractLineageResolver.java, FollowerRecipientResolver.java, MentionRecipientResolver.java, OwnerRecipientResolver.java, TestCaseLineageResolver.java, TestSuiteLineageResolver.java; service:alerting/matching/ AlertMatching.java; service:security/policyevaluator/ ExpressionValidator.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:events/ ChangeEvents.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, TaskRepository.java; service:resources/feeds/ MessageParser.java; service:util/ EntityUtil.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, Function.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java
- 쓰는 스키마 (17): schema:entity/data/ dataContract.json, pipeline.json; schema:entity/feed/ conversation.json, conversationReply.json, thread.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/tasks/ task.json; schema:entity/teams/ team.json, user.json; schema:tests/ basic.json, testCase.json, testSuite.json; schema:type/ changeEvent.json, entityHistory.json, entityReference.json, function.json, include.json
