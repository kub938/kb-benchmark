# openmetadata-service/src/main/java/org/openmetadata/service/resources/events/subscription

이벤트 구독(알림) REST API. EventSubscriptionResource 가 구독의 목록·생성·수정·버전 이력을 처리하고 EventSubscriptionMapper 가 소비자 클래스를 검증한다.

## EventSubscriptionMapper.java
- 이 파일을 씀 (2): service:apps/ ApplicationHandler.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:apps/bundles/changeEvent/ AbstractEventConsumer.java, AlertPublisher.java; service:events/subscription/ AlertUtil.java; service:fernet/ Fernet.java; service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:events/api/ createEventSubscription.json

## EventSubscriptionResource.java
- 이 파일을 씀 (1): service:jdbi3/ EventSubscriptionRepository.java
- 이 파일이 씀 (25): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:apps/bundles/changeEvent/ AlertFactory.java, Destination.java; service:events/errors/ EventPublisherException.java; service:events/scheduled/ EventSubscriptionScheduler.java; service:events/subscription/ AlertUtil.java, EventsSubscriptionRegistry.java, ResourceEventTypes.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, EventSubscriptionRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/events/subscription/ EventSubscriptionMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; service:util/ EntityUtil.java, URLValidator.java; service:util/email/ EmailUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (17): schema:entity/events/ webhook.json; schema:entity/events/authentication/ webhookOAuth2Config.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:events/ emailAlertConfig.json, eventFilterRule.json, eventSubscription.json, failedEventResponse.json, filterResourceDescriptor.json, subscriptionResourceDescriptor.json, subscriptionStatus.json, testDestinationStatus.json; schema:events/api/ createEventSubscription.json, eventSubscriptionDiagnosticInfo.json, eventsRecord.json, testEventSubscriptionDestination.json; schema:type/ changeEvent.json, entityHistory.json
- API (2): ui:rest/ alertsAPI.ts, observabilityAPI.ts
