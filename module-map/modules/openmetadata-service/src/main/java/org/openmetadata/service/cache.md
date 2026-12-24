# openmetadata-service/src/main/java/org/openmetadata/service/cache

Redis 기반 캐시 계층. CachedEntityDao, CachedReadBundle, CachedSearchLayer, CachedLineage 가 엔티티와 검색, 리니지 응답을 캐시하고 CacheInvalidationPubSub 가 다중 서버 무효화를 전파한다.

## AncestorsCache.java
- 이 파일을 씀 (2): service:cache/ CacheBundle.java; service:jdbi3/ ContainerRepository.java
- 이 파일이 씀 (5): service:cache/ CacheConfig.java, CacheKeys.java, CacheProvider.java, EntityCacheBypass.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## BundleWarmupBatcher.java
- 이 파일을 씀 (1): service:apps/bundles/cache/ CacheWarmupApp.java
- 이 파일이 씀 (13): service:/ Entity.java; service:cache/ CacheKeys.java, CacheProvider.java, CacheValueCodec.java, CachedReadBundle.java; service:jdbi3/ CollectionDAO.java, CoreRelationshipDAOs.java, EntityRepository.java; service:resources/settings/ SettingsCache.java; service:util/ EntityUtil.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:configuration/ assetCertificationSettings.json; schema:settings/ settings.json; schema:type/ entityReference.json, entityRelationship.json, include.json, tagLabel.json

## CacheBundle.java
- 이 파일을 씀 (24): service:/ OpenMetadataApplication.java; service:aicontext/ PersonaContextCache.java; service:apps/ ApplicationHandler.java; service:apps/bundles/cache/ CacheWarmupApp.java; service:cache/ ListCountCache.java; service:config/source/ SettingsChangeAnnouncer.java; service:jdbi3/ ContainerRepository.java, DomainRepository.java, EntityCacheRepair.java, EntityRepository.java, PersonaRepository.java, ServiceEntityRepository.java, TestCaseRepository.java, UserRepository.java; service:migration/utils/v210/ ContextFileFqnRepair.java; service:resources/ EntityResource.java; service:resources/settings/ SettingsCache.java; service:resources/system/ SystemResource.java; service:search/ SearchIndexRetryWorker.java; service:search/lineage/ RedisLineageGraphCache.java; service:security/credentials/ Credentials.java; service:security/policyevaluator/ SubjectCache.java; service:security/session/ SessionStoreFactory.java; service:util/ LineageUtil.java
- 이 파일이 씀 (24): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:cache/ AncestorsCache.java, CacheConfig.java, CacheInvalidationPubSub.java, CacheKeys.java, CacheMetrics.java, CacheProvider.java, CachedEntityDao.java, CachedLineage.java, CachedReadBundle.java, CachedRelationshipDao.java, CachedSearchLayer.java, CachedTagUsageDao.java, ChildrenPageCache.java, Invalidatable.java, NoopCacheProvider.java, NotFoundCache.java, RedisCacheProvider.java; service:config/source/ SettingsChangeWatcher.java; service:search/lineage/ RedisLineageGraphCache.java; service:security/credentials/ Credentials.java; service:security/policyevaluator/ SubjectCache.java; service:socket/ WebSocketManager.java

## CacheConfig.java
- 이 파일을 씀 (25): service:aicontext/ PersonaContextCache.java; service:apps/ ApplicationHandler.java; service:apps/bundles/cache/ CacheWarmupApp.java; service:cache/ AncestorsCache.java, CacheBundle.java, CacheInvalidationPubSub.java, CachedEntityDao.java, CachedLineage.java, CachedReadBundle.java, CachedRelationshipDao.java, CachedSearchLayer.java, CachedTagUsageDao.java, ChildrenPageCache.java, ListCountCache.java, NotFoundCache.java, RedisCacheProvider.java, RedisURIFactory.java; service:fernet/rotation/ FernetKeyRotation.java; service:jdbi3/ EntityRepository.java; service:resources/system/ SystemResource.java; service:search/lineage/ RedisLineageGraphCache.java; service:secrets/ EntityCacheEviction.java; service:security/session/ SessionStoreFactory.java; service:socket/ RedisWebSocketRelay.java; service:util/ OpenMetadataOperations.java

