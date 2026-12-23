# 영역: cache

The entity and search caches, Redis.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:cache
Redis 기반 엔티티, 관계, 태그, 검색, 리니지 캐시와 무효화를 맡는다. CacheBundle, CachedEntityDao, CachedSearchLayer, RedisCacheProvider, CacheInvalidationPubSub 가 있다.
- 파일 22개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 11개 바뀜(BundleWarmupBatcher.java, CacheBundle.java, CacheInvalidationPubSub.java, CacheKeys.java, CachedEntityDao.java, CachedSearchLayer.java 외 5개); 새 이름: stripCertificationTags, resolveCertificationClassification, credentialState, credentialMutationLock, EntityKey, invalidateEntities, cacheKeysOf, Operation, invalidateAll, cacheKey, evict, evictPerSlot 외 1개
- 이어진 모듈: service:jdbi3, schema:type, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:aicontext

## service:config
서버 설정 클래스와 보안 헤더. AlertingConfiguration, CacheConfiguration, S3Configuration 등 설정 모델과 OMWebBundle, ReferrerPolicyHeaderFactory 가 HTTP 헤더를 설정한다.
- 이 영역의 파일 1개 (폴더 전체 13개): CacheConfiguration.java
- 이어진 모듈: service:, service:jdbi3, service:search/opensearch

## service:security/session
사용자 세션 저장과 관리. SessionService 가 세션 생성, 활성화, 갱신 리스, 만료를 처리하고 제공자 토큰 갱신(ProviderTokenUpdate, withProviderTokens)을 반영한다. JdbcSessionStore 와 RedisSessionStore 가 UserSession 을 저장하고 SessionCookieUtil 이 쿠키를 다룬다.
- 이 영역의 파일 1개 (폴더 전체 12개): RedisSessionStore.java
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:socket
WebSocket 알림 전달. WebSocketManager, Jetty12WebSocketHandler, 다중 서버 중계(DbWebSocketRelay, RedisWebSocketRelay), SocketAddressFilter 인증과 OpenMetadataAssetServlet 정적 화면 제공을 맡는다.
- 이 영역의 파일 1개 (폴더 전체 11개): RedisWebSocketRelay.java
- 이어진 모듈: service:cache, service:, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, ChildFieldResolver, 정리 작업(EntityRelationshipCleanup), CSV·삭제·이동 메시지, URL 검증과 설명 새니타이저를 둔다.
- 이 영역의 파일 1개 (폴더 전체 92개): RequestEntityCache.java
- 이어진 모듈: service:context/center, service:jdbi3, service:context/outcome, service:monitoring
