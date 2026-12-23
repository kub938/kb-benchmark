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
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(Entity.java, OpenMetadataApplication.java, OpenMetadataApplicationConfig.java, ResourceRegistry.java); 새 이름: inheritedParentTerms, setFieldTags, getEntityTypesWithLifecycleStage, createAssetServlet, getDao, registerSamlServlets, isSamlServletRegistered, reconcileDeploymentSettings, settingsChangeWatcher, initialize, getSwaggerBundleConfiguration, getWebConfiguration 외 9개; 없어진 이름: registerDistributedRdfJobParticipant

## service:config
서버 설정 클래스와 보안 헤더. AlertingConfiguration, CacheConfiguration, S3Configuration 등 설정 모델과 OMWebBundle, ReferrerPolicyHeaderFactory 가 HTTP 헤더를 설정한다.
- 파일 13개
- 이어진 모듈: service:, service:config/web, service:attachments, service:jdbi3

## service:config/source
배포 설정과 DB 에 모두 있는 설정의 출처 조정. DeploymentConfigReconciler, SettingsMerge 가 서버 시작 때 병합하고 SettingsChangeWatcher 가 다른 서버의 변경을 감지한다.
- 파일 42개
- 이어진 모듈: schema:settings, service:jdbi3, schema:configuration, service:

## service:config/web
HTTP 보안 헤더와 CORS 설정. CspHeaderFactory, HstsHeaderFactory, FrameOptionsHeaderFactory, CorsFilterFactory 등이 응답 헤더를 만든다.
- 파일 11개
- 이어진 모듈: service:config, service:socket, service:exception, service:security

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 3개 (폴더 전체 187개): StoredSecurityConfiguration.java, SystemRepository.java, SystemTokenDAOs.java
- 이어진 모듈: schema:configuration, service:config/source, service:security/auth/validator, service:util

## service:limits
엔티티 생성 수와 기능 사용량 제한을 확인하는 모듈. Limits 인터페이스를 AppLimits 와 DefaultLimits 가 구현하며 enforceLimits, enforceBulkSizeLimit 으로 한도를 검사한다.
- 파일 3개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:resources/ai, service:security/policyevaluator, service:

## service:logging
서버 로그 출력 형식을 텍스트와 JSON 중에서 바꿀 수 있게 하는 레이아웃 팩토리. SwitchableAccessLayoutFactory 는 접근 로그, SwitchableEventLayoutFactory 는 이벤트 로그에 쓴다.
- 파일 3개
- 이어진 모듈: service:, service:util

## service:monitoring
Micrometer 기반 메트릭과 모니터링. MicrometerBundle, JdbiMetricsPlugin, Jetty 메트릭, RequestLatencyContext 요청 지연 측정, IngestionProgressTracker, 서비스 상태 점검 Job을 제공한다.
- 파일 20개
- 이어진 모듈: service:jdbi3, service:, service:rdf, service:search/elasticsearch

## service:resources/limits
LimitsResource 가 기능별 사용 제한을 조회하는 API(getLimitsForaFeature)와 인증 설정(getAuthConfig)을 제공한다.
- 파일 1개
- 이어진 모듈: service:, service:limits, service:resources, schema:system

## service:resources/settings
시스템 설정 캐시. SettingsCache가 설정을 초기화·조회하고 기본값을 만들며, SettingsSnapshotTransactionHandler가 트랜잭션 시작을 캐시에 알려 일관된 스냅샷을 유지한다.
- 파일 2개
- 이어진 모듈: schema:configuration, service:config/source, service:jdbi3, service:

## service:resources/system
시스템 설정과 설정 화면에 쓰는 REST API. SystemResource 가 검색 설정과 용어 관계 유형을 다루고 ConfigResource 가 인증·로그인 설정을 주며 IndexResource 가 index.html 을 서빙한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(ConfigResource.java, IndexResource.java, SearchSettingsHandler.java, SystemResource.java); 새 이름: getSilentCallbackFile, getSilentCallbackEtag, annotateHighlightableFields, listConfiguredSearchFieldsAsAllowed, allowedFieldsFor, validateHighlightFields, storedHighlightFields, unsupportedHighlightMessage, storedSearchSettings, forResponse, getSettingsSource, adoptDeploymentConfig 외 21개
- 이어진 모듈: schema:configuration, schema:system, ui:rest, service:jdbi3

## service:resources/version
서버 버전 정보를 반환하는 REST API. VersionResource 의 getCatalogVersion 이 현재 OpenMetadata 카탈로그 버전을 응답한다.
- 파일 1개
- 이어진 모듈: service:, service:monitoring, service:resources, service:resources/system

## service:swagger
Swagger UI 와 OpenAPI 명세 제공. SwaggerBundle 이 Dropwizard 에 등록되고 SwaggerResource 가 getOpenApiJson 과 getOpenApiYaml 로 명세를 응답한다.
- 파일 3개
- 이어진 모듈: service:

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, ChildFieldResolver, 정리 작업(EntityRelationshipCleanup), CSV·삭제·이동 메시지, URL 검증과 설명 새니타이저를 둔다.
- 이 영역의 파일 2개 (폴더 전체 92개): OMMicroMeterBundler.java, StartupTimer.java
- 이어진 모듈: service:

## service:util/dbtune
MySQL·Postgres DB 튜닝 도구. MysqlAutoTuner, PostgresAutoTuner가 테이블별 옵션 ALTER 문을 만들고, 각 Diagnostic이 진단하며 DbTuneReport가 보고서를 출력한다.
- 파일 18개
- 이어진 모듈: service:util
