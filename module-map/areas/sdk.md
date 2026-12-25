# 영역: sdk

The Java SDK the ITs call the server through. The ITs that name a changed SDK class, directly or through other SDK classes, cover it.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-sdk/src/main/java/org/openmetadata/sdk
SDK 진입점. OM 이 init 과 엔티티별 접근(Table, User, Team 등)을 제공하고 EntityReferences 가 엔티티를 EntityReference 로 바꾼다.
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, schema:type

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/api
SDK 의 Bulk, Lineage, Search 유창한 API 와 BulkAPI, LineageAPI, SearchAPI 요청과 응답 모델. 대량 작업, 리니지 조회와 연결, 검색과 집계를 다룬다.
- 파일 6개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/search

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/client
SDK 클라이언트. OpenMetadataClient 가 엔티티별 서비스(tables, dashboards, pipelines 등)를 제공하고 OpenMetadata 가 전역 클라이언트를 초기화한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(OpenMetadataClient.java); 새 이름: relationshipTypes, ontologyAxioms, ontologyShapes, ontologies, ontologyReleases, ontologyConcepts, ontologyProperties, ontologyAi, ontologyBulk, ontologyChangeSets, ontologyDeclinedDefinitions, ontologyEditLocks 외 6개; 없어진 이름: feed
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent, openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/config
SDK 설정 OpenMetadataConfig. baseUrl, accessToken, 헤더, 연결과 읽기와 쓰기 타임아웃, debug 와 테스트 모드를 builder 로 지정한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(OpenMetadataConfig.java); 새 이름: getRequestListeners, getHeaderProviders, requestListener, headerProvider
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/examples, openmetadata-sdk/src/main/java/org/openmetadata/sdk/network

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities
SDK 의 엔티티별 정적 래퍼. Table, Dashboard, Pipeline, User 등이 create, retrieve, update, patch, delete, list 를 REST 클라이언트로 호출한다.
- 파일 37개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 12개 바뀜(Container.java, Dashboard.java, Database.java, DatabaseSchema.java, MlModel.java, Pipeline.java 외 6개); 이름은 그대로
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/models, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:api/data

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/examples
SDK 사용 예제. BuilderEndToEnd 와 PureFluentAPIExample 의 main 이 빌더와 유창한 API 사용법을 보여 준다.
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/config, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/wrappers

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/exception
SDK 의 OpenMetadataException. 상태 코드(getStatusCode)와 오류 코드(getErrorCode)를 가진 기본 예외다.
- 파일 1개

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions
SDK 예외 계층. ApiException, AuthenticationException, ConflictException(409), ForbiddenException(403), InvalidRequestException, RateLimitException 을 둔다.
- 파일 7개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ontology, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/services, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent
SDK 의 엔티티별 유창한 API. Tables, Databases, Glossaries, Domains, DataContracts, Pages, Apps 등이 create, find, list, update, delete 와 CSV 내보내기를 제공한다.
- 파일 55개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 13개 바뀜(AIApplications.java, CustomProperties.java, DashboardServices.java, Dashboards.java, GlossaryRelationTypes.java, GlossaryTerms.java 외 7개); 새 이름: entityId, usageDetailed, createMany, deleteByName, createMany; 없어진 이름: FluentTable, getTable, withOwners, withDomains, withDataProducts, save
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/models, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:type

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders
SDK 엔티티 빌더. TableBuilder, DatabaseBuilder, TestCaseBuilder, ColumnBuilder 등이 name, description, build, create, createOrUpdate 로 엔티티를 만든다.
- 파일 32개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 29개 바뀜(ChartBuilder.java, ClassificationBuilder.java, ContainerBuilder.java, DashboardBuilder.java, DashboardDataModelBuilder.java, DashboardServiceBuilder.java 외 23개); 새 이름: service, dataModelType, columns, entityType, testPlatforms, testPlatform, owners, owner, supportedDataTypes, provider, parameterDefinition, dataQualityDimension 외 4개; 없어진 이름: extension, extension, extension, extension, extension, extension, extension, extension, extension, extension
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:entity/data, schema:api/data

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections
SDK 엔티티 목록 컬렉션. TableCollection, DatabaseCollection 등이 limit, after 와 loadNextPage 로 자동 페이지네이션하며 iterator 와 stream 을 제공한다.
- 파일 25개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 25개 바뀜(ChartCollection.java, ClassificationCollection.java, ContainerCollection.java, DashboardCollection.java, DashboardDataModelCollection.java, DataProductCollection.java 외 19개); 새 이름: fetchPage, fetchNextPage, PageResult, fetchPage, fetchNextPage, PageResult, fetchPage, fetchNextPage, PageResult, fetchPage, fetchNextPage, PageResult 외 12개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/models, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:entity/data

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common
SDK 공통 유창한 기능. CsvOperations 가 WebSocket 을 쓰는 CSV 내보내기와 가져오기를, EntityRestorer 와 AsyncEntityRestorer 가 삭제된 엔티티 복원을 맡는다.
- 파일 3개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:type, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/request
SDK 의 fluent 요청 빌더. ListRequest(페이지 조회), RetrieveRequest, UpdateRequest, DeleteRequest, BulkCreateRequest 로 엔티티를 조회·수정·삭제·일괄 생성한다.
- 파일 5개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent, openmetadata-sdk/src/main/java/org/openmetadata/sdk/models, schema:type

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/wrappers
SDK 의 FluentTable, FluentDashboard 같은 유창한 래퍼. withDescription, addTag, withOwners 로 엔티티를 바꾸고 save 로 서버에 저장한다.
- 파일 17개
- 이어진 모듈: schema:type, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, schema:entity/data, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/models
SDK 요청과 응답 모델. ListParams, ListResponse, Paging, ErrorResponse, AsyncJobResponse 와 Table, Database 의 recursive, hardDelete 갱신 인자를 정의한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ListResponse.java); 이름은 그대로
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections, openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/network
SDK의 HTTP 통신 계층. OpenMetadataHttpClient 가 요청을 만들고 execute, executeAsync 로 보내며, RequestOptions, RequestListener 로 헤더와 지연 시간 측정을 다룬다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(HttpClient.java, OpenMetadataHttpClient.java); 새 이름: executeForType, createObjectMapper, constructType, readValue, applyDynamicHeaders, applyHeaderEntries, isVoidType, executeForType
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ontology, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/services, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/drives

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/resources
SDK 의 BaseResource. 엔티티 스냅샷을 저장해 create, get, getByName, list, update, upsert, patch, delete 를 공통으로 처리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BaseResource.java); 이름은 그대로
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/models, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services
SDK 서비스의 기반 EntityServiceBase. 스냅샷 캐시, create, upsert, 대량 생성, get, getByName, list 와 컨텍스트 조회를 공통으로 구현한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityServiceBase.java); 새 이름: TagOwner, equals, hashCode, FetchedTags, boundedSnapshots, rememberFetchedTags, rememberPopulatedTags, rebaseSubmittedTags, guardTagEdits, fetchUpdateBaseline, pruneFieldsNotPresentInUpdated, isServerRepresentation 외 3개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders, openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ai
SDK 의 AI 엔티티 서비스. AIApplicationService, LLMModelService, McpServerService, PromptTemplateService 의 엔티티 클래스와 create 를 정의한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/apiservice
SDK 의 API 서비스 엔티티용 APICollectionService, APIEndpointService. 엔티티 클래스와 create 를 정의한다.
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/automations
SDK 의 자동화 워크플로 엔티티용 WorkflowService. getEntityClass 와 create 를 정의한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/bots
SDK 의 봇 엔티티용 BotService. getEntityClass 와 create 를 정의한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/bulk
SDK 의 BulkAPI 서비스. bulkCreate, bulkUpdate, bulkDelete 와 비동기 변형, 작업 상태 조회, 태그 일괄 추가와 제거를 호출한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/classification
SDK 의 분류와 태그 엔티티용 ClassificationService, TagService. 엔티티 클래스와 create 를 정의한다.
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/context
SDK 의 Context Center 메모리 엔티티용 ContextMemoryService. getEntityClass, create, put 을 정의한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:api/context

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets
SDK 의 데이터 자산 서비스. TableService, PipelineService, DashboardService, TopicService, MetricService, QueryService 등이 자산별 REST 호출을 맡는다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DashboardDataModelService.java, PipelineService.java, TableService.java); 새 이름: upsert, encodeFqn; 없어진 이름: getResultListType
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:api/data

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/databases
SDK 의 데이터베이스 계열 서비스. DatabaseService, DatabaseSchemaService(프로파일러 설정), StoredProcedureService 가 엔티티 호출을 맡는다.
- 파일 3개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/datacontracts
SDK 의 DataContractService. 데이터 계약 생성, 엔티티별 조회, 검증, 결과 추가와 삭제, ODCS 내보내기와 가져오기를 호출한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataContractService.java); 이름은 그대로
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, schema:entity/datacontract, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/datainsight
SDK에서 데이터 인사이트 차트(DataInsightChart)를 만들고 조회하는 DataInsightChartService 클라이언트.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:api/dataInsight

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/domains
SDK의 데이터 제품과 도메인 클라이언트. DataProductService 는 자산 일괄 추가·삭제와 입력·출력 포트를, DomainService 는 도메인 생성과 태스크 목록을 다룬다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataProductService.java); 이름은 그대로
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, schema:api/domains, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/drives
SDK의 Drive 계열 클라이언트. ContextFileService, FolderService(getContents), DirectoryService, FileService, SpreadsheetService, WorksheetService 로 파일 엔티티를 만들고 이동한다.
- 파일 6개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, schema:api/data, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/events
SDK의 이벤트 클라이언트. ChangeEventService 는 변경 이벤트를 종류별로 조회하고, EventSubscriptionService 와 NotificationTemplateService 는 구독과 알림 템플릿을 만든다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ChangeEventService.java); 이름은 그대로
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/models

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/feed
SDK 의 피드 서비스 클라이언트. AnnouncementService 로 공지를, TaskFormSchemaService 로 태스크 폼 스키마를 REST 로 다룬다.
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:entity/feed

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/glossary
SDK 의 용어집 서비스 클라이언트. GlossaryService, GlossaryTermService 가 용어 관계 그래프(relationGraph)와 온톨로지 요약, 자산 조회를 호출한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryTermService.java); 새 이름: createMany
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, schema:api/data, schema:type, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/governance
SDK의 거버넌스 클라이언트. AIGovernancePolicyService 로 AI 거버넌스 정책을 만들고, WorkflowDefinitionService 로 워크플로 정의를 upsert, trigger, suspend, resume, validate 한다.
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/importexport
SDK의 ImportExportAPI. 엔티티, 데이터베이스, 용어집의 CSV 내보내기와 가져오기를 동기·비동기로 실행하고 작업 상태를 조회한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ingestion
SDK에서 수집 파이프라인(IngestionPipeline)을 만드는 IngestionPipelineService 클라이언트.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/knowledge
SDK의 Context Center 페이지(문서와 퀵 링크) 클라이언트 PageService. 투표, 팔로워 추가·삭제, 페이지 계층 조회와 검색(getHierarchy, searchHierarchy)을 제공한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/kpi
SDK에서 KPI(Kpi) 엔티티를 만들고 조회하는 KpiService 클라이언트.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:api/dataInsight/kpi

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/learning
SDK에서 학습 자료(LearningResource) 엔티티를 만들고 put 으로 갱신하는 LearningResourceService 클라이언트.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:api/learning

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/lineage
SDK의 LineageAPI. 리니지 조회, 추가, 삭제, 내보내기와 이름·엔티티 수 기준 리니지 검색(searchLineage)을 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LineageAPI.java); 이름은 그대로
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ontology
Java SDK 의 온톨로지 서비스 클라이언트. OntologyService, OntologyChangeSetService, OntologyBulkService, OntologyPackService, OntologyAiService 등이 온톨로지 REST API 를 호출한다.
- 파일 16개
- 이어진 모듈: schema:api/data, openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/policies
SDK에서 정책(Policy) 엔티티를 만드는 PolicyService 클라이언트.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/search
SDK의 SearchAPI. 검색 질의, suggest, 엔티티 유형별 개수, 집계, 고급 검색과 SearchBuilder, 재색인(reindex) 호출을 제공한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/api, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/services
SDK 의 서비스 엔티티 클라이언트. DatabaseServiceService, DashboardServiceService, PipelineServiceService, MessagingServiceService 등 서비스 종류별 create 와 조회를 맡는다.
- 파일 12개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/storages
SDK의 스토리지 클라이언트. ContainerService 는 하위 컨테이너와 상위 경로를 조회하고, DirectoryService, FileService, SpreadsheetService, WorksheetService 로 엔티티를 만든다.
- 파일 5개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/system
SDK의 SystemSettingsService. 용어집 관계 유형(glossary relation type) 설정만 조회하고 정의하며, 등록 실패 시 재시도 여부를 판단한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/tasks
SDK의 TaskService. 태스크를 만들고 resolve, close 하며 상태, 담당자, 도메인별과 assigned, created, owned, visible 범위로 목록을 조회한다.
- 파일 1개
- 이어진 모듈: schema:api/tasks, openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/models, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/teams
SDK의 팀과 사용자 클라이언트. PersonaService, RoleService, TeamService(자산 수 포함 팀 목록), UserService(패치 정규화, generateToken)를 제공한다.
- 파일 4개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/websocket
SDK의 WebSocket 모듈. WebSocketManager 가 연결을 관리하고 WebSocketListener 가 비동기 작업(CSV 가져오기·내보내기) 완료를 waitForJob 으로 기다린다.
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common, schema:type
