# 영역: system-config

Configuration, settings, system and health endpoints, limits, monitoring, logging.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-service/src/main/java/org/openmetadata
서버 기본 운영 설정을 읽는 DefaultOperationalConfigProvider. 기본 SMTP 설정과 서버 URL을 리소스에서 파싱해 돌려준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DefaultOperationalConfigProvider.java); 이름은 그대로
- 이어진 모듈: schema:configuration, service:config/source, service:, service:exception

## service:
서버 핵심 모듈. OpenMetadataApplication 이 서비스를 기동하고, Entity 가 저장소를 등록하며, TypeRegistry 가 사용자 정의 속성 스키마를, ResourceRegistry 가 리소스 권한을 관리한다.
- 이 영역의 파일 1개 (폴더 전체 10개): OpenMetadataServerHealthCheck.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(Entity.java, JsonPatchMessageBodyReader.java, JsonPatchProvider.java, OpenMetadataApplication.java, OpenMetadataApplicationConfig.java, OpenMetadataServerHealthCheck.java 외 1개); 새 이름: getEntityRepositories, inheritedParentTerms, setFieldTags, getEntityTypesWithLifecycleStage, startCredentialVerifier, createAssetServlet, getDao, registerSamlServlets, isSamlServletRegistered, reconcileDeploymentSettings, settingsChangeWatcher, initialize 외 26개; 없어진 이름: registerMCPServer, registerHealthCheckJobs, registerAuthServlets, registerUserMetricsServlet, isHttps, registerDistributedRdfJobParticipant
- 이어진 모듈: service:search, service:resources/system

## service:config
서버 설정 클래스 모음. AlertingConfiguration, BulkOperationConfiguration, CacheConfiguration, S3Configuration, AzureConfiguration 과 웹 보안 헤더 설정 OMWebBundle 이 있다.
- 파일 14개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AzureConfiguration.java, ObjectStorageConfiguration.java); 새 이름: getActiveS3Configuration, getActiveAzureConfiguration, isProvider; 없어진 이름: isValidAzureCredentials
- 이어진 모듈: service:, service:config/web, service:attachments, service:jdbi3

## service:config/source
배포 설정과 DB 에 모두 있는 설정의 출처 조정. DeploymentConfigReconciler, SettingsMerge 가 서버 시작 때 병합하고 SettingsChangeWatcher 가 다른 서버의 변경을 감지한다.
- 파일 44개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:jdbi3, schema:settings, schema:configuration, service:

## service:config/web
HTTP 보안 헤더와 CORS 설정. CspHeaderFactory, HstsHeaderFactory, FrameOptionsHeaderFactory, CorsFilterFactory 등이 응답 헤더를 만든다.
- 파일 11개
- 이어진 모듈: service:config, service:socket, service:exception, service:security

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, Metric, ContextMemory 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡는다.
- 이 영역의 파일 4개 (폴더 전체 224개): StoredSecurityConfiguration.java, SystemRepository.java, SystemSettingItemPatch.java, SystemTokenDAOs.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:configuration, service:config/source, service:security/auth/validator, service:util

## service:limits
엔티티 생성 수와 기능 사용량 제한을 확인하는 모듈. Limits 인터페이스를 AppLimits 와 DefaultLimits 가 구현하며 enforceLimits, enforceBulkSizeLimit 으로 한도를 검사한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DefaultLimits.java); 이름은 그대로
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:resources/ai, service:resources/ontology, service:security/policyevaluator

## service:logging
서버 로그 출력 형식을 텍스트와 JSON 중에서 바꿀 수 있게 하는 레이아웃 팩토리. SwitchableAccessLayoutFactory 는 접근 로그, SwitchableEventLayoutFactory 는 이벤트 로그에 쓴다.
- 파일 3개
- 이어진 모듈: service:, service:util

## service:monitoring
Micrometer 기반 메트릭과 모니터링. MicrometerBundle, JdbiMetricsPlugin, Jetty 메트릭, RequestLatencyContext 요청 지연 측정, IngestionProgressTracker, 서비스 상태 점검 Job을 제공한다.
- 파일 20개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(IngestionProgressTracker.java, JettyMetrics.java, JettyMetricsIntegration.java, MetricsRequestFilter.java, MicrometerBundle.java, OntologyMetrics.java 외 3개); 새 이름: ServiceProgressSnapshot, threadUtilizationRatio, bindJettyMetrics, registerLegacyGauges, registerRequestCounters, registerResponseCounters, registerTrafficCounters, registerIntCounter, registerResponseCounter, registerTimeGauge, registerProcessCpuSeconds, recordCompaction 외 5개; 없어진 이름: recordInferenceRun
- 이어진 모듈: service:jdbi3, service:, service:rdf, service:resources/services/ingestionpipelines

## service:resources/limits
LimitsResource 가 기능별 사용 제한을 조회하는 API(getLimitsForaFeature)와 인증 설정(getAuthConfig)을 제공한다.
- 파일 1개
- 이어진 모듈: service:, service:limits, service:resources, schema:system

## service:resources/settings
시스템 설정 캐시. SettingsCache가 설정을 초기화·조회하고 기본값을 만들며, SettingsSnapshotTransactionHandler가 트랜잭션 시작을 캐시에 알려 일관된 스냅샷을 유지한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:configuration, service:jdbi3, service:config/source, service:resources/system

## service:resources/system
시스템 설정과 설정 화면에 쓰는 REST API. SystemResource 가 검색 설정과 용어 관계 유형을 다루고 ConfigResource 가 인증·로그인 설정을 주며 IndexResource 가 index.html 을 서빙한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(ConfigResource.java, DiagnosticsResource.java, IndexResource.java, SearchSettingsHandler.java, SystemResource.java); 새 이름: normalizeHtmlBasePath, getSilentCallbackFile, getSilentCallbackEtag, annotateHighlightableFields, listConfiguredSearchFieldsAsAllowed, allowedFieldsFor, validateHighlightFields, storedHighlightFields, unsupportedHighlightMessage, initialAssetProfile, registrySearchOverrides, preserveEffectiveScoring 외 33개
- 이어진 모듈: schema:configuration, schema:system, ui:rest, service:

## service:resources/version
서버 버전 정보를 반환하는 REST API. VersionResource 의 getCatalogVersion 이 현재 OpenMetadata 카탈로그 버전을 응답한다.
- 파일 1개
- 이어진 모듈: service:, service:monitoring, service:resources, service:resources/system

## service:swagger
Swagger UI 와 OpenAPI 명세 제공. SwaggerBundle 이 Dropwizard 에 등록되고 SwaggerResource 가 getOpenApiJson 과 getOpenApiYaml 로 명세를 응답한다.
- 파일 3개
- 이어진 모듈: service:

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 이 영역의 파일 2개 (폴더 전체 104개): OMMicroMeterBundler.java, StartupTimer.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:

## service:util/dbtune
MySQL·Postgres DB 튜닝 도구. MysqlAutoTuner, PostgresAutoTuner가 테이블별 옵션 ALTER 문을 만들고, 각 Diagnostic이 진단하며 DbTuneReport가 보고서를 출력한다.
- 파일 18개
- 이어진 모듈: service:util
