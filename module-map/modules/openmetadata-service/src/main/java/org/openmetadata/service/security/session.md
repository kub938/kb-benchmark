# openmetadata-service/src/main/java/org/openmetadata/service/security/session

로그인 세션 저장소. SessionService 가 UserSession 을 만들고 갱신하며, JdbcSessionStore 와 RedisSessionStore 가 저장하고 SessionCookieUtil 이 세션 쿠키를 다룬다.

## CurrentKeySessionStore.java
- 이 파일을 씀 (1): service:security/session/ SessionStoreFactory.java
- 이 파일이 씀 (4): service:fernet/ KeyRing.java; service:security/session/ SessionStatus.java, SessionStore.java, UserSession.java

## JdbcSessionStore.java
- 이 파일을 씀 (2): service:security/session/ SessionStoreFactory.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (4): service:jdbi3/ SessionRepository.java; service:security/session/ SessionStatus.java, SessionStore.java, UserSession.java

## RedisSessionStore.java
- 이 파일을 씀 (2): service:fernet/rotation/ FernetKeyRotation.java; service:security/session/ SessionStoreFactory.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/session/ SessionStatus.java, SessionStore.java, UserSession.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## SessionCookieUtil.java
- 이 파일을 씀 (4): service:resources/teams/ UserResource.java; service:security/auth/ SamlAuthServletHandler.java; service:security/session/ SessionService.java; service:socket/ SocketAddressFilter.java
- 쓰는 스키마 (1): schema:configuration/ authenticationConfiguration.json

## SessionDeviceDetails.java
- 이 파일을 씀 (1): service:security/session/ SessionService.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:auth/ sessionLocation.json

## SessionIdGenerator.java
- 이 파일을 씀 (1): service:security/session/ SessionService.java

## SessionProviders.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java; service:security/ JwtFilter.java; service:security/session/ SessionService.java; service:socket/ WebSocketManager.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:entity/services/connections/metadata/ openMetadataConnection.json

## SessionRefreshInProgressException.java
- 이 파일을 씀 (5): service:security/ AuthenticationCodeFlowHandler.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java; service:security/session/ SessionService.java

## SessionService.java
- 이 파일을 씀 (14): service:/ OpenMetadataApplication.java; service:jdbi3/ UserRepository.java; service:resources/teams/ UserResource.java; service:security/ AuthServeletHandlerFactory.java, AuthServeletHandlerRegistry.java, AuthenticationCodeFlowHandler.java, JwtFilter.java, PublicOidcAuthServletHandler.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java; service:socket/ SocketAddressFilter.java, WebSocketManager.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:fernet/ Fernet.java; service:security/session/ SessionCookieUtil.java, SessionDeviceDetails.java, SessionIdGenerator.java, SessionProviders.java, SessionRefreshInProgressException.java, SessionStatus.java, SessionStore.java, SessionStoreFactory.java, SessionTimeoutResolver.java, SessionType.java, UserSession.java
- 쓰는 스키마 (2): schema:configuration/ authenticationConfiguration.json; schema:entity/teams/ user.json

## SessionStatus.java
- 이 파일을 씀 (14): service:jdbi3/ SessionRepository.java; service:security/ AuthenticationCodeFlowHandler.java, JwtFilter.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java; service:security/session/ CurrentKeySessionStore.java, JdbcSessionStore.java, RedisSessionStore.java, SessionService.java, SessionStore.java, UserSession.java; service:socket/ SocketAddressFilter.java, WebSocketManager.java

## SessionStore.java
- 이 파일을 씀 (5): service:security/session/ CurrentKeySessionStore.java, JdbcSessionStore.java, RedisSessionStore.java, SessionService.java, SessionStoreFactory.java
- 이 파일이 씀 (2): service:security/session/ SessionStatus.java, UserSession.java

## SessionStoreFactory.java
- 이 파일을 씀 (1): service:security/session/ SessionService.java
- 이 파일이 씀 (8): service:cache/ CacheBundle.java, CacheConfig.java, CacheProvider.java, RedisCacheProvider.java; service:security/session/ CurrentKeySessionStore.java, JdbcSessionStore.java, RedisSessionStore.java, SessionStore.java

## SessionTimeoutResolver.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:security/session/ SessionService.java
- 쓰는 스키마 (1): schema:configuration/ authenticationConfiguration.json

## SessionType.java
- 이 파일을 씀 (2): service:security/session/ SessionService.java, UserSession.java

## UserAgentDescription.java
- 이 파일을 씀 (1): service:security/session/ UserSession.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:auth/ activeSession.json

## UserSession.java
- 이 파일을 씀 (13): service:jdbi3/ SessionRepository.java, SystemTokenDAOs.java; service:security/ AuthenticationCodeFlowHandler.java, JwtFilter.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java; service:security/session/ CurrentKeySessionStore.java, JdbcSessionStore.java, RedisSessionStore.java, SessionService.java, SessionStore.java; service:socket/ SocketAddressFilter.java
- 이 파일이 씀 (3): service:security/session/ SessionStatus.java, SessionType.java, UserAgentDescription.java
- 쓰는 스키마 (2): schema:auth/ activeSession.json, sessionLocation.json
