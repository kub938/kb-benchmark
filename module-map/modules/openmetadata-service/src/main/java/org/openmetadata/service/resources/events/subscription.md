# openmetadata-service/src/main/java/org/openmetadata/service/resources/events/subscription

이벤트 구독(알림) REST API. EventSubscriptionResource 가 구독의 목록·생성·수정·버전 이력을 처리하고 EventSubscriptionMapper 가 소비자 클래스를 검증한다.

## EventSubscriptionMapper.java
- 이 파일을 씀 (2): service:apps/ ApplicationHandler.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/channel/ DestinationSecrets.java; service:events/consumer/ Consumers.java; service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:events/api/ createEventSubscription.json

## EventSubscriptionResource.java
- 이 파일을 씀 (1): service:jdbi3/ EventSubscriptionRepository.java
- 이 파일이 씀 (28): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:alerting/ AlertDiagnostics.java, AlertLimits.java, TestSends.java; service:alerting/channel/ Destination.java, DestinationStatuses.java, DestinationValidation.java; service:alerting/definition/ AlertCatalog.java, EventsSubscriptionRegistry.java, SourceCapabilities.java; service:alerting/delivery/ AlertFactory.java; service:events/consumer/ Consumers.java, EventPublisherException.java; service:events/consumer/schedule/ AlertJobs.java, EventSubscriptionScheduler.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EventSubscriptionRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/events/subscription/ EventSubscriptionMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (17): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:events/ eventSubscription.json, failedEventResponse.json, filterResourceDescriptor.json, subscriptionResourceDescriptor.json, subscriptionStatus.json, testDestinationStatus.json; schema:events/api/ alertCapabilities.json, alertCapabilitiesRequest.json, alertSchedulingInfo.json, createEventSubscription.json, eventSubscriptionDiagnosticInfo.json, eventsRecord.json, testEventSubscriptionDestination.json, typedEvent.json; schema:type/ changeEvent.json, entityHistory.json
- API (2): ui:rest/ alertsAPI.ts, observabilityAPI.ts
