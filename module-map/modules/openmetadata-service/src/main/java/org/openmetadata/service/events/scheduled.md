# openmetadata-service/src/main/java/org/openmetadata/service/events/scheduled

주기 실행 작업. EventSubscriptionScheduler 가 알림 구독 발행을 예약하고 DatabseAndSearchServiceStatusJob 이 DB 와 검색 서비스 상태를 점검한다.

## DatabseAndSearchServiceStatusJob.java
- 이 파일을 씀 (1): service:events/scheduled/ ServicesStatusJobHandler.java
- 이 파일이 씀 (5): service:/ Entity.java; service:apps/bundles/searchIndex/ SearchIndexMetrics.java; service:events/scheduled/ ServicesStatusJobHandler.java; service:search/ SearchHealthStatus.java, SearchRepository.java

## EventSubscriptionScheduler.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java; service:apps/ ApplicationHandler.java; service:jdbi3/ EventSubscriptionRepository.java; service:resources/events/subscription/ EventSubscriptionResource.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:apps/bundles/changeEvent/ AbstractEventConsumer.java, AlertPublisher.java; service:audit/ AuditLogConsumer.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:events/subscription/ AlertUtil.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, EventSubscriptionRepository.java, HikariCPDataSourceFactory.java, QuartzConnectionProvider.java; service:jdbi3/locator/ ConnectionType.java; service:util/ ChangeEventJsonUtils.java, DIContainer.java, FreshReadScope.java, OpenMetadataConnectionBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java
- 쓰는 스키마 (8): schema:events/ eventSubscription.json, eventSubscriptionOffset.json, failedEventResponse.json, subscriptionStatus.json; schema:events/api/ eventSubscriptionDiagnosticInfo.json, eventsRecord.json, typedEvent.json; schema:type/ changeEvent.json

## ReportsHandler.java

## ServicesStatusJobHandler.java
- 이 파일을 씀 (5): service:/ OpenMetadataApplication.java; service:events/scheduled/ DatabseAndSearchServiceStatusJob.java; service:jdbi3/ SystemRepository.java; service:search/elasticsearch/ ElasticSearchGenericManager.java; service:search/opensearch/ OpenSearchGenericManager.java
- 이 파일이 씀 (2): service:events/scheduled/ DatabseAndSearchServiceStatusJob.java; service:monitoring/ EventMonitorConfiguration.java
