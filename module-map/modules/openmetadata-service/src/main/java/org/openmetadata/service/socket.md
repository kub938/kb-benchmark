# openmetadata-service/src/main/java/org/openmetadata/service/socket

웹소켓과 정적 파일 서빙. WebSocketManager 가 사용자별 실시간 메시지를 보내고 Jetty12WebSocketHandler 가 연결을 처리하며 SocketAddressFilter 가 세션을 검증하고 OpenMetadataAssetServlet 이 UI 자산을 응답한다.

## FeedServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:socket/ WebSocketManager.java

## HeaderRequestWrapper.java
- 이 파일을 씀 (1): service:socket/ SocketAddressFilter.java

## Jetty12WebSocketHandler.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## OpenMetadataAssetServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (6): service:config/ OMWebConfiguration.java; service:config/web/ CspHeaderFactory.java, HeaderFactory.java; service:exception/ OMErrorPageHandler.java; service:resources/system/ IndexResource.java; service:security/ CspNonceHandler.java

## SocketAddressFilter.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java; service:/ OpenMetadataApplication.java
- 이 파일이 씀 (11): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:security/ AuthenticationException.java, JwtFilter.java, SecurityUtil.java; service:security/jwt/ JWTTokenGenerator.java; service:security/session/ SessionCookieUtil.java, SessionService.java, SessionStatus.java, UserSession.java; service:socket/ HeaderRequestWrapper.java
- 쓰는 스키마 (4): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:type/ entityReference.json, include.json

## WebSocketManager.java
- 이 파일을 씀 (17): service:/ OpenMetadataApplication.java; service:apps/bundles/cache/ CacheWarmupApp.java; service:apps/bundles/changeEvent/feed/ ActivityStreamPublisher.java; service:apps/bundles/dataRetention/ DataRetention.java; service:apps/bundles/insights/ DataInsightsApp.java; service:apps/bundles/rdf/ RdfIndexApp.java; service:apps/bundles/searchIndex/ ReindexingOrchestrator.java; service:apps/bundles/searchIndex/distributed/ DistributedJobStatsAggregator.java; service:apps/bundles/searchIndex/listeners/ QuartzProgressListener.java; service:apps/scheduler/ AppScheduler.java, OmAppJobListener.java; service:cache/ CacheBundle.java; service:csv/ CsvImportExportJobHandler.java; service:jdbi3/ DataInsightSystemChartRepository.java; service:jobs/ GenericBackgroundWorker.java; service:socket/ FeedServlet.java; service:util/ WebsocketNotificationHandler.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CoreRelationshipDAOs.java; service:security/session/ SessionService.java, SessionStatus.java
- 쓰는 스키마 (1): schema:type/ include.json
