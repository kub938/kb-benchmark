# openmetadata-service/src/main/java/org/openmetadata/service/monitoring

Micrometer 기반 메트릭과 모니터링. MicrometerBundle, JdbiMetricsPlugin, Jetty 메트릭, RequestLatencyContext 요청 지연 측정, IngestionProgressTracker, 서비스 상태 점검 Job을 제공한다.

## DatabseAndSearchServiceStatusJob.java
- 이 파일을 씀 (1): service:monitoring/ ServicesStatusJobHandler.java
- 이 파일이 씀 (5): service:/ Entity.java; service:apps/bundles/searchIndex/ SearchIndexMetrics.java; service:monitoring/ ServicesStatusJobHandler.java; service:search/ SearchHealthStatus.java, SearchRepository.java

## EventMonitorConfiguration.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java, OpenMetadataApplicationConfig.java; service:monitoring/ MicrometerBundle.java, ServicesStatusJobHandler.java
- 쓰는 스키마 (1): schema:monitoring/ eventMonitorProvider.json

## IngestionProgressTracker.java
- 설명: 수집 진행 상태를 보관한다. routeToService 가 서비스 FQN 별 serviceActiveRuns 에 run 을 기록하고 서비스 리스너에 알린다. dropRunIfTerminal 은 PIPELINE_COMPLETE 나 ERROR 일 때만 run 을 지운다. ServiceProgressStreamer 가 리스너 등록과 스냅샷 조회에 쓴다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (5): service:jdbi3/ IngestionPipelineRepository.java; service:monitoring/ MicrometerBundle.java, ServiceProgressStreamer.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java, ServiceProgressSubscriber.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (4): schema:entity/services/ingestionPipelines/ ingestionPipeline.json, operationMetrics.json, progressUpdate.json, serviceProgressEvent.json

## JdbiMetricsPlugin.java
- 이 파일이 씀 (1): service:monitoring/ OpenMetadataMetrics.java

## JettyMetrics.java
- 이 파일을 씀 (3): service:monitoring/ JettyMetricsIntegration.java, RequestMetricsFilter.java; service:resources/system/ DiagnosticsResource.java

## JettyMetricsIntegration.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): service:monitoring/ JettyMetrics.java, RequestMetricsFilter.java

## JettyQoSIntegration.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:config/ QoSConfiguration.java

## LatencyPhase.java
- 이 파일을 씀 (6): service:monitoring/ LatencyPhaseFilter.java; service:resources/ EntityResource.java; service:resources/databases/ TableResource.java; service:resources/search/ SearchResource.java; service:resources/system/ SystemResource.java; service:resources/version/ VersionResource.java

## LatencyPhaseFilter.java
- 이 파일을 씀 (1): service:monitoring/ MicrometerBundle.java
- 이 파일이 씀 (2): service:monitoring/ LatencyPhase.java, RequestLatencyContext.java

## MetricUtils.java
- 이 파일을 씀 (3): service:monitoring/ MetricsRequestFilter.java, OpenMetadataMetrics.java, RequestLatencyContext.java

## MetricsRequestFilter.java
- 이 파일을 씀 (1): service:monitoring/ MicrometerBundle.java
- 이 파일이 씀 (3): service:monitoring/ MetricUtils.java, OpenMetadataMetrics.java, RequestLatencyContext.java

## MicrometerBundle.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java
- 이 파일이 씀 (11): service:/ OpenMetadataApplicationConfig.java; service:apps/bundles/searchIndex/ ReindexingMetrics.java; service:monitoring/ EventMonitorConfiguration.java, IngestionProgressTracker.java, LatencyPhaseFilter.java, MetricsRequestFilter.java, OntologyMetrics.java, OpenMetadataMetrics.java, RequestLatencyContext.java, StreamableLogsMetrics.java, UserMetricsServlet.java

## OntologyMetrics.java
- 이 파일을 씀 (11): service:apps/bundles/rdf/ RdfIndexApp.java; service:monitoring/ MicrometerBundle.java; service:ontology/ OntologyAiService.java, OntologyEditLeasePolicy.java, OntologyPackInstaller.java; service:rdf/ GlossaryRdfImporter.java, OntologySparqlQueryValidator.java, RdfLiveWriteStore.java, RdfLiveWriter.java; service:rdf/maintenance/ RdfStorageMaintenanceService.java; service:rdf/storage/ JenaFusekiStorage.java

## OpenMetadataMetrics.java
- 이 파일을 씀 (3): service:monitoring/ JdbiMetricsPlugin.java, MetricsRequestFilter.java, MicrometerBundle.java
- 이 파일이 씀 (1): service:monitoring/ MetricUtils.java

## RequestLatencyContext.java
- 이 파일을 씀 (24): service:jdbi3/ ContainerRepository.java, EntityRepository.java, TableRepository.java; service:lineage/ LineageSceneTasks.java; service:monitoring/ LatencyPhaseFilter.java, MetricsRequestFilter.java, MicrometerBundle.java; service:rdf/ RdfLiveWriter.java; service:resources/ EntityResource.java; service:resources/filters/ ETagResponseFilter.java; service:search/ SearchEntityTypeCounts.java, SearchRepository.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchDataInsightAggregatorManager.java, ElasticSearchSearchManager.java, EsUtils.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchDataInsightAggregatorManager.java, OpenSearchSearchManager.java, OsUtils.java; service:security/ DefaultAuthorizer.java, JwtFilter.java; service:util/ RequestEntityCache.java; service:util/jdbi/ OMSqlLogger.java
- 이 파일이 씀 (1): service:monitoring/ MetricUtils.java

## RequestMetricsFilter.java
- 이 파일을 씀 (1): service:monitoring/ JettyMetricsIntegration.java
- 이 파일이 씀 (1): service:monitoring/ JettyMetrics.java

## ServiceProgressStreamer.java
- 설명: 서비스 단위 SSE 를 한 연결로 묶는다. 연결 시 IngestionProgressTracker 의 서비스 리스너를 등록하고 실행 중 run 스냅샷을 먼저 보낸 뒤 이후 이벤트를 전달한다. 개별 run 의 종료로 연결을 닫지 않고 ProgressSseManager 가 연결 수를 관리한다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (1): service:jdbi3/ IngestionPipelineRepository.java
- 이 파일이 씀 (3): service:monitoring/ IngestionProgressTracker.java; service:resources/services/ingestionpipelines/ ProgressSseManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ serviceProgressEvent.json

## ServicesStatusJobHandler.java
- 이 파일을 씀 (5): service:/ OpenMetadataApplication.java; service:jdbi3/ SystemRepository.java; service:monitoring/ DatabseAndSearchServiceStatusJob.java; service:search/elasticsearch/ ElasticSearchGenericManager.java; service:search/opensearch/ OpenSearchGenericManager.java
- 이 파일이 씀 (2): service:monitoring/ DatabseAndSearchServiceStatusJob.java, EventMonitorConfiguration.java

## StreamableLogsMetrics.java
- 이 파일을 씀 (4): service:logstorage/ LogStorageFactory.java, S3LogStorage.java; service:monitoring/ MicrometerBundle.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java

## UserMetricsServlet.java
- 이 파일을 씀 (1): service:monitoring/ MicrometerBundle.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ CollectionDAO.java, ListFilter.java, UserRepository.java, AccessControlDAOs.java, EntityRepository.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (1): schema:entity/teams/ user.json
