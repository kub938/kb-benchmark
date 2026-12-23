# 영역: sdk

The Java SDK the ITs call the server through. The ITs that name a changed SDK class, directly or through other SDK classes, cover it.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-sdk/src/main/java/org/openmetadata/sdk
SDK 진입점. OM 이 init 과 find, create, list 등 fluent API 를 제공하고, EntityReferences 가 엔티티를 EntityReference 로 바꾼다.
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, schema:type

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/api
SDK 의 Bulk, Lineage, Search fluent API 와 BulkAPI, LineageAPI, SearchAPI 요청 객체. 일괄 작업, 계보 조회, 검색과 집계를 호출한다.
- 파일 6개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/client
SDK 클라이언트. OpenMetadataClient 가 각 엔티티 서비스(tables, dashboards, pipelines 등)를 노출하고 OpenMetadata 가 전역 클라이언트를 초기화한다.
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent, openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/config
SDK 설정 OpenMetadataConfig. baseUrl, accessToken, 헤더, 연결과 읽기와 쓰기 타임아웃, 디버그 여부를 builder 로 담는다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/examples, openmetadata-sdk/src/main/java/org/openmetadata/sdk/network

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities
엔티티별 SDK 래퍼. Table, Database, Dashboard, Pipeline, Glossary, Tag, Team, TestCase 등의 create, retrieve, update, delete, list 를 제공한다.
- 파일 41개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/models, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, schema:api/data

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/examples
SDK 사용 예제. BuilderEndToEnd 와 PureFluentAPIExample 이 main 에서 builder 와 fluent API 로 엔티티를 다루는 방법을 보여 준다.
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/config, schema:entity/data

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/exception
SDK 예외 OpenMetadataException. 상태 코드(getStatusCode)와 오류 코드(getErrorCode)를 담는다.
- 파일 1개

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions
SDK 예외 계층. ApiException, AuthenticationException, ConflictException, ForbiddenException, InvalidRequestException, RateLimitException 이 HTTP 오류를 구분한다.
- 파일 7개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/services, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets, openmetadata-sdk/src/main/java/org/openmetadata/sdk/network

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent
엔티티별 fluent API. Tables, Databases, Glossaries, Pipelines, DataContracts, Pages, Apps 등 create, find, list 와 CSV 내보내기 및 가져오기를 제공한다.
- 파일 55개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, schema:type, schema:entity/data, schema:api/data

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders
엔티티 생성용 fluent builder. TableBuilder, DatabaseBuilder, TestCaseBuilder, PipelineBuilder 등이 name, description 을 받아 build, create, createOrUpdate 를 한다.
- 파일 32개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, schema:entity/data, schema:api/data, schema:entity/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections
엔티티 목록을 자동 페이지네이션으로 순회하는 Collection 클래스. TableCollection, DatabaseCollection 등이 loadNextPage, iterator, stream, toList 를 제공한다.
- 파일 25개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/models, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, schema:entity/data, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common
fluent API 공통 기능. CsvOperations 가 WebSocket 을 지원하는 CSV 내보내기와 가져오기를, EntityRestorer 와 AsyncEntityRestorer 가 삭제 복원을 맡는다.
- 파일 3개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:type, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/models

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/request
fluent 요청 빌더. ListRequest 의 필터와 페이지네이션, RetrieveRequest 의 필드 확장, UpdateRequest 의 set 과 save, DeleteRequest 의 recursive 와 hardDelete 를 담는다.
- 파일 4개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent, openmetadata-sdk/src/main/java/org/openmetadata/sdk/models

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/wrappers
엔티티 수정용 fluent 래퍼. FluentTable, FluentPipeline 등이 withDescription, addTag 으로 변경을 모아 save 로 반영하며 isModified 로 변경 여부를 알려 준다.
- 파일 22개
- 이어진 모듈: schema:type, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, schema:entity/data, schema:tests

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/models
SDK 요청과 응답 모델. ListParams, ListResponse, ErrorResponse, AsyncJobResponse, TableColumnList, 삭제 옵션 파라미터(TableUpdateParams 등)를 담는다.
- 파일 10개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/collections, openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities, openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/network
SDK HTTP 계층. OpenMetadataHttpClient 가 요청을 만들어 동기와 비동기로 실행하고 오류 응답을 처리하며, RequestOptions 가 헤더와 쿼리와 타임아웃을 담는다.
- 파일 4개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/services, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/drives, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/storages

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/resources
BaseResource. 엔티티 REST 리소스의 create, get, getByName, list, update, upsert, patch, delete 를 구현하고 스냅숏을 비교해 patch 를 만든다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/models, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services
EntityServiceBase. SDK 엔티티 서비스의 공통 기반으로 create, upsert, get, getByName, list, bulkCreateOrUpdate 와 스냅숏 기반 patch 를 제공한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/services, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/drives, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/storages

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ai
AI 엔티티 서비스. AIApplicationService, LLMModelService, McpServerService, PromptTemplateService 가 각 엔티티의 클래스와 create 를 정의한다.
- 파일 4개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/apiservice
API 서비스 엔티티용 SDK 서비스. APICollectionService 와 APIEndpointService 가 getEntityClass 와 create 를 정의한다.
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/automations
WorkflowService. 자동화 워크플로 엔티티의 SDK 서비스로 getEntityClass 와 create 를 정의한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/bots
BotService. 봇 엔티티의 SDK 서비스로 getEntityClass 와 create 를 정의한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/bulk
BulkAPI. 엔티티 일괄 생성, 수정, 삭제와 비동기 처리, 일괄 태그 추가와 제거, 작업 상태 조회를 호출한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/classification
분류와 태그 SDK 서비스. ClassificationService 와 TagService 가 getEntityClass 와 create 를 정의한다.
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/context
ContextMemoryService. Context Center 의 ContextMemory 엔티티를 위한 SDK 서비스로 create 와 put 을 제공한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:api/context

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/dataassets
데이터 자산 SDK 서비스. Table, Topic, Pipeline, Chart, Dashboard, MlModel, Query, Metric, SearchIndex 서비스가 컬럼, 샘플 데이터, 프로파일, 파이프라인 상태 API 를 담는다.
- 파일 11개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:api/data

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/databases
데이터베이스 계열 SDK 서비스. DatabaseService, DatabaseSchemaService(프로파일러 설정 포함), StoredProcedureService 가 create 와 조회를 정의한다.
- 파일 3개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/datacontracts
DataContractService. 데이터 계약의 생성과 수정, 검증, 결과 추가와 삭제, ODCS 형식 내보내기와 가져오기를 호출한다.
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, schema:entity/datacontract, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/datainsight
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:api/dataInsight

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/domains
(설명 없음)
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, schema:api/domains, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/drives
(설명 없음)
- 파일 6개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, schema:api/data, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/events
(설명 없음)
- 파일 3개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/feed
(설명 없음)
- 파일 3개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:entity/feed

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/glossary
(설명 없음)
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/governance
(설명 없음)
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/importexport
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ingestion
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/knowledge
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/kpi
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:api/dataInsight/kpi

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/learning
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services, schema:api/learning

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/lineage
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/policies
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/search
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/services
(설명 없음)
- 파일 11개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/storages
(설명 없음)
- 파일 5개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/system
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, schema:configuration

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/tasks
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:api/tasks, openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/models, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/teams
(설명 없음)
- 파일 4개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/network, openmetadata-sdk/src/main/java/org/openmetadata/sdk/client, openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions, openmetadata-sdk/src/main/java/org/openmetadata/sdk/services

## openmetadata-sdk/src/main/java/org/openmetadata/sdk/websocket
(설명 없음)
- 파일 2개
- 이어진 모듈: openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/common, schema:type
