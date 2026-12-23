# openmetadata-service/src/main/java/org/openmetadata/service/resources/events/subscription

알림 구독(EventSubscription) REST 리소스. EventSubscriptionResource 가 알림 조회, 생성, 수정과 테스트 전송을 맡고 DestinationTestSecrets 가 테스트 목적지의 비밀값을 처리한다.

## DestinationTestSecrets.java
- 이 파일을 씀 (2): service:resources/events/ NotificationTemplateResource.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (7): service:/ Entity.java; service:alerting/channel/ DestinationSecretGuards.java, DestinationSecrets.java; service:jdbi3/ EventSubscriptionRepository.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:events/ eventSubscription.json

## EventSubscriptionMapper.java
- 이 파일을 씀 (1): service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:events/consumer/ Consumers.java; service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:events/api/ createEventSubscription.json

## EventSubscriptionResource.java
- 이 파일을 씀 (1): service:jdbi3/ EventSubscriptionRepository.java
- 이 파일이 씀 (34): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:alerting/ AlertDiagnostics.java, AlertLimits.java, TestSends.java; service:alerting/channel/ Destination.java, DestinationSecrets.java, DestinationStatuses.java, DestinationValidation.java; service:alerting/definition/ AlertCatalog.java, EventsSubscriptionRegistry.java, SourceCapabilities.java; service:alerting/delivery/ AlertFactory.java; service:events/consumer/ Consumers.java, EventPublisherException.java; service:events/consumer/schedule/ AlertJobs.java, EventSubscriptionScheduler.java; service:exception/ EntityNotFoundException.java; service:glossary/ GlossaryTermPropertyVisibility.java; service:jdbi3/ EventSubscriptionRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/events/subscription/ DestinationTestSecrets.java, EventSubscriptionMapper.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ OperationContext.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (18): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:events/ eventSubscription.json, failedEvent.json, failedEventResponse.json, filterResourceDescriptor.json, subscriptionResourceDescriptor.json, subscriptionStatus.json, testDestinationStatus.json; schema:events/api/ alertCapabilities.json, alertCapabilitiesRequest.json, alertSchedulingInfo.json, createEventSubscription.json, eventSubscriptionDiagnosticInfo.json, eventsRecord.json, testEventSubscriptionDestination.json, typedEvent.json; schema:type/ changeEvent.json, entityHistory.json
- API (2): ui:rest/ alertsAPI.ts, observabilityAPI.ts
