# openmetadata-service/src/main/java/org/openmetadata/service/notifications/recipients/downstream

리니지 기반 하위(downstream) 수신자 결정의 인터페이스. DownstreamHandler 와 엔티티를 리니지 가능한 부모로 바꾸는 EntityLineageResolver 가 있다.

## DownstreamHandler.java
- 이 파일을 씀 (1): service:notifications/recipients/downstream/impl/ LineageBasedDownstreamHandler.java
- 이 파일이 씀 (2): service:notifications/recipients/context/ Recipient.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## EntityLineageResolver.java
- 이 파일을 씀 (7): service:notifications/recipients/ RecipientResolver.java; service:notifications/recipients/downstream/impl/ ConversationLineageResolver.java, DataContractLineageResolver.java, DefaultLineageResolver.java, LineageBasedDownstreamHandler.java, TestCaseLineageResolver.java, TestSuiteLineageResolver.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, entityReference.json
