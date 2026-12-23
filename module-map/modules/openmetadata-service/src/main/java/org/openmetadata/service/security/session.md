# openmetadata-service/src/main/java/org/openmetadata/service/security/session

사용자 세션 저장과 관리. SessionService 가 세션 생성, 활성화, 갱신 리스, 만료를 처리하고 제공자 토큰 갱신(ProviderTokenUpdate, withProviderTokens)을 반영한다. JdbcSessionStore 와 RedisSessionStore 가 UserSession 을 저장하고 SessionCookieUtil 이 쿠키를 다룬다.

## JdbcSessionStore.java
- 이 파일을 씀 (1): service:security/session/ SessionStoreFactory.java
- 이 파일이 씀 (4): service:jdbi3/ SessionRepository.java; service:security/session/ SessionStatus.java, SessionStore.java, UserSession.java

## RedisSessionStore.java
- 이 파일을 씀 (1): service:security/session/ SessionStoreFactory.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/session/ SessionStatus.java, SessionStore.java, UserSession.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## SessionCookieUtil.java
- 이 파일을 씀 (2): service:security/session/ SessionService.java; service:socket/ SocketAddressFilter.java
- 쓰는 스키마 (1): schema:configuration/ authenticationConfiguration.json

## SessionIdGenerator.java
- 이 파일을 씀 (1): service:security/session/ SessionService.java

## SessionRefreshInProgressException.java
- 이 파일을 씀 (5): service:security/ AuthenticationCodeFlowHandler.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java; service:security/session/ SessionService.java

## SessionService.java
- 이 파일을 씀 (12): service:/ OpenMetadataApplication.java; service:jdbi3/ UserRepository.java; service:resources/teams/ UserResource.java; service:security/ AuthServeletHandlerFactory.java, AuthServeletHandlerRegistry.java, AuthenticationCodeFlowHandler.java, JwtFilter.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java; service:socket/ SocketAddressFilter.java, WebSocketManager.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:fernet/ Fernet.java; service:security/session/ SessionCookieUtil.java, SessionIdGenerator.java, SessionRefreshInProgressException.java, SessionStatus.java, SessionStore.java, SessionStoreFactory.java, SessionTimeoutResolver.java, SessionType.java, UserSession.java
- 쓰는 스키마 (2): schema:configuration/ authenticationConfiguration.json; schema:entity/teams/ user.json

## SessionStatus.java
- 이 파일을 씀 (13): service:jdbi3/ SessionRepository.java; service:security/ AuthenticationCodeFlowHandler.java, JwtFilter.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java; service:security/session/ JdbcSessionStore.java, RedisSessionStore.java, SessionService.java, SessionStore.java, UserSession.java; service:socket/ SocketAddressFilter.java, WebSocketManager.java

## SessionStore.java
- 이 파일을 씀 (4): service:security/session/ JdbcSessionStore.java, RedisSessionStore.java, SessionService.java, SessionStoreFactory.java
- 이 파일이 씀 (2): service:security/session/ SessionStatus.java, UserSession.java

## SessionStoreFactory.java
- 이 파일을 씀 (1): service:security/session/ SessionService.java
- 이 파일이 씀 (7): service:cache/ CacheBundle.java, CacheConfig.java, CacheProvider.java, RedisCacheProvider.java; service:security/session/ JdbcSessionStore.java, RedisSessionStore.java, SessionStore.java

## SessionTimeoutResolver.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:security/session/ SessionService.java
- 쓰는 스키마 (1): schema:configuration/ authenticationConfiguration.json

## SessionType.java
- 이 파일을 씀 (2): service:security/session/ SessionService.java, UserSession.java

## UserSession.java
- 이 파일을 씀 (12): service:jdbi3/ SessionRepository.java, SystemTokenDAOs.java; service:security/ AuthenticationCodeFlowHandler.java, JwtFilter.java; service:security/auth/ BasicAuthServletHandler.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java; service:security/session/ JdbcSessionStore.java, RedisSessionStore.java, SessionService.java, SessionStore.java; service:socket/ SocketAddressFilter.java
- 이 파일이 씀 (2): service:security/session/ SessionStatus.java, SessionType.java
