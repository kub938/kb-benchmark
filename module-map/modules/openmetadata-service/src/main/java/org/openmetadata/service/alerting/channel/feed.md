# openmetadata-service/src/main/java/org/openmetadata/service/alerting/channel/feed

서버 내부 활동 피드 알림 채널. FeedChannel 과 ActivityStreamPublisher 가 변경 이벤트를 activity_stream 테이블에 기록한다.

## ActivityStreamPublisher.java
- 이 파일을 씀 (1): service:alerting/channel/feed/ FeedChannel.java
- 이 파일이 씀 (9): service:/ Entity.java; service:alerting/audience/ Recipient.java; service:alerting/channel/ Destination.java; service:events/consumer/ EventPublisherException.java; service:exception/ CatalogExceptionMessage.java; service:jdbi3/ ActivityStreamRepository.java; service:socket/ WebSocketManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/activity/ activityEvent.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json, changeEventType.json

## FeedChannel.java
- 이 파일을 씀 (1): service:alerting/channel/builtin/ BuiltInChannels.java
- 이 파일이 씀 (5): service:alerting/audience/ AddressDirectory.java; service:alerting/channel/ Channel.java, ComposedChannel.java, ConfigRules.java; service:alerting/channel/feed/ ActivityStreamPublisher.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json
