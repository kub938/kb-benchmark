# 영역: services

Service entities and their connection schemas.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 17개 (폴더 전체 142개): APIServiceRepository.java, DashboardServiceRepository.java, DatabaseServiceRepository.java, DriveServiceRepository.java, LLMServiceRepository.java, McpServiceRepository.java, MessagingServiceRepository.java, MetadataServiceRepository.java, MlModelServiceRepository.java, PipelineServiceRepository.java, SearchServiceRepository.java, SecurityServiceRepository.java, ServiceEntityRepository.java, ServiceHealthProvider.java, ServicesOverviewRepository.java, ServicesOverviewRequest.java, StorageServiceRepository.java
- 이어진 모듈: schema:entity/services, schema:type, service:, openmetadata-service/src/main/java/org/openmetadata/csv

## service:resources/services
서비스 리소스 공통 기반. ServiceEntityResource 가 연결 설정의 복호화와 마스킹 해제를 맡고 ServicesOverviewResource 가 서비스 유형 전반의 개요를 조회한다.
- 파일 2개
- 이어진 모듈: service:jdbi3, schema:type, service:secrets, service:security

## service:resources/services/apiservices
API 서비스 REST API. APIServiceResource 가 API 서비스의 목록·조회·생성·수정·삭제와 테스트 연결 결과 추가를 처리하고 APIServiceMapper 가 변환한다.
- 파일 2개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services, schema:type, service:jdbi3

## service:resources/services/connections
TestConnectionDefinitionResource 가 연결 테스트 정의 REST API 를 제공한다. 정의를 초기 적재(initialize)하고 목록과 이름·ID 단건 조회를 맡는다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:resources, service:limits

## service:resources/services/dashboard
대시보드 서비스 REST API. DashboardServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 Mapper 가 변환한다.
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/database
데이터베이스 서비스 REST API. DatabaseServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 Mapper 가 변환한다.
- 파일 2개
- 이어진 모듈: schema:type, schema:entity/services, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/drive
드라이브 서비스 REST API. DriveServiceResource 가 서비스의 목록·조회·생성·수정·복원·버전 조회와 테스트 연결 결과 추가를 처리하고 Mapper 가 변환한다.
- 파일 2개
- 이어진 모듈: schema:type, schema:entity/services, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/ingestionpipelines
수집 파이프라인 REST API. IngestionPipelineResource 가 파이프라인 생성·목록·실행 상태를 처리하고 AgentTypeResolver 가 agentType 필터를 pipelineType 으로 바꾼다.
- 파일 5개
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:jdbi3, service:util, service:monitoring

## service:resources/services/llm
LLM 서비스 REST API. LLMServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 LLMServiceMapper 가 변환한다.
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/mcp
MCP 서비스 REST API. McpServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 McpServiceMapper 가 변환한다.
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/messaging
메시징 서비스 REST API. MessagingServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 Mapper 가 변환한다.
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/metadata
메타데이터 서비스 REST API. MetadataServiceResource 가 서비스의 목록·조회·생성·수정·팔로워와 기본 서비스 등록(registerMetadataServices)을 처리한다.
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:, service:jdbi3

## service:resources/services/mlmodel
ML 모델 서비스(MlModelService)를 조회·생성·수정·삭제하는 REST API. MlModelServiceResource 가 연결 테스트 결과와 팔로워를 다루고 MlModelServiceMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/pipeline
파이프라인 서비스(PipelineService)를 관리하는 REST API. PipelineServiceResource 가 목록, 버전, 팔로워, 연결 테스트 결과를 처리하고 PipelineServiceMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/searchIndexes
검색 인덱스 서비스(SearchService)를 관리하는 REST API. SearchServiceResource 가 목록, 버전, 팔로워, 연결 테스트 결과를 처리하고 SearchServiceMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services, schema:type, service:jdbi3

## service:resources/services/security
보안 서비스(SecurityService)를 관리하는 REST API. SecurityServiceResource 가 서비스 유형을 추출하고 nullifyConnection 으로 연결 정보를 가리며 SecurityServiceMapper 가 엔티티로 바꾼다.
- 파일 2개
- 이어진 모듈: schema:type, schema:entity/services, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/storage
스토리지 서비스(StorageService)를 관리하는 REST API. StorageServiceResource 가 목록, 버전, 팔로워, 연결 테스트 결과를 처리하고 StorageServiceMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils
