# openmetadata-service/src/main/java/org/openmetadata/service/socket

WebSocket 알림 전달. WebSocketManager, Jetty12WebSocketHandler, 다중 서버 중계(DbWebSocketRelay, RedisWebSocketRelay), SocketAddressFilter 인증과 OpenMetadataAssetServlet 정적 화면 제공을 맡는다.

## DbWebSocketRelay.java
- 이 파일이 씀 (3): service:socket/ WebSocketManager.java, WebSocketRelay.java, WsRelayDAO.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## FeedServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (1): service:socket/ WebSocketManager.java

## HeaderRequestWrapper.java
- 이 파일을 씀 (1): service:socket/ SocketAddressFilter.java

## Jetty12WebSocketHandler.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## NoopWebSocketRelay.java
- 이 파일을 씀 (1): service:socket/ WebSocketManager.java
- 이 파일이 씀 (1): service:socket/ WebSocketRelay.java

## OpenMetadataAssetServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (6): service:config/ OMWebConfiguration.java; service:config/web/ CspHeaderFactory.java, HeaderFactory.java; service:exception/ OMErrorPageHandler.java; service:resources/system/ IndexResource.java; service:security/ CspNonceHandler.java

## RedisWebSocketRelay.java
- 이 파일이 씀 (5): service:cache/ CacheConfig.java, RedisURIFactory.java; service:socket/ WebSocketManager.java, WebSocketRelay.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## SocketAddressFilter.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java; service:/ OpenMetadataApplication.java
- 이 파일이 씀 (11): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:security/ AuthenticationException.java, JwtFilter.java, SecurityUtil.java; service:security/jwt/ JWTTokenGenerator.java; service:security/session/ SessionCookieUtil.java, SessionService.java, SessionStatus.java, UserSession.java; service:socket/ HeaderRequestWrapper.java
- 쓰는 스키마 (4): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:type/ entityReference.json, include.json

## WebSocketManager.java
- 이 파일을 씀 (19): service:/ OpenMetadataApplication.java; service:alerting/channel/feed/ ActivityStreamPublisher.java; service:apps/bundles/cache/ CacheWarmupApp.java; service:apps/bundles/dataRetention/ DataRetention.java; service:apps/bundles/insights/ DataInsightsApp.java; service:apps/bundles/rdf/ RdfIndexApp.java; service:apps/bundles/searchIndex/ ReindexingOrchestrator.java; service:apps/bundles/searchIndex/distributed/ DistributedJobStatsAggregator.java; service:apps/bundles/searchIndex/listeners/ QuartzProgressListener.java; service:apps/scheduler/ AppScheduler.java, OmAppJobListener.java; service:cache/ CacheBundle.java; service:csv/ CsvImportExportJobHandler.java; service:jdbi3/ DataInsightSystemChartRepository.java; service:jobs/ GenericBackgroundWorker.java; service:socket/ DbWebSocketRelay.java, FeedServlet.java, RedisWebSocketRelay.java; service:util/ WebsocketNotificationHandler.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CoreRelationshipDAOs.java; service:security/session/ SessionService.java, SessionStatus.java; service:socket/ NoopWebSocketRelay.java, WebSocketRelay.java
- 쓰는 스키마 (1): schema:type/ include.json

## WebSocketRelay.java
- 이 파일을 씀 (5): service:/ OpenMetadataApplication.java; service:socket/ DbWebSocketRelay.java, NoopWebSocketRelay.java, RedisWebSocketRelay.java, WebSocketManager.java

## WsRelayDAO.java
- 이 파일을 씀 (1): service:socket/ DbWebSocketRelay.java