## CacheInvalidationPubSub.java
- 이 파일을 씀 (10): service:/ OpenMetadataApplication.java; service:aicontext/ PersonaContextCache.java; service:cache/ CacheBundle.java; service:config/source/ SettingsChangeAnnouncer.java; service:jdbi3/ ServiceEntityRepository.java, EntityRepository.java, PersonaRepository.java, UserRepository.java; service:security/credentials/ Credentials.java; service:security/policyevaluator/ SubjectCache.java
- 이 파일이 씀 (3): service:cache/ CacheConfig.java, RedisURIFactory.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## CacheKeys.java
- 이 파일을 씀 (17): service:aicontext/ PersonaContextCache.java; service:apps/bundles/cache/ CacheWarmupApp.java; service:cache/ AncestorsCache.java, BundleWarmupBatcher.java, CacheBundle.java, CachedEntityDao.java, CachedLineage.java, CachedReadBundle.java, CachedRelationshipDao.java, CachedSearchLayer.java, CachedTagUsageDao.java, ChildrenPageCache.java, ListCountCache.java, NotFoundCache.java; service:fernet/rotation/ FernetKeyRotation.java; service:search/lineage/ RedisLineageGraphCache.java; service:secrets/ EntityCacheEviction.java
- 이 파일이 씀 (1): service:util/ FullyQualifiedName.java

## CacheMetrics.java
- 이 파일을 씀 (9): service:apps/bundles/cache/ CacheWarmupApp.java; service:cache/ CacheBundle.java, CachedEntityDao.java, CachedLineage.java, CachedReadBundle.java, CachedSearchLayer.java, RedisCacheProvider.java; service:resources/system/ SystemResource.java; service:search/lineage/ RedisLineageGraphCache.java

## CacheProvider.java
- 이 파일을 씀 (22): service:aicontext/ PersonaContextCache.java; service:apps/ ApplicationHandler.java; service:apps/bundles/cache/ CacheWarmupApp.java; service:cache/ AncestorsCache.java, BundleWarmupBatcher.java, CacheBundle.java, CachedEntityDao.java, CachedLineage.java, CachedReadBundle.java, CachedRelationshipDao.java, CachedSearchLayer.java, CachedTagUsageDao.java, ChildrenPageCache.java, ListCountCache.java, NoopCacheProvider.java, NotFoundCache.java, RedisCacheProvider.java; service:resources/ EntityResource.java; service:resources/system/ SystemResource.java; service:search/lineage/ RedisLineageGraphCache.java; service:secrets/ EntityCacheEviction.java; service:security/session/ SessionStoreFactory.java

## CacheValueCodec.java
- 이 파일을 씀 (6): service:apps/bundles/cache/ CacheWarmupApp.java; service:cache/ BundleWarmupBatcher.java, CachedEntityDao.java, CachedReadBundle.java; service:fernet/rotation/ RedisTokenStore.java; service:search/lineage/ RedisLineageGraphCache.java

## CachedEntityDao.java
- 이 파일을 씀 (4): service:cache/ CacheBundle.java; service:jdbi3/ EntityRepository.java, ContainerRepository.java; service:secrets/ EntityCacheEviction.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:cache/ CacheConfig.java, CacheKeys.java, CacheMetrics.java, CacheProvider.java, CacheValueCodec.java, EntityCacheBypass.java

## CachedLineage.java
- 이 파일을 씀 (3): service:cache/ CacheBundle.java; service:jdbi3/ EntityRepository.java; service:util/ LineageUtil.java
- 이 파일이 씀 (5): service:cache/ CacheConfig.java, CacheKeys.java, CacheMetrics.java, CacheProvider.java, Invalidatable.java

## CachedReadBundle.java
- 이 파일을 씀 (6): service:cache/ BundleWarmupBatcher.java, CacheBundle.java; service:jdbi3/ EntityRepository.java, TestCaseRepository.java; service:search/ SearchIndexRetryWorker.java; service:secrets/ EntityCacheEviction.java
- 이 파일이 씀 (7): service:cache/ CacheConfig.java, CacheKeys.java, CacheMetrics.java, CacheProvider.java, CacheValueCodec.java, EntityCacheBypass.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:type/ assetCertification.json, entityReference.json, tagLabel.json

