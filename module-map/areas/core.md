# 영역: core

The entity framework and server wiring every entity goes through: a change here can break any IT, so it runs the full suite.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## common/src/main/java/org/openmetadata/annotations
JSON 스키마에서 생성되는 Java 클래스에 Deprecated, ExposedField, MaskedField, PasswordField 어노테이션을 붙이는 코드 생성 도구와 Jackson 인트로스펙터.
- 파일 10개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema/utils, common/src/main/java/org/openmetadata/annotations/utils, service:secrets, service:secrets/masker

## common/src/main/java/org/openmetadata/annotations/utils
클래스 필드에 특정 어노테이션이 있는지 검사하는 AnnotationChecker. checkIfAnyClassFieldsHasAnnotation 과 isExposedFieldPresent 를 제공한다.
- 파일 1개
- 이어진 모듈: common/src/main/java/org/openmetadata/annotations

## common/src/main/java/org/openmetadata/common/utils
클래스패스 리소스 색인과 조회(getResources), 날짜 오프셋 계산(getDateByOffset, dateInRange) 등을 담은 공통 유틸 CommonUtil.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:ontology, service:datacontract/odcs, service:rdf

## service:
서버 핵심 모듈. OpenMetadataApplication 이 서비스를 기동하고, Entity 가 저장소를 등록하며, TypeRegistry 가 사용자 정의 속성 스키마를, ResourceRegistry 가 리소스 권한을 관리한다.
- 이 영역의 파일 9개 (폴더 전체 10개): Entity.java, FunctionList.java, JsonPatchMessageBodyReader.java, JsonPatchProvider.java, OpenMetadataApplication.java, OpenMetadataApplicationConfig.java, OpenMetadataApplicationConfigHolder.java, ResourceRegistry.java, TypeRegistry.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(Entity.java, OpenMetadataApplication.java); 없어진 이름: registerDistributedRdfJobParticipant
- 이어진 모듈: service:jdbi3, service:search/indexes, service:util, service:resources/ai

## service:exception
서버 예외 클래스와 JAX-RS 예외 매퍼 모음. EntityNotFoundException, CatalogExceptionMessage, CatalogGenericExceptionMapper 등이 오류 응답 상태와 메시지를 만든다.
- 파일 33개
- 이어진 모듈: service:jdbi3, service:util, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, service:security/auth

## service:initialization
엔티티 삭제 최적화에 쓰는 계층형 락 관리자를 시작 시 설정하는 LockManagerInitializer.
- 파일 1개
- 이어진 모듈: service:, service:jdbi3, service:lock

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 34개 (폴더 전체 175개): AssetRealizationCodec.java, AssetRepository.java, BoundedListFilter.java, BulkExecutor.java, CollectionDAO.java, CoreRelationshipDAOs.java, DaoListFilter.java, DeadlockRetry.java, DeletionLock.java, DeletionLockDAO.java, DeletionLockMapper.java, EntityCacheRepair.java, EntityDAO.java, EntityDataDAOs.java, EntityProfileRepository.java, EntityRelationshipRepository.java, EntityRepository.java, EntityTimeSeriesDAO.java, EntityTimeSeriesRepository.java, Filter.java, HikariCPDataSourceFactory.java, ListFilter.java, MemoryCountFetcher.java, QuartzConnectionProvider.java, ReadBundle.java, ReadBundleContext.java, ReadPlan.java, ReadPlanBuilder.java, ReadPlanner.java, ReadPrefetchKey.java, Repository.java, RepositoryTransactionContext.java, SharedRowMappers.java, TimeSeriesDAOs.java
- 이어진 모듈: service:util, schema:type, service:, service:resources/ai

## service:jdbi3/locator
DB 종류(MySQL, PostgreSQL)에 맞는 SQL 을 고르는 JDBI 어노테이션. ConnectionAwareAnnotationSqlLocator 와 ConnectionType 이 연결 종류별 쿼리를 찾는다.
- 파일 8개
- 이어진 모듈: service:jdbi3, service:migration/utils/v210, service:jobs, service:

## service:lock
엔티티 삭제 시 하위 엔티티가 고아로 남지 않도록 계층 잠금을 관리하는 HierarchicalLockManager. acquireDeletionLock 으로 잠그고 checkModificationAllowed 로 수정 가능 여부를 확인한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:exception, service:initialization

## service:mapper
요청 객체(Create/Update)를 엔티티로 복사하는 매퍼의 기반 인터페이스. EntityMapper 의 copy 와 validateDomains, 시계열용 EntityTimeSeriesMapper, EntityUpdateMapper 가 있다.
- 파일 3개
- 이어진 모듈: service:resources/ai, service:resources/dqtests, service:resources/databases, service:resources/drives

## service:resources
REST 리소스의 공통 기반. CollectionRegistry 가 리소스를 등록하고, EntityResource 가 목록·조회·버전 처리를 맡으며 ChangeSummaryResource 가 변경 요약을 조회한다.
- 이 영역의 파일 4개 (폴더 전체 5개): Collection.java, CollectionRegistry.java, EntityResource.java, EntityTimeSeriesResource.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CollectionRegistry.java, EntityResource.java); 새 이름: addCollectionDescriptor, addFollowerInternal, deleteFollowerInternal, authorizeFollowerMutation, addPermissions, isPermissionsRequested, CursorPage, listCursorPaged, authorizeBulkAssetsPermission
- 이어진 모듈: service:resources/ai, service:resources/ontology, service:util, service:resources/dqtests

