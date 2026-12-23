# 영역: ingestion-pipelines

Ingestion pipelines, pipeline service clients, test connections, automations, ingestion logs.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:clients/llm
openmetadata.yaml 에서 읽은 LLM 설정을 보관하는 LlmConfigHolder. 다른 기능이 get 과 isEnabled 로 LLM 사용 여부와 설정을 확인한다.
- 파일 1개
- 이어진 모듈: service:, service:jdbi3, service:search, schema:configuration

## service:clients/pipeline
수집 파이프라인 서비스 클라이언트 공통부. PipelineServiceClientFactory 가 클라이언트를 만들고 MeteredPipelineServiceClient 가 호출에 메트릭을 붙인다.
- 파일 3개
- 이어진 모듈: service:resources/apps, service:resources/system, openmetadata-spec/src/main/java/org/openmetadata/sdk, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

## service:clients/pipeline/airflow
Airflow REST API 로 수집 파이프라인을 배포, 실행, 삭제, 토글하고 로그와 상태를 가져오는 AirflowRESTClient. SSL 설정과 API 버전 감지도 한다.
- 파일 1개
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:exception, service:util, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:clients/pipeline/config
수집 워크플로 설정을 만든다. WorkflowConfigBuilder 가 source, sink, workflowConfig 를 조립하고 YAMLUtils 가 이를 YAML 문자열로 바꾼다.
- 파일 2개
- 이어진 모듈: service:clients/pipeline/config/types, schema:metadataIngestion, service:clients/pipeline/k8s, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:clients/pipeline/config/types
파이프라인 종류별 워크플로 설정 빌더. Metadata, Lineage, Usage, Profiler, DBT, TestSuite, AutoClassification, Application 용 buildOMWorkflowConfig 가 있다.
- 파일 11개
- 이어진 모듈: service:clients/pipeline/config, schema:metadataIngestion, schema:entity/services/ingestionPipelines, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:clients/pipeline/k8s
Kubernetes 에서 수집 파이프라인을 Job, CronJob, OMJob 으로 배포하고 실행하는 K8sPipelineClient. 설정 파싱, 로그 조회, 리소스 모델도 있다.
- 파일 7개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, schema:entity/services/ingestionPipelines, common/src/main/java/org/openmetadata/common/utils, service:clients/pipeline/config

## service:clients/pipeline/noop
수집 파이프라인 서비스를 쓰지 않을 때 쓰는 NoopClient. 배포, 실행, 삭제 등 클라이언트 메서드를 아무 동작 없이 구현한다.
- 파일 1개
- 이어진 모듈: schema:entity/services/ingestionPipelines, openmetadata-spec/src/main/java/org/openmetadata/schema, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 7개 (폴더 전체 142개): IngestionPipelineRepository.java, IngestionPipelineStatusParser.java, TestConnectionDefinitionRepository.java, WorkflowDefinitionRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, WorkflowRepository.java
- 이어진 모듈: service:governance/workflows, schema:type, service:util, service:

## service:logstorage
파이프라인 실행 로그를 저장하고 읽는 LogStorageInterface 구현 모듈. S3LogStorage 는 S3 에, DefaultLogStorage 는 PipelineServiceClient 에 위임하며 LogStorageFactory 가 설정으로 고른다.
- 파일 3개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/service/logstorage, service:jdbi3, service:monitoring, openmetadata-spec/src/main/java/org/openmetadata/sdk

## service:logstorage/stream
수집 파이프라인 실행 로그를 Server-Sent Events 로 실시간 전달하는 모듈. IngestionLogStreamManager 가 요청을 받고 IngestionLogTailer 가 로그를 읽어 LogStreamSubscriber 에 나눠 보낸다.
- 파일 9개
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:resources/services/ingestionpipelines, openmetadata-spec/src/main/java/org/openmetadata/sdk, common/src/main/java/org/openmetadata/common/utils

## service:monitoring
Micrometer/Prometheus 기반 모니터링 모듈. 요청 지연 시간 RequestLatencyContext, JDBI 쿼리 지표 JdbiMetricsPlugin, Jetty 지표, 수집 진행 상황 IngestionProgressTracker, 사용자 지표 서블릿이 있다.
- 이 영역의 파일 2개 (폴더 전체 17개): IngestionProgressTracker.java, ServiceProgressStreamer.java
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:jdbi3, service:resources/services/ingestionpipelines, common/src/main/java/org/openmetadata/common/utils

## service:resources/automations
자동화 워크플로 REST API. WorkflowResource 가 Workflow 엔티티의 목록·생성·수정·삭제와 runAutomationsWorkflow 실행을 처리하고 WorkflowMapper 가 변환한다.
- 파일 2개
- 이어진 모듈: service:jdbi3, service:security, openmetadata-spec/src/main/java/org/openmetadata/schema, schema:entity/automations

## service:resources/services/connections
TestConnectionDefinitionResource 가 연결 테스트 정의 REST API 를 제공한다. 정의를 초기 적재(initialize)하고 목록과 이름·ID 단건 조회를 맡는다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:resources, service:limits

## service:resources/services/ingestionpipelines
수집 파이프라인 REST API. IngestionPipelineResource 가 파이프라인 생성·목록·실행 상태를 처리하고 AgentTypeResolver 가 agentType 필터를 pipelineType 으로 바꾼다.
- 파일 5개
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:jdbi3, service:util, service:monitoring

## service:util
서버 공통 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, JsonPatchUtils, DescriptionSanitizer, 고아 데이터 정리, CSV 가져오기·내보내기 메시지 모델을 담는다.
- 이 영역의 파일 5개 (폴더 전체 85개): IngestionPipelineBuilder.java, OpenMetadataConnectionBuilder.java, OrphanIngestionPipelineCleanup.java, PipelineStatusUtils.java, QueryRunnerMessage.java
- 이어진 모듈: service:jdbi3, schema:entity/services/ingestionPipelines, service:, service:secrets

## openmetadata-spec/src/main/java/org/openmetadata/sdk
파이프라인 서비스(Airflow 등)에 파이프라인 배포, 실행, 로그 조회, 중단을 요청하는 클라이언트 인터페이스 PipelineServiceClientInterface.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:resources/apps, service:clients/pipeline, service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline

## openmetadata-spec/src/main/java/org/openmetadata/sdk/exception
SDK 예외 클래스 모음. WebServiceException을 바탕으로 검색, CSV 내보내기, 파이프라인 서비스, 사용자 생성, 엔티티 업데이트 등 영역별 오류를 정의한다.
- 파일 14개
- 이어진 모듈: service:exception, service:search/elasticsearch, service:search/opensearch, service:jdbi3
