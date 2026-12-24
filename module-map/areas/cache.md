# 영역: cache

The entity and search caches, Redis.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:cache
Redis 기반 엔티티, 관계, 태그, 검색, 리니지 캐시와 무효화를 맡는다. CacheBundle, CachedEntityDao, CachedSearchLayer, RedisCacheProvider, CacheInvalidationPubSub 가 있다.
- 파일 22개
- 이어진 모듈: service:jdbi3, schema:type, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:aicontext

## service:config
서버 설정 클래스 모음. 비동기 작업, 벌크 작업, 캐시, S3, Azure, 객체 저장소, QoS, 시작 설정과 OMWebBundle 의 보안 헤더 설정을 다룬다.
- 이 영역의 파일 1개 (폴더 전체 12개): CacheConfiguration.java
- 이어진 모듈: service:, service:jdbi3, service:search/opensearch

## service:security/session
사용자 세션 저장과 관리. SessionService 가 세션 생성, 활성화, 갱신 리스, 만료를 처리하고 JdbcSessionStore 와 RedisSessionStore 가 UserSession 을 저장하며 SessionCookieUtil 이 쿠키를 다룬다.
- 이 영역의 파일 1개 (폴더 전체 12개): RedisSessionStore.java
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:util
서버 공통 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, JsonPatchUtils, DescriptionSanitizer, 고아 데이터 정리, CSV 가져오기·내보내기 메시지 모델을 담는다.
- 이 영역의 파일 1개 (폴더 전체 85개): RequestEntityCache.java
- 이어진 모듈: service:jdbi3, service:drive, service:monitoring, service:resources/filters
