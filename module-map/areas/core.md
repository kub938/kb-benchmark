# 영역: core

The entity framework and server wiring every entity goes through: a change here can break any IT, so it runs the full suite.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## common/src/main/java/org/openmetadata/annotations
JSON 스키마에서 생성되는 Java 클래스에 Deprecated, ExposedField, MaskedField, PasswordField 어노테이션을 붙이는 코드 생성 도구와 Jackson 인트로스펙터.
- 파일 10개
- 이어진 모듈: service:secrets/masker, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, common/src/main/java/org/openmetadata/annotations/utils, service:config/source

## common/src/main/java/org/openmetadata/annotations/utils
클래스 필드에 특정 어노테이션이 있는지 검사하는 AnnotationChecker. checkIfAnyClassFieldsHasAnnotation 과 isExposedFieldPresent 를 제공한다.
- 파일 1개
- 이어진 모듈: common/src/main/java/org/openmetadata/annotations

## common/src/main/java/org/openmetadata/common/utils
클래스패스 리소스 색인과 조회(getResources), 날짜 오프셋 계산(getDateByOffset, dateInRange) 등을 담은 공통 유틸 CommonUtil.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:ontology, service:rdf, service:datacontract/odcs

## service:
서버 핵심 모듈. OpenMetadataApplication 이 서비스를 기동하고, Entity 가 저장소를 등록하며, TypeRegistry 가 사용자 정의 속성 스키마를, ResourceRegistry 가 리소스 권한을 관리한다.
- 이 영역의 파일 9개 (폴더 전체 10개): Entity.java, FunctionList.java, JsonPatchMessageBodyReader.java, JsonPatchProvider.java, OpenMetadataApplication.java, OpenMetadataApplicationConfig.java, OpenMetadataApplicationConfigHolder.java, ResourceRegistry.java, TypeRegistry.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(Entity.java, OpenMetadataApplication.java, OpenMetadataApplicationConfig.java, ResourceRegistry.java); 새 이름: inheritedParentTerms, setFieldTags, getEntityTypesWithLifecycleStage, createAssetServlet, getDao, registerSamlServlets, isSamlServletRegistered, reconcileDeploymentSettings, settingsChangeWatcher, initialize, getSwaggerBundleConfiguration, getWebConfiguration 외 9개; 없어진 이름: registerDistributedRdfJobParticipant
- 이어진 모듈: service:jdbi3, service:search/indexes, service:util, service:resources/ai

## service:exception
서버 예외 클래스와 응답 매핑. EntityNotFoundException, CatalogExceptionMessage 의 메시지, CatalogGenericExceptionMapper, ConstraintViolationExceptionMapper 가 오류를 HTTP 응답으로 바꾼다.
- 파일 35개
- 이어진 모듈: service:jdbi3, service:util, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, service:security/auth

## service:initialization
엔티티 삭제 최적화에 쓰는 계층형 락 관리자를 시작 시 설정하는 LockManagerInitializer.
- 파일 1개
- 이어진 모듈: service:, service:jdbi3, service:lock

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 40개 (폴더 전체 187개): AssetEditService.java, AssetLabelEdits.java, AssetRealizationCodec.java, AssetRepository.java, AssetTagLabelService.java, BoundedListFilter.java, BulkExecutor.java, ChildFieldPageReader.java, CollectionDAO.java, CoreRelationshipDAOs.java, DaoListFilter.java, DeadlockRetry.java, DeletionLock.java, DeletionLockDAO.java, DeletionLockMapper.java, EntityCacheRepair.java, EntityDAO.java, EntityDataDAOs.java, EntityPatchBatch.java, EntityProfileRepository.java, EntityRelationshipRepository.java, EntityRepository.java, EntityTimeSeriesDAO.java, EntityTimeSeriesRepository.java, Filter.java, HikariCPDataSourceFactory.java, ListFilter.java, MemoryCountFetcher.java, QuartzConnectionProvider.java, ReadBundle.java, ReadBundleContext.java, ReadPlan.java, ReadPlanBuilder.java, ReadPlanner.java, ReadPrefetchKey.java, Repository.java, RepositoryTransactionContext.java, SharedRowMappers.java, TimeSeriesDAOs.java, TransactionRollbackTracker.java
- 이어진 모듈: service:util, schema:type, service:, service:util/jdbi

