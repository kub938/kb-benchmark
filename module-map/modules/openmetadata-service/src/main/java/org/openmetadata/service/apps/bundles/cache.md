# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/cache

CacheWarmupApp. 대량 SQL과 Redis 파이프라인 쓰기로 엔티티 번들과 관계 캐시를 미리 채우는 앱.

## CacheWarmupApp.java
- 이 파일이 씀 (19): service:/ Entity.java; service:apps/ AbstractNativeApplication.java; service:apps/scheduler/ AppScheduler.java, OmAppJobListener.java; service:cache/ BundleWarmupBatcher.java, CacheBundle.java, CacheConfig.java, CacheKeys.java, CacheMetrics.java, CacheProvider.java, CacheValueCodec.java; service:exception/ AppException.java; service:jdbi3/ CollectionDAO.java, EntityDAO.java, EntityRepository.java; service:search/ SearchRepository.java; service:socket/ WebSocketManager.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/applications/ app.json, appRunRecord.json; schema:entity/applications/configuration/internal/ cacheWarmupAppConfig.json; schema:system/ eventPublisherJob.json, indexingError.json
