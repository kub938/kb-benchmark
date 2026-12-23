# openmetadata-service/src/main/java/org/openmetadata/service/alerting/definition

알림 정의와 조건 구성. AlertCatalog 가 감시 대상·필터·트리거를 읽고 AlertConditions, AlertDefinition 이 사용자 선택을 저장 규칙으로 만들며 SeveralSources 가 다중 소스를 합친다.

## AlertCatalog.java
- 이 파일을 씀 (2): service:alerting/definition/ EventsSubscriptionRegistry.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/definition/ AlertCatalogException.java, ResourceEventTypes.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:events/ alertCatalog.json, alertCatalogLabels.json, alertCatalogSource.json, eventFilterRule.json, eventSubscription.json, filterResourceDescriptor.json; schema:events/api/ createEventSubscription.json

## AlertCatalogException.java
- 이 파일을 씀 (1): service:alerting/definition/ AlertCatalog.java

## AlertConditions.java
- 이 파일을 씀 (2): service:alerting/definition/ AlertDefinition.java, SeveralSources.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/definition/ EventsSubscriptionRegistry.java, SeveralSources.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:events/ eventFilterRule.json, eventSubscription.json, filterResourceDescriptor.json; schema:events/api/ createEventSubscription.json

## AlertDefinition.java
- 이 파일을 씀 (1): service:alerting/definition/ AlertDefinitionPolicy.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/definition/ AlertConditions.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:events/api/ createEventSubscription.json

## AlertDefinitionPolicy.java
- 이 파일을 씀 (1): service:jdbi3/ EventSubscriptionRepository.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/definition/ AlertDefinition.java, StoredRules.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:events/api/ createEventSubscription.json

## EventsSubscriptionRegistry.java
- 이 파일을 씀 (4): service:alerting/definition/ AlertConditions.java, SeveralSources.java, SourceCapabilities.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (4): service:/ Entity.java; service:alerting/definition/ AlertCatalog.java; service:exception/ CatalogExceptionMessage.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:events/ alertCatalogSource.json, eventFilterRule.json, eventSubscription.json, filterResourceDescriptor.json; schema:events/api/ createEventSubscription.json

## ResourceEventTypes.java
- 이 파일을 씀 (3): service:alerting/definition/ AlertCatalog.java, SourceCapabilities.java, UnreachableSource.java
- 이 파일이 씀 (1): service:/ Entity.java
- 쓰는 스키마 (1): schema:type/ changeEventType.json

## SeveralSources.java
- 이 파일을 씀 (2): service:alerting/definition/ AlertConditions.java, SourceCapabilities.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/definition/ AlertConditions.java, EventsSubscriptionRegistry.java
- 쓰는 스키마 (5): schema:events/ alertCatalogSource.json, eventFilterRule.json, eventSubscription.json, filterResourceDescriptor.json; schema:events/api/ createEventSubscription.json

## SourceCapabilities.java
- 이 파일을 씀 (1): service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/definition/ EventsSubscriptionRegistry.java, ResourceEventTypes.java, SeveralSources.java, UnreachableSource.java
- 쓰는 스키마 (8): schema:events/ eventFilterRule.json, eventSubscription.json, filterResourceDescriptor.json; schema:events/api/ alertCapabilities.json, alertCapabilitiesRequest.json, alertConditionCapability.json, alertSourceCapability.json, createEventSubscription.json

## StoredRules.java
- 이 파일을 씀 (1): service:alerting/definition/ AlertDefinitionPolicy.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/matching/ AlertMatching.java
- 쓰는 스키마 (2): schema:events/ eventFilterRule.json, eventSubscription.json

## UnreachableSource.java
- 이 파일을 씀 (1): service:alerting/definition/ SourceCapabilities.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:alerting/definition/ ResourceEventTypes.java
- 쓰는 스키마 (2): schema:events/ eventSubscription.json, filterResourceDescriptor.json
