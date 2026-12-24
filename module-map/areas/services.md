# 영역: services

Service entities and their connection schemas.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, Metric, ContextMemory 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡는다.
- 이 영역의 파일 20개 (폴더 전체 224개): APIServiceRepository.java, AssetEditService.java, AssetTagLabelService.java, DashboardServiceRepository.java, DataAssetServiceDAOs.java, DatabaseServiceRepository.java, DriveServiceRepository.java, LLMServiceRepository.java, McpServiceRepository.java, MessagingServiceRepository.java, MetadataServiceRepository.java, MlModelServiceRepository.java, PipelineServiceRepository.java, SearchServiceRepository.java, SecurityServiceRepository.java, ServiceEntityRepository.java, ServiceHealthProvider.java, ServicesOverviewRepository.java, ServicesOverviewRequest.java, StorageServiceRepository.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:entity/services, schema:type, service:, service:util

## service:resources/services
서비스 리소스 공통 기반. ServiceEntityResource 가 연결 설정의 복호화와 마스킹 해제를 맡고 ServicesOverviewResource 가 서비스 유형 전반의 개요를 조회한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceEntityResource.java); 새 이름: getEntitySpecificOperations, filterPipelines, decryptServiceForList, snapshotRedaction, create, patchInternal, mayRetargetConnection, patchMayChangeConnection, requireSecretsReenteredOnRetarget, delete, deleteByName, restoreEntity 외 4개
- 이어진 모듈: schema:type, service:jdbi3, service:security, service:security/policyevaluator

## service:resources/services/apiservices
API 서비스 REST API. APIServiceResource 가 API 서비스의 목록·조회·생성·수정·삭제와 테스트 연결 결과 추가를 처리하고 APIServiceMapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(APIServiceMapper.java, APIServiceResource.java); 이름은 그대로
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services, schema:type, service:jdbi3

## service:resources/services/connections
TestConnectionDefinitionResource 가 연결 테스트 정의 REST API 를 제공한다. 정의를 초기 적재(initialize)하고 목록과 이름·ID 단건 조회를 맡는다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:resources, service:limits

## service:resources/services/dashboard
대시보드 서비스 REST API. DashboardServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 Mapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DashboardServiceMapper.java, DashboardServiceResource.java); 이름은 그대로
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, service:resources

## service:resources/services/database
데이터베이스 서비스 REST API. DatabaseServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 Mapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DatabaseServiceMapper.java, DatabaseServiceResource.java); 이름은 그대로
- 이어진 모듈: schema:type, schema:entity/services, service:jdbi3, service:resources

## service:resources/services/drive
드라이브 서비스 REST API. DriveServiceResource 가 서비스의 목록·조회·생성·수정·복원·버전 조회와 테스트 연결 결과 추가를 처리하고 Mapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DriveServiceMapper.java, DriveServiceResource.java); 이름은 그대로
- 이어진 모듈: schema:type, schema:entity/services, service:jdbi3, service:resources

## service:resources/services/ingestionpipelines
수집 파이프라인(IngestionPipeline) REST API. IngestionPipelineResource 가 생성, 조회, 배포, 실행을 맡고 IngestionPipelineSecrets, IngestionPipelineTriggers, ProgressSseManager 로 비밀값, 실행 권한, 진행률 SSE 를 처리한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionPipelineResource.java); 새 이름: lookupCheckpoints, putCheckpoint
- 이어진 모듈: service:security/policyevaluator, schema:entity/services/ingestionPipelines, service:security, service:

## service:resources/services/ingestionpipelines/run
엔티티 단위 파이프라인 실행. EntityPipelineRunner 가 엔티티를 소유한 파이프라인을 찾아 테이블 필터나 테스트 케이스 이름으로 소스 설정을 좁혀 실행한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 8개 바뀜(EntityPipelineRunner.java, MetadataScoper.java, RunnablePipelineResolver.java, SourceConfigScoper.java, TableFilterScoper.java, TablePipelineResolver.java 외 2개); 이름은 그대로
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema, schema:entity/services/ingestionPipelines, schema:type, service:

## service:resources/services/llm
LLM 서비스 REST API. LLMServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 LLMServiceMapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(LLMServiceMapper.java, LLMServiceResource.java); 이름은 그대로
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, service:resources

## service:resources/services/mcp
MCP 서비스 REST API. McpServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 McpServiceMapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(McpServiceMapper.java, McpServiceResource.java); 이름은 그대로
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, service:resources

## service:resources/services/messaging
메시징 서비스 REST API. MessagingServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 Mapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MessagingServiceMapper.java, MessagingServiceResource.java); 이름은 그대로
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, service:resources

## service:resources/services/metadata
메타데이터 서비스 REST API. MetadataServiceResource 가 서비스의 목록·조회·생성·수정·팔로워와 기본 서비스 등록(registerMetadataServices)을 처리한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MetadataServiceMapper.java, MetadataServiceResource.java); 없어진 이름: getElasticSearchConnectionSink
- 이어진 모듈: schema:entity/services, schema:type, service:, service:jdbi3

## service:resources/services/mlmodel
ML 모델 서비스(MlModelService)를 조회·생성·수정·삭제하는 REST API. MlModelServiceResource 가 연결 테스트 결과와 팔로워를 다루고 MlModelServiceMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MlModelServiceMapper.java, MlModelServiceResource.java); 이름은 그대로
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, service:resources

## service:resources/services/pipeline
파이프라인 서비스(PipelineService)를 관리하는 REST API. PipelineServiceResource 가 목록, 버전, 팔로워, 연결 테스트 결과를 처리하고 PipelineServiceMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(PipelineServiceMapper.java, PipelineServiceResource.java); 이름은 그대로
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, service:resources

## service:resources/services/searchIndexes
검색 인덱스 서비스(SearchService)를 관리하는 REST API. SearchServiceResource 가 목록, 버전, 팔로워, 연결 테스트 결과를 처리하고 SearchServiceMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(SearchServiceMapper.java, SearchServiceResource.java); 이름은 그대로
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services, schema:type, service:jdbi3

## service:resources/services/security
보안 서비스(SecurityService)를 관리하는 REST API. SecurityServiceResource 가 서비스 유형을 추출하고 nullifyConnection 으로 연결 정보를 가리며 SecurityServiceMapper 가 엔티티로 바꾼다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(SecurityServiceMapper.java, SecurityServiceResource.java); 이름은 그대로
- 이어진 모듈: schema:type, schema:entity/services, service:jdbi3, service:resources

## service:resources/services/storage
스토리지 서비스(StorageService)를 관리하는 REST API. StorageServiceResource 가 목록, 버전, 팔로워, 연결 테스트 결과를 처리하고 StorageServiceMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(StorageServiceMapper.java, StorageServiceResource.java); 이름은 그대로
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, service:resources