## service:resources/filters
JAX-RS ETag 필터. ETagRequestFilter 가 If-Match 헤더를 ThreadLocal 에 저장하고 ETagResponseFilter 가 응답에 ETag 를 붙이며 변경 없으면 304 로 응답한다.
- 파일 2개
- 이어진 모듈: service:util, service:, service:monitoring, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:util
서버 공용 유틸리티 모음. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, 고아 관계 정리, CSV 가져오기·내보내기 메시지, 외부 URL 정책 등이 있다.
- 이 영역의 파일 11개 (폴더 전체 90개): DIContainer.java, EntityETag.java, EntityFieldUtils.java, EntityHierarchyList.java, EntityRelationshipCleanup.java, EntityRelationshipCleanupUtil.java, EntityUtil.java, EntityWithType.java, FullyQualifiedName.java, JsonPatchUtils.java, RestUtil.java
- 이어진 모듈: service:jdbi3, schema:type, service:resources/ai, service:resources/dqtests

## service:util/jdbi
JDBI 설정과 DB 접근 보조. JdbiUtils가 JDBI를 구성하고 Bind* 어노테이션이 FQN, UUID, JSON 파라미터를 바인딩하며 AWS RDS, Azure 인증 제공자와 OMSqlLogger가 있다.
- 파일 14개
- 이어진 모듈: service:jdbi3, service:util, common/src/main/java/org/openmetadata/common/utils, service:

## service:util/relationshipcleanup
관계 정리(orphan 제거) 검증. RelationshipValidator 구현체가 관계의 고아 여부를 판단하고 BatchEntityExistenceResolver가 엔티티 존재를 일괄 조회한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BatchEntityExistenceResolver.java); 새 이름: existsInConversationRepository; 없어진 이름: existsInFeedRepository
- 이어진 모듈: service:jdbi3, service:util, schema:type, service:

## openmetadata-spec/src/main/java/org/openmetadata/schema
엔티티 스키마 공통 인터페이스. EntityInterface, CreateEntity, NamedEntityInterface, EntityTimeSeriesInterface 등이 소유자, 태그, 도메인 같은 공통 필드 접근자를 정의한다.
- 파일 16개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceEntityInterface.java); 새 이름: getServiceAttributes
- 이어진 모듈: service:jdbi3, schema:type, service:security/policyevaluator, service:util

## openmetadata-spec/src/main/java/org/openmetadata/schema/entity/ai
AI 애플리케이션과 MCP 서버 거버넌스 메타데이터가 공유하는 등록·승인 이정표를 담는 AIGovernanceRegistration 클래스.
- 파일 1개
- 이어진 모듈: service:resources/ai

## openmetadata-spec/src/main/java/org/openmetadata/schema/exception
JSON 파싱 실패를 나타내는 예외 클래스 JsonParsingException을 제공하는 스키마 예외 모듈.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:util, service:datacontract/odcs, service:formatter/entity

## openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements
거버넌스 워크플로 정의 인터페이스. WorkflowNodeDefinitionInterface가 노드의 config, input, output, 노드 유형을 다루고 WorkflowTriggerInterface가 트리거를 나타낸다.
- 파일 2개
- 이어진 모듈: schema:governance/workflows/elements/nodes/automatedTask, service:governance/workflows/elements, schema:governance/workflows/elements/triggers, service:migration/utils/v190

## openmetadata-spec/src/main/java/org/openmetadata/schema/utils
스키마 공통 유틸. JsonUtils가 JSON·POJO 변환을 하고 ResultList가 목록 응답을 감싸며 EntityInterfaceUtil이 이름 인용, VersionUtils가 버전을 처리한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(EntityInterfaceUtil.java, ResultList.java); 새 이름: getEntityPermissions, setEntityPermissions
- 이어진 모듈: service:jdbi3, service:secrets/converter, service:util, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools

## openmetadata-spec/src/main/java/org/openmetadata/sdk
파이프라인 서비스(Airflow 등) 호출 규약. PipelineServiceClientInterface가 파이프라인 실행·로그·중단을 정의하고 RunOptions가 1회 실행 옵션을 담는다.
- 파일 2개
- 이어진 모듈: service:jdbi3, service:clients/pipeline, service:resources/apps, schema:entity/services/ingestionPipelines

## openmetadata-spec/src/main/java/org/openmetadata/sdk/exception
SDK 예외 클래스 모음. WebServiceException을 바탕으로 검색, CSV 내보내기, 파이프라인 서비스, 사용자 생성, 엔티티 업데이트 등 영역별 오류를 정의한다.
- 파일 14개
- 이어진 모듈: service:exception, service:search/elasticsearch, service:search/opensearch, service:jdbi3

## openmetadata-spec/src/main/java/org/openmetadata/search
검색 인덱스 매핑 설정. IndexMapping이 인덱스 이름, 별칭, 매핑 파일을 담고 IndexMappingLoader가 매핑 설정을 읽어 싱글턴으로 제공한다.
- 파일 2개
- 이어진 모듈: service:search, service:apps/bundles/searchIndex, service:search/elasticsearch, service:search/opensearch

## openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline
파이프라인 서비스 클라이언트 추상 클래스 PipelineServiceClient. 서비스 URL 검증, 서버·클라이언트 버전 비교, 상태 확인 응답과 기본 인증 헤더를 만든다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PipelineServiceClient.java); 새 이름: buildStatus, getRetryBackoffMillis, isRetryableStatus, retryForServiceStatus
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, schema:entity/services/ingestionPipelines, common/src/main/java/org/openmetadata/common/utils, service:clients/pipeline

## openmetadata-spec/src/main/java/org/openmetadata/service/logstorage
수집 파이프라인 로그를 저장하는 교체 가능한 저장소 구현을 위한 인터페이스 LogStorageInterface.
- 파일 1개
- 이어진 모듈: service:logstorage, service:jdbi3, service:resources/services/ingestionpipelines
