# openmetadata-service/src/main/java/org/openmetadata/service/notifications/recipients/downstream/impl

리니지 기반 하위 수신자 구현. LineageBasedDownstreamHandler 가 LineageGraphExplorer 로 따라가고, 테스트 케이스, 테스트 스위트, 데이터 계약, 스레드별 Resolver 가 부모 엔티티를 찾는다.

## DataContractLineageResolver.java
- 이 파일을 씀 (1): service:notifications/recipients/ RecipientResolver.java
- 이 파일이 씀 (4): service:/ Entity.java; service:events/subscription/ AlertsRuleEvaluator.java; service:notifications/recipients/downstream/ EntityLineageResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:entity/data/ dataContract.json; schema:type/ changeEvent.json, entityReference.json, include.json

## DefaultLineageResolver.java
- 이 파일을 씀 (1): service:notifications/recipients/ RecipientResolver.java
- 이 파일이 씀 (1): service:notifications/recipients/downstream/ EntityLineageResolver.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, entityReference.json

## LineageBasedDownstreamHandler.java
- 이 파일을 씀 (1): service:notifications/recipients/ RecipientResolver.java
- 이 파일이 씀 (7): service:/ Entity.java; service:notifications/recipients/context/ Recipient.java; service:notifications/recipients/downstream/ DownstreamHandler.java, EntityLineageResolver.java; service:notifications/recipients/strategy/ RecipientResolutionStrategy.java; service:util/ LineageGraphExplorer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (3): schema:events/ eventSubscription.json; schema:type/ changeEvent.json, entityReference.json

## TestCaseLineageResolver.java
- 이 파일을 씀 (1): service:notifications/recipients/ RecipientResolver.java
- 이 파일이 씀 (5): service:/ Entity.java; service:events/subscription/ AlertsRuleEvaluator.java; service:notifications/recipients/downstream/ EntityLineageResolver.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:tests/ testCase.json; schema:type/ changeEvent.json, entityReference.json, include.json

## TestSuiteLineageResolver.java
- 이 파일을 씀 (1): service:notifications/recipients/ RecipientResolver.java
- 이 파일이 씀 (5): service:/ Entity.java; service:events/subscription/ AlertsRuleEvaluator.java; service:notifications/recipients/downstream/ EntityLineageResolver.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (6): schema:tests/ basic.json, testCase.json, testSuite.json; schema:type/ changeEvent.json, entityReference.json, include.json

## ThreadLineageResolver.java
- 이 파일을 씀 (1): service:notifications/recipients/ RecipientResolver.java
- 이 파일이 씀 (3): service:/ Entity.java; service:events/subscription/ AlertsRuleEvaluator.java; service:notifications/recipients/downstream/ EntityLineageResolver.java
- 쓰는 스키마 (3): schema:entity/feed/ thread.json; schema:type/ changeEvent.json, entityReference.json
