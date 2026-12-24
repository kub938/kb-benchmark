# openmetadata-service/src/main/java/org/openmetadata/service/socket

웹소켓 푸시 피드. WebSocketManager 가 사용자별 소켓을 관리하고 SocketAddressFilter 가 핸드셰이크 토큰을 검증하며 Redis, DB, Noop WebSocketRelay 가 서버 간 전달을 맡는다. OpenMetadataAssetServlet 은 UI 정적 파일을 서빙한다.

## DbWebSocketRelay.java
- 이 파일이 씀 (3): service:socket/ WebSocketManager.java, WebSocketRelay.java, WsRelayDAO.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## FeedServlet.java
- 이 파일이 씀 (1): service:socket/ WebSocketManager.java

## HandshakeIdentity.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java; service:socket/ Jetty12WebSocketHandler.java, SocketAddressFilter.java, WebSocketManager.java

## HandshakeRejectedException.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:socket/ SocketAddressFilter.java

## HeaderRequestWrapper.java
- 이 파일을 씀 (1): service:socket/ SocketAddressFilter.java

## Jetty12WebSocketHandler.java
- 이 파일이 씀 (1): service:socket/ HandshakeIdentity.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## NoopWebSocketRelay.java
- 이 파일을 씀 (1): service:socket/ WebSocketManager.java
- 이 파일이 씀 (1): service:socket/ WebSocketRelay.java

## OpenMetadataAssetServlet.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (6): service:config/ OMWebConfiguration.java; service:config/web/ CspHeaderFactory.java, HeaderFactory.java; service:exception/ OMErrorPageHandler.java; service:resources/system/ IndexResource.java; service:security/ CspNonceHandler.java

## PushFeedSocketPolicy.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:socket/ WebSocketManager.java
- 쓰는 스키마 (1): schema:entity/services/connections/metadata/ openMetadataConnection.json

## PushFeedUserPresence.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): service:/ Entity.java; service:exception/ EntityNotFoundException.java
- 쓰는 스키마 (1): schema:type/ include.json

## RedisWebSocketRelay.java
- 이 파일이 씀 (5): service:cache/ CacheConfig.java, RedisURIFactory.java; service:socket/ WebSocketManager.java, WebSocketRelay.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## SocketAddressFilter.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java; service:/ OpenMetadataApplication.java
- 이 파일이 씀 (14): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:security/ AuthenticationException.java, JwtFilter.java, SecurityUtil.java; service:security/credentials/ CredentialUnavailableException.java; service:security/jwt/ JWTTokenGenerator.java; service:security/session/ SessionCookieUtil.java, SessionService.java, SessionStatus.java, UserSession.java; service:socket/ HandshakeIdentity.java, HandshakeRejectedException.java, HeaderRequestWrapper.java
- 쓰는 스키마 (5): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:type/ entityReference.json, include.json

## SocketTokenExpiries.java
- 이 파일을 씀 (1): service:socket/ WebSocketManager.java

## WebSocketManager.java
- 이 파일을 씀 (20): service:/ OpenMetadataApplication.java; service:alerting/channel/feed/ ActivityStreamPublisher.java; service:apps/bundles/cache/ CacheWarmupApp.java; service:apps/bundles/dataRetention/ DataRetention.java; service:apps/bundles/insights/ DataInsightsApp.java; service:apps/bundles/rdf/ RdfIndexApp.java; service:apps/bundles/searchIndex/ ReindexingOrchestrator.java; service:apps/bundles/searchIndex/distributed/ DistributedJobStatsAggregator.java; service:apps/bundles/searchIndex/listeners/ QuartzProgressListener.java; service:apps/scheduler/ AppScheduler.java, OmAppJobListener.java; service:cache/ CacheBundle.java; service:csv/ CsvImportExportJobHandler.java; service:jdbi3/ DataInsightSystemChartRepository.java, UserRepository.java; service:jobs/ GenericBackgroundWorker.java; service:socket/ DbWebSocketRelay.java, FeedServlet.java, RedisWebSocketRelay.java; service:util/ WebsocketNotificationHandler.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CoreRelationshipDAOs.java; service:security/session/ SessionProviders.java, SessionService.java, SessionStatus.java; service:socket/ HandshakeIdentity.java, NoopWebSocketRelay.java, PushFeedSocketPolicy.java, SocketTokenExpiries.java, WebSocketRelay.java
- 쓰는 스키마 (2): schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:type/ include.json

## WebSocketRelay.java
- 이 파일을 씀 (5): service:/ OpenMetadataApplication.java; service:socket/ DbWebSocketRelay.java, NoopWebSocketRelay.java, RedisWebSocketRelay.java, WebSocketManager.java

## WsRelayDAO.java
- 이 파일을 씀 (1): service:socket/ DbWebSocketRelay.java