## service:jdbi3/locator
DB 종류(MySQL, PostgreSQL)에 맞는 SQL 을 고르는 JDBI 어노테이션. ConnectionAwareAnnotationSqlLocator 와 ConnectionType 이 연결 종류별 쿼리를 찾는다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(ConnectionAwareSqlBatch.java, ConnectionAwareSqlBatchContainer.java, ConnectionAwareSqlQuery.java, ConnectionAwareSqlQueryContainer.java, ConnectionAwareSqlUpdate.java, ConnectionAwareSqlUpdateContainer.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:migration/utils/v210, service:jobs, service:

## service:lock
엔티티 삭제 시 하위 엔티티가 고아로 남지 않도록 계층 잠금을 관리하는 HierarchicalLockManager. acquireDeletionLock 으로 잠그고 checkModificationAllowed 로 수정 가능 여부를 확인한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(HierarchicalLockManager.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:, service:exception, service:initialization

## service:mapper
요청 객체(Create/Update)를 엔티티로 복사하는 매퍼의 기반 인터페이스. EntityMapper 의 copy 와 validateDomains, 시계열용 EntityTimeSeriesMapper, EntityUpdateMapper 가 있다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(EntityMapper.java, EntityUpdateMapper.java); 이름은 그대로
- 이어진 모듈: service:resources/ai, service:resources/dqtests, service:resources/databases, service:resources/drives

## service:resources
REST 리소스의 공통 기반. CollectionRegistry 가 리소스를 등록하고, EntityResource 가 목록·조회·버전 처리를 맡으며 ChangeSummaryResource 가 변경 요약을 조회한다.
- 이 영역의 파일 4개 (폴더 전체 5개): Collection.java, CollectionRegistry.java, EntityResource.java, EntityTimeSeriesResource.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ChangeSummaryResource.java, CollectionRegistry.java, EntityResource.java); 새 이름: addCollectionDescriptor, addFollowerInternal, deleteFollowerInternal, updateVoteInternal, authorizeView, authorizeFollowerMutation, addPermissions, isPermissionsRequested, CursorPage, listCursorPaged, authorizeDomainChange, resolveDomainsById 외 11개
- 이어진 모듈: service:resources/ai, service:util, service:resources/ontology, service:resources/dqtests

## service:resources/filters
JAX-RS ETag 필터. ETagRequestFilter 가 If-Match 헤더를 ThreadLocal 에 저장하고 ETagResponseFilter 가 응답에 ETag 를 붙이며 변경 없으면 304 로 응답한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ETagResponseFilter.java); 이름은 그대로
- 이어진 모듈: service:util, service:, service:monitoring, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, ChildFieldResolver, 정리 작업(EntityRelationshipCleanup), CSV·삭제·이동 메시지, URL 검증과 설명 새니타이저를 둔다.
- 이 영역의 파일 13개 (폴더 전체 92개): ChildFieldResolver.java, DIContainer.java, EntityETag.java, EntityFieldUtils.java, EntityHierarchyList.java, EntityRelationshipCleanup.java, EntityRelationshipCleanupUtil.java, EntityUrls.java, EntityUtil.java, EntityWithType.java, FullyQualifiedName.java, JsonPatchUtils.java, RestUtil.java
- 이어진 모듈: service:jdbi3, schema:type, service:, service:resources/ai

## service:util/jdbi
JDBI 설정과 DB 접근 보조. JdbiUtils 초기화, BindFQN, BindJson, BindUUID 등 바인더, AWS RDS·Azure 데이터베이스 인증 제공자, 느린 쿼리 로거 OMSqlLogger를 둔다.
- 파일 16개
- 이어진 모듈: service:jdbi3, service:util, common/src/main/java/org/openmetadata/common/utils, service:

## service:util/relationshipcleanup
관계 정리(orphan 제거) 검증. RelationshipValidator 구현체가 관계의 고아 여부를 판단하고 BatchEntityExistenceResolver가 엔티티 존재를 일괄 조회한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BatchEntityExistenceResolver.java); 새 이름: existsInConversationRepository; 없어진 이름: existsInFeedRepository
- 이어진 모듈: service:jdbi3, service:util, schema:type, service:

