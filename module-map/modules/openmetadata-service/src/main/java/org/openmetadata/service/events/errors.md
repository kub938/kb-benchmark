# openmetadata-service/src/main/java/org/openmetadata/service/events/errors

이벤트 발행 실패를 나타내는 EventPublisherException 과, 재시도할 수 있는 일시적 오류를 뜻하는 RetriableException.

## EventPublisherException.java
- 이 파일을 씀 (14): service:apps/bundles/changeEvent/ AbstractEventConsumer.java, AlertPublisher.java, Consumer.java, Destination.java; service:apps/bundles/changeEvent/email/ EmailPublisher.java; service:apps/bundles/changeEvent/feed/ ActivityStreamPublisher.java; service:apps/bundles/changeEvent/gchat/ GChatPublisher.java; service:apps/bundles/changeEvent/generic/ GenericPublisher.java; service:apps/bundles/changeEvent/msteams/ MSTeamsPublisher.java; service:apps/bundles/changeEvent/slack/ SlackEventPublisher.java; service:events/errors/ RetriableException.java; service:governance/workflows/ WorkflowEventConsumer.java; service:resources/events/subscription/ EventSubscriptionResource.java; service:util/ SubscriptionUtil.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## RetriableException.java
- 이 파일을 씀 (1): service:search/ SearchRetriableException.java
- 이 파일이 씀 (1): service:events/errors/ EventPublisherException.java
