# openmetadata-service/src/main/java/org/openmetadata/service/alerting/delivery

알림 한 번의 채널 전송 처리. TickChannels, ChannelDispatch 가 이벤트를 채널로 보내고 TargetResolver 가 목적지를 대상으로 바꾸며 TickHealth 가 목적지별 건강 상태를 집계한다.

## AlertFactory.java
- 이 파일을 씀 (2): service:alerting/ AlertPublisher.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (4): service:alerting/channel/ Channel.java, ChannelResolution.java, Destination.java; service:alerting/delivery/ UnservedDestination.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## ChannelDispatch.java
- 설명: 채널 하나의 전송을 맡는다. sendToTargets 가 TargetResolver 로 대상을 구하고, 대상도 실패한 조회도 없으면 nobodyAmong 문구(no <카테고리> with a <채널> address)로 notAttempted 를 기록한다. 소유자 없음과 주소 없음을 구분하지 않는다.
- 이 파일을 씀 (1): service:alerting/delivery/ TickChannels.java
- 이 파일이 씀 (20): service:alerting/audience/ RecipientResolver.java, Recipients.java; service:alerting/channel/ Channel.java, DeliveryMemory.java, Destination.java, DestinationSecrets.java, IsolatedSends.java, SendStatus.java, ConfigRules.java; service:alerting/content/ EventContent.java; service:alerting/delivery/ ChannelResult.java, Target.java, TargetResolver.java, TickHealth.java; service:events/consumer/ AlertingSettings.java, EventPublisherException.java, TickMemory.java; service:events/consumer/ledger/ DestinationOutcome.java; service:exception/ CatalogExceptionMessage.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ SubscriptionAction.java
- 쓰는 스키마 (3): schema:events/ eventSubscription.json, subscriptionStatus.json; schema:type/ changeEvent.json

## ChannelResult.java
- 이 파일을 씀 (2): service:alerting/delivery/ ChannelDispatch.java, TickChannels.java
- 이 파일이 씀 (4): service:alerting/channel/ Delivery.java; service:events/consumer/ EventPublisherException.java; service:events/consumer/ledger/ DestinationOutcome.java; service:exception/ CatalogExceptionMessage.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## Target.java
- 이 파일을 씀 (2): service:alerting/delivery/ ChannelDispatch.java, TargetResolver.java
- 이 파일이 씀 (1): service:alerting/audience/ Recipient.java
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## TargetResolver.java
- 이 파일을 씀 (1): service:alerting/delivery/ ChannelDispatch.java
- 이 파일이 씀 (3): service:alerting/audience/ Recipient.java, Recipients.java; service:alerting/delivery/ Target.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## TickChannels.java
- 이 파일을 씀 (1): service:alerting/ AlertPublisher.java
- 이 파일이 씀 (12): service:alerting/audience/ RecipientResolver.java; service:alerting/channel/ Channel.java, ChannelDelivery.java, ChannelResolution.java, Delivery.java, Destination.java; service:alerting/content/ EventContent.java; service:alerting/delivery/ ChannelDispatch.java, ChannelResult.java, TickHealth.java, UnservedDestination.java; service:events/consumer/ EventPublisherException.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## TickHealth.java
- 이 파일을 씀 (3): service:alerting/ AlertPublisher.java; service:alerting/delivery/ ChannelDispatch.java, TickChannels.java
- 이 파일이 씀 (2): service:alerting/channel/ DestinationStatuses.java; service:events/consumer/ledger/ DestinationOutcome.java
- 쓰는 스키마 (1): schema:events/ subscriptionStatus.json

## UnservedDestination.java
- 이 파일을 씀 (2): service:alerting/delivery/ AlertFactory.java, TickChannels.java
- 이 파일이 씀 (4): service:alerting/audience/ Recipient.java; service:alerting/channel/ Destination.java; service:events/consumer/ EventPublisherException.java; service:events/consumer/ledger/ DestinationOutcome.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ changeEvent.json