## CachedRelationshipDao.java
- 이 파일을 씀 (3): service:cache/ CacheBundle.java; service:jdbi3/ DomainRepository.java, EntityRepository.java
- 이 파일이 씀 (6): service:cache/ CacheConfig.java, CacheKeys.java, CacheProvider.java, EntityCacheBypass.java; service:jdbi3/ CollectionDAO.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, entityRelationship.json

## CachedSearchLayer.java
- 이 파일을 씀 (2): service:cache/ CacheBundle.java; service:resources/search/ SearchResource.java
- 이 파일이 씀 (4): service:cache/ CacheConfig.java, CacheKeys.java, CacheMetrics.java, CacheProvider.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json

## CachedTagUsageDao.java
- 이 파일을 씀 (3): service:cache/ CacheBundle.java; service:jdbi3/ EntityRepository.java; service:resources/settings/ SettingsCache.java
- 이 파일이 씀 (6): service:cache/ CacheConfig.java, CacheKeys.java, CacheProvider.java, EntityCacheBypass.java; service:jdbi3/ CollectionDAO.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## ChildrenPageCache.java
- 이 파일을 씀 (2): service:cache/ CacheBundle.java; service:jdbi3/ ContainerRepository.java
- 이 파일이 씀 (7): service:cache/ CacheConfig.java, CacheKeys.java, CacheProvider.java, EntityCacheBypass.java; service:monitoring/ RequestLatencyContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (2): schema:entity/data/ container.json; schema:type/ include.json

## EntityCacheBypass.java
- 이 파일을 씀 (14): service:apps/bundles/searchIndex/distributed/ PartitionWorker.java; service:cache/ AncestorsCache.java, CachedEntityDao.java, CachedReadBundle.java, CachedRelationshipDao.java, CachedTagUsageDao.java, ChildrenPageCache.java, ListCountCache.java; service:governance/approval/ ChangeApplyService.java; service:jdbi3/ EntityRepository.java, LineageRepository.java; service:rdf/ RdfProjectionLoaders.java; service:search/lineage/ RedisLineageGraphCache.java; service:util/ LineageDomainRollups.java

## Invalidatable.java
- 이 파일을 씀 (11): service:aicontext/ PersonaContextCache.java; service:cache/ CacheBundle.java, CachedLineage.java, NotFoundCache.java; service:jdbi3/ EntityRepository.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/lineage/ RedisLineageGraphCache.java; service:search/opensearch/ OpenSearchClient.java; service:security/ JwtFilter.java; service:security/policyevaluator/ ServiceAttributeResolver.java, SubjectCache.java

## ListCountCache.java
- 이 파일을 씀 (3): service:jdbi3/ ContextFileRepository.java, EntityRepository.java, IngestionPipelineRepository.java
- 이 파일이 씀 (7): service:cache/ CacheBundle.java, CacheConfig.java, CacheKeys.java, CacheProvider.java, EntityCacheBypass.java; service:jdbi3/ ListFilter.java; service:util/ PostCommitActionQueue.java

## NoopCacheProvider.java
- 이 파일을 씀 (1): service:cache/ CacheBundle.java
- 이 파일이 씀 (1): service:cache/ CacheProvider.java

## NotFoundCache.java
- 이 파일을 씀 (2): service:cache/ CacheBundle.java; service:jdbi3/ EntityRepository.java
- 이 파일이 씀 (4): service:cache/ CacheConfig.java, CacheKeys.java, CacheProvider.java, Invalidatable.java

## RedisCacheProvider.java
- 이 파일을 씀 (4): service:cache/ CacheBundle.java; service:fernet/rotation/ FernetKeyRotation.java; service:secrets/ EntityCacheEviction.java; service:security/session/ SessionStoreFactory.java
- 이 파일이 씀 (5): service:cache/ CacheConfig.java, CacheMetrics.java, CacheProvider.java, RedisURIFactory.java, UnconfirmedWrites.java

## RedisURIFactory.java
- 이 파일을 씀 (3): service:cache/ CacheInvalidationPubSub.java, RedisCacheProvider.java; service:socket/ RedisWebSocketRelay.java
- 이 파일이 씀 (1): service:cache/ CacheConfig.java

## UnconfirmedWrites.java
- 이 파일을 씀 (1): service:cache/ RedisCacheProvider.java
