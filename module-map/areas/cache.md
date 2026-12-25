# 영역: cache

The entity and search caches, Redis.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:cache
Redis 기반 캐시 계층. CachedEntityDao, CachedReadBundle, CachedSearchLayer, CachedLineage 가 엔티티와 검색, 리니지 응답을 캐시하고 CacheInvalidationPubSub 가 다중 서버 무효화를 전파한다.
- 파일 24개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(CacheBundle.java, CacheInvalidationPubSub.java, CacheKeys.java, ChildrenPageCache.java, ListCountCache.java); 새 이름: registerRedisInvalidatables, isSignal, setResubscribedHandler, subscribed, onRedisDisconnected, searchLineageGraphHash, searchLineageGraphVersion, searchLineageGraphPattern, PageRequest, getOrCompute, readPage, writePage 외 6개
- 이어진 모듈: service:jdbi3, schema:type, service:search/lineage, service:util

## service:config
서버 설정 클래스 모음. AlertingConfiguration, BulkOperationConfiguration, CacheConfiguration, S3Configuration, AzureConfiguration 과 웹 보안 헤더 설정 OMWebBundle 이 있다.
- 이 영역의 파일 1개 (폴더 전체 14개): CacheConfiguration.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AzureConfiguration.java, ObjectStorageConfiguration.java); 새 이름: getActiveS3Configuration, getActiveAzureConfiguration, isProvider; 없어진 이름: isValidAzureCredentials
- 이어진 모듈: service:, service:jdbi3, service:security/listaccess

## service:fernet/rotation
Fernet 키 교체 도구. FernetKeyRotation 이 SQL 테이블과 Redis 의 저장된 토큰을 기본 키로 다시 암호화하고, FernetSweep 과 FernetTokens 가 토큰을 찾아 분류한다.
- 이 영역의 파일 1개 (폴더 전체 20개): RedisTokenStore.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(RedisTokenStore.java, VersionsStore.java); 새 이름: compareAndSetStored, stored, decoded, bindableId
- 이어진 모듈: service:cache, service:fernet

## service:search/lineage
검색 기반 리니지 그래프 생성. Small, Medium, Large, Streaming 전략과 LineageGraphCache, LineageDomainFilter, SearchLineagePermissionFilter 로 크기와 권한에 맞게 만든다.
- 이 영역의 파일 1개 (폴더 전체 29개): RedisLineageGraphCache.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:cache, service:jdbi3, service:search/elasticsearch, service:search/opensearch

## service:security/session
로그인 세션 저장소. SessionService 가 UserSession 을 만들고 갱신하며, JdbcSessionStore 와 RedisSessionStore 가 저장하고 SessionCookieUtil 이 세션 쿠키를 다룬다.
- 이 영역의 파일 1개 (폴더 전체 16개): RedisSessionStore.java
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, service:fernet/rotation, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:socket
웹소켓 푸시 피드. WebSocketManager 가 사용자별 소켓을 관리하고 SocketAddressFilter 가 핸드셰이크 토큰을 검증하며 Redis, DB, Noop WebSocketRelay 가 서버 간 전달을 맡는다. OpenMetadataAssetServlet 은 UI 정적 파일을 서빙한다.
- 이 영역의 파일 1개 (폴더 전체 16개): RedisWebSocketRelay.java
- 이어진 모듈: service:cache, service:, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 이 영역의 파일 1개 (폴더 전체 104개): RequestEntityCache.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:context/center, service:jdbi3, service:context/outcome, service:monitoring
