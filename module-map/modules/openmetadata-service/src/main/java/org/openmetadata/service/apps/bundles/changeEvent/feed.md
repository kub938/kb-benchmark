# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/changeEvent/feed

ActivityStreamPublisher. 변경 이벤트를 activity_stream 테이블에 기록하고 활동 이벤트를 브로드캐스트한다.

## ActivityStreamPublisher.java
- 이 파일을 씀 (1): service:apps/bundles/changeEvent/ AlertFactory.java
- 이 파일이 씀 (9): service:/ Entity.java; service:apps/bundles/changeEvent/ Destination.java; service:events/errors/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java; service:jdbi3/ ActivityStreamRepository.java; service:notifications/recipients/context/ Recipient.java; service:socket/ WebSocketManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/activity/ activityEvent.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, changeEventType.json
