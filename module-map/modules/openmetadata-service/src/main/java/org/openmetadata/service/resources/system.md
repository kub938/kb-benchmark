# openmetadata-service/src/main/java/org/openmetadata/service/resources/system

시스템 설정과 설정 화면에 쓰는 REST API. SystemResource 가 검색 설정과 용어 관계 유형을 다루고 ConfigResource 가 인증·로그인 설정을 주며 IndexResource 가 index.html 을 서빙한다.

## ConfigResource.java
- 이 파일이 씀 (7): service:/ OpenMetadataApplicationConfig.java; service:clients/pipeline/ PipelineServiceAPIClientConfig.java; service:resources/ Collection.java; service:resources/settings/ SettingsCache.java; service:security/auth/ SecurityConfigurationManager.java; service:security/jwt/ JWKSResponse.java, JWTTokenGenerator.java
- 쓰는 스키마 (7): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, loginConfiguration.json, uiThemePreference.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:security/client/ samlSSOClientConfig.json; schema:settings/ settings.json
- API (1): ui:rest/ miscAPI.ts

## DiagnosticsResource.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (3): service:jdbi3/ BulkExecutor.java; service:monitoring/ JettyMetrics.java; service:security/ Authorizer.java

## IndexResource.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:socket/ OpenMetadataAssetServlet.java
- 이 파일이 씀 (3): service:/ OpenMetadataApplicationConfig.java; service:resources/version/ VersionResource.java; service:security/ CspNonceHandler.java
- 쓰는 스키마 (1): schema:configuration/ sentryConfiguration.json

## SearchSettingsHandler.java
- 이 파일을 씀 (2): service:resources/settings/ SettingsCache.java; service:resources/system/ SystemResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ SystemSettingsException.java; service:search/ HighlightFieldClassifier.java, SearchSourceBuilderFactory.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json

## SystemResource.java
- 이 파일이 씀 (50): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java, OpenMetadataServerHealthCheck.java; service:apps/bundles/mcp/ McpToolRegistry.java; service:cache/ CacheBundle.java, CacheConfig.java, CacheMetrics.java, CacheProvider.java; service:config/source/ LocalSettingsRefresher.java, PatchedPaths.java, SettingsSecrets.java, SettingsSourceService.java; service:exception/ AuthenticationException.java, PreconditionFailedException.java, SettingsManagedByEnvironmentException.java, SystemSettingsException.java, UnhandledServerException.java; service:jdbi3/ EntityRepository.java, GlossaryTermRepository.java, ListFilter.java, RelationshipTypeRepository.java, StoredSecurityConfiguration.java, SystemRepository.java; service:monitoring/ LatencyPhase.java; service:ontology/ LegacyRelationshipTypeMapper.java, LegacyRelationshipTypeSynchronizer.java; service:resources/ Collection.java; service:resources/settings/ SettingsCache.java, SettingsHooks.java; service:resources/system/ SearchSettingsHandler.java; service:rules/ LogicOps.java; service:search/fitness/ SearchClusterFitnessAnalyzer.java, SearchClusterFitnessReport.java; service:security/ Authorizer.java, IdentityEndpoint.java, SecurityUtil.java; service:security/auth/ ActiveProviderValidator.java, SecurityConfigurationManager.java, TestLoginCandidates.java, TestLoginRoundTrip.java, TestLoginService.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ EntityUtil.java, GlossaryTermRelationSettingsUtil.java; service:util/email/ EmailUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (26): schema:api/rdf/ savedSparqlQuery.json; schema:auth/ emailRequest.json; schema:configuration/ authenticationConfiguration.json, elasticSearchConfiguration.json, entityRulesSettings.json, glossaryTermRelationSettings.json, mcpConfiguration.json, searchSettings.json, securityConfiguration.json, sparqlQuerySettings.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/utils/ entitiesCount.json, servicesCount.json; schema:settings/ settings.json; schema:system/ adoptDeploymentConfigRequest.json, securityValidationResponse.json, settingsSourceResponse.json, testLoginCredentialsRequest.json, testLoginResult.json, testLoginSession.json, testLoginStartRequest.json, testLoginTokenRequest.json, validationResponse.json; schema:type/ basic.json, include.json, relationshipTypeUsage.json
- API (8): ui:rest/ glossaryAPI.ts, mcpConfigAPI.ts, miscAPI.ts, rdfAPI.ts, ruleEnforcementAPI.ts, searchAPI.ts, securityConfigAPI.ts, settingConfigAPI.ts
