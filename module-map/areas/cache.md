# 영역: cache

The entity and search caches, Redis.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:cache
Redis 기반 캐시 계층. CacheBundle, CachedEntityDao, CachedSearchLayer, CachedLineage, CachedReadBundle 와 CacheInvalidationPubSub 으로 엔티티 읽기를 캐시하고 무효화한다.
- 파일 23개
- 이어진 모듈: service:jdbi3, schema:type, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:aicontext

## service:config
서버 설정 클래스와 보안 헤더. AlertingConfiguration, CacheConfiguration, S3Configuration 등 설정 모델과 OMWebBundle, ReferrerPolicyHeaderFactory 가 HTTP 헤더를 설정한다.
- 이 영역의 파일 1개 (폴더 전체 13개): CacheConfiguration.java
- 이어진 모듈: service:, service:jdbi3, service:search/opensearch

## service:security/session
로그인 세션 저장. SessionService 가 UserSession 의 생성과 갱신, 만료를 관리하고 JdbcSessionStore·RedisSessionStore, SessionCookieUtil 이 저장과 쿠키를 맡는다.
- 이 영역의 파일 1개 (폴더 전체 13개): RedisSessionStore.java
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:socket
WebSocket 푸시 알림. WebSocketManager 가 사용자 소켓에 메시지를 보내고 SocketAddressFilter 가 핸드셰이크 인증을, Redis·DB 릴레이가 서버 간 전달을 맡는다.
- 이 영역의 파일 1개 (폴더 전체 13개): RedisWebSocketRelay.java
- 이어진 모듈: service:cache, service:, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:util
서버 공용 유틸. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, DescriptionSanitizer, ChildFieldResolver, FlowableCleanup, OutboundUrlPolicy, ODCSConverter 등이 있다.
- 이 영역의 파일 1개 (폴더 전체 93개): RequestEntityCache.java
- 이어진 모듈: service:context/center, service:jdbi3, service:context/outcome, service:monitoring
