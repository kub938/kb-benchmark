# openmetadata-service/src/main/java/org/openmetadata/service/resources/settings

시스템 설정 캐시. SettingsCache 가 smtpSettings 등 설정을 초기화·조회하고 기본값을 만들며, SettingsHooks 가 설정 변경 훅을, SettingsSnapshotTransactionHandler 가 일관된 스냅샷을 맡는다.

## SettingsCache.java
- 설명: 설정 캐시. fetch 의 EMAIL_CONFIGURATION 분기가 SystemRepository.getEmailConfigInternal 을 부르고 결과가 null 이면 getDefaultSmtpSettings 로 대체한다. EmailUtil 이 이 캐시로 SMTP 설정을 읽는다.
- 이 파일을 씀 (31): service:/ OpenMetadataApplication.java; service:cache/ BundleWarmupBatcher.java; service:config/source/ DeploymentConfigReconciler.java, LocalSettingsRefresher.java; service:jdbi3/ DocumentRepository.java, EntityRepository.java, GlossaryTermRepository.java, SystemRepository.java; service:resources/lineage/ OpenLineageResource.java; service:resources/rdf/ RdfResource.java; service:resources/scim/ ScimResource.java; service:resources/settings/ SettingsSnapshotTransactionHandler.java; service:resources/system/ ConfigResource.java, SystemResource.java; service:resources/tags/ TagLabelUtil.java; service:rules/ RuleEngine.java; service:search/ SearchRepository.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchSearchManager.java; service:search/indexes/ SearchIndex.java; service:search/lineage/ LineageGraphConfiguration.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchSearchManager.java; service:security/ SecurityUtil.java; service:security/auth/ LoginAttemptCache.java, SecurityConfigurationManager.java; service:security/mask/ TestCaseAggregationMasker.java; service:security/policyenforcement/ PolicyEnforcement.java; service:util/ OpenMetadataOperations.java, RestUtil.java; service:util/email/ EmailUtil.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:cache/ CacheBundle.java, CachedTagUsageDao.java; service:config/source/ ConfigSources.java, DeploymentConfig.java, DeploymentConfigReconciler.java; service:exception/ CustomExceptionMessage.java, EntityNotFoundException.java, PreconditionFailedException.java; service:jdbi3/ EntityRepository.java; service:resources/system/ SearchSettingsHandler.java; service:search/ SearchRepository.java; service:search/indexes/ SearchIndex.java; service:security/policyenforcement/ PolicyEnforcement.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, VersionUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (15): schema:configuration/ assetCertificationSettings.json, entityRulesSettings.json, glossarySettings.json, glossaryTermRelationSettings.json, lineageSettings.json, loginConfiguration.json, logoConfiguration.json, openLineageSettings.json, searchSettings.json, sparqlQuerySettings.json, themeConfiguration.json, uiThemePreference.json, workflowSettings.json; schema:email/ smtpSettings.json; schema:settings/ settings.json

## SettingsHook.java
- 이 파일을 씀 (1): service:resources/settings/ SettingsHooks.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## SettingsHooks.java
- 이 파일을 씀 (2): service:jdbi3/ SystemRepository.java; service:resources/system/ SystemResource.java
- 이 파일이 씀 (1): service:resources/settings/ SettingsHook.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## SettingsSnapshotTransactionHandler.java
- 이 파일을 씀 (1): service:util/jdbi/ JdbiUtils.java
- 이 파일이 씀 (1): service:resources/settings/ SettingsCache.java