## openmetadata-spec/src/main/java/org/openmetadata/schema
스키마 모듈의 공통 인터페이스. EntityInterface, CreateEntity, NamedEntityInterface, ServiceEntityInterface, CreationAudited, EntityTimeSeriesInterface 등 엔티티 공통 접근 계약을 정의한다.
- 파일 17개
- 이어진 모듈: service:jdbi3, schema:type, service:security/policyevaluator, service:alerting/audience

## openmetadata-spec/src/main/java/org/openmetadata/schema/entity/ai
AI 애플리케이션과 MCP 서버 거버넌스 메타데이터가 공유하는 등록·승인 이정표를 담는 AIGovernanceRegistration 클래스.
- 파일 1개
- 이어진 모듈: service:resources/ai

## openmetadata-spec/src/main/java/org/openmetadata/schema/exception
JSON 파싱 실패를 나타내는 예외 클래스 JsonParsingException을 제공하는 스키마 예외 모듈.
- 파일 1개
- 이어진 모듈: service:util, service:jdbi3, service:config/source, service:datacontract/odcs

## openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements
거버넌스 워크플로 정의 인터페이스. WorkflowNodeDefinitionInterface가 노드의 config, input, output, 노드 유형을 다루고 WorkflowTriggerInterface가 트리거를 나타낸다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorkflowNodeDefinitionInterface.java); 이름은 그대로
- 이어진 모듈: schema:governance/workflows/elements/nodes/automatedTask, service:governance/workflows, service:governance/workflows/elements, schema:governance/workflows/elements/triggers

## openmetadata-spec/src/main/java/org/openmetadata/schema/utils
스키마 공용 유틸. JsonUtils JSON 변환, JsonDiff RFC 6902 패치 계산과 ArrayAlignment 배열 정렬, ResultList 목록 응답, EntityInterfaceUtil 이름 인용, VersionUtils를 제공한다.
- 파일 6개
- 이어진 모듈: service:jdbi3, service:secrets/converter, service:util, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools

## openmetadata-spec/src/main/java/org/openmetadata/sdk
파이프라인 서비스(Airflow 등) 호출 규약. PipelineServiceClientInterface가 파이프라인 실행·로그·중단을 정의하고 RunOptions가 1회 실행 옵션을 담는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PipelineServiceClientInterface.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:clients/pipeline, service:resources/apps, schema:entity/services/ingestionPipelines

## openmetadata-spec/src/main/java/org/openmetadata/sdk/exception
SDK 예외 클래스 모음. WebServiceException을 바탕으로 검색, CSV 내보내기, 파이프라인 서비스, 사용자 생성, 엔티티 업데이트 등 영역별 오류를 정의한다.
- 파일 14개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SearchIndexNotFoundException.java); 새 이름: withStatus
- 이어진 모듈: service:exception, service:jdbi3, service:search, service:search/elasticsearch

## openmetadata-spec/src/main/java/org/openmetadata/search
검색 인덱스 매핑 설정. IndexMapping이 인덱스 이름, 별칭, 매핑 파일을 담고 IndexMappingLoader가 매핑 설정을 읽어 싱글턴으로 제공한다.
- 파일 2개
- 이어진 모듈: service:search, service:apps/bundles/searchIndex, service:search/elasticsearch, service:search/opensearch

## openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline
파이프라인 서비스 클라이언트 추상 클래스 PipelineServiceClient. 서비스 URL 검증, 서버·클라이언트 버전 비교, 상태 확인 응답과 기본 인증 헤더를 만든다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PipelineServiceClient.java); 새 이름: buildStatus, getRetryBackoffMillis, isRetryableStatus, retryForServiceStatus
- 이어진 모듈: schema:entity/services/ingestionPipelines, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, common/src/main/java/org/openmetadata/common/utils, service:clients/pipeline

## openmetadata-spec/src/main/java/org/openmetadata/service/logstorage
수집 파이프라인 로그를 저장하는 교체 가능한 저장소 구현을 위한 인터페이스 LogStorageInterface.
- 파일 1개
- 이어진 모듈: service:logstorage, service:jdbi3, service:resources/services/ingestionpipelines
