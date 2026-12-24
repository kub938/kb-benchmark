# 영역: ingestion-pipelines

Ingestion pipelines, pipeline service clients, test connections, automations, ingestion logs.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:clients/llm
openmetadata.yaml 에서 읽은 LLM 설정을 보관하는 LlmConfigHolder. 다른 기능이 get 과 isEnabled 로 LLM 사용 여부와 설정을 확인한다.
- 파일 1개
- 이어진 모듈: service:, service:context/center, service:jdbi3, service:search

## service:clients/pipeline
수집 파이프라인 서비스 클라이언트 공통부. PipelineServiceClientFactory 가 클라이언트를 만들고 MeteredPipelineServiceClient 가 호출에 메트릭을 붙인다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MeteredPipelineServiceClient.java); 새 이름: runPipelineWithOptions, pinsCredentialsAtDeployTime, addressesPipelinesByName
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/sdk, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, service:jdbi3, service:resources/apps

## service:clients/pipeline/airflow
Airflow REST API 로 수집 파이프라인을 배포, 실행, 삭제, 토글하고 로그와 상태를 가져오는 AirflowRESTClient. SSL 설정과 API 버전 감지도 한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AirflowRESTClient.java); 새 이름: client, pinsCredentialsAtDeployTime, addressesPipelinesByName, runPipelineWithOptions, triggerFailure, triggerFailureStatus, upstreamStatus, buildRunConf, readHealthResponse, versionedStatus, connectionFailureMessage, wasRunning
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/sdk, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, schema:entity/services/ingestionPipelines, service:exception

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
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(K8sJobUtils.java, K8sPipelineClient.java, K8sPipelineClientConfig.java, OMJob.java); 새 이름: addressesPipelinesByName, apiFailureStatus, isStandingApiError, readPodLogsWithContainerFallback, fetchPodMetadataRaw, nullIfEmpty, buildAutomationLabels, podAnnotations, deleteOMJobsForPipeline, customObjectNames, deleteOMJobIfExists, parsePodList; 없어진 이름: selectLatestPod, selectContainerName, OMJobStatus, createDefault
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:clients/pipeline/noop
수집 파이프라인 서비스를 쓰지 않을 때 쓰는 NoopClient. 배포, 실행, 삭제 등 클라이언트 메서드를 아무 동작 없이 구현한다.
- 파일 1개
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, Metric, ContextMemory 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡는다.
- 이 영역의 파일 8개 (폴더 전체 224개): IngestionPipelineRepository.java, IngestionPipelineStatusParser.java, TestConnectionDefinitionRepository.java, WorkflowDefinitionRepository.java, WorkflowDocStoreDAOs.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, WorkflowRepository.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:governance/workflows, service:util, schema:type, service:secrets

## service:logstorage
파이프라인 로그 저장소. LogStorageFactory 가 구현을 고르고, DefaultLogStorage 는 파이프라인 서비스 클라이언트로, S3LogStorage 는 S3 에 로그를 저장하고 S3LogWindowReader 가 구간을 읽는다.
- 파일 4개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/service/logstorage, service:jdbi3, service:monitoring, openmetadata-spec/src/main/java/org/openmetadata/sdk

## service:logstorage/stream
수집 파이프라인 실행 로그를 Server-Sent Events 로 실시간 전달하는 모듈. IngestionLogStreamManager 가 요청을 받고 IngestionLogTailer 가 로그를 읽어 LogStreamSubscriber 에 나눠 보낸다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(IngestionLogStreamFactory.java, IngestionLogStreamManager.java, IngestionLogTailer.java, LogTailSource.java); 새 이름: isRunGoing, hasNoFinishedRow, attachFromReplay, firstAvailableOffset, replayWindow, deliverChunk, WindowStart, Viewer; 없어진 이름: isStorageRunKey, streamableLogsEnabled, broadcast
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:resources/services/ingestionpipelines, openmetadata-spec/src/main/java/org/openmetadata/sdk, common/src/main/java/org/openmetadata/common/utils

## service:monitoring
Micrometer 기반 메트릭과 모니터링. MicrometerBundle, JdbiMetricsPlugin, Jetty 메트릭, RequestLatencyContext 요청 지연 측정, IngestionProgressTracker, 서비스 상태 점검 Job을 제공한다.
- 이 영역의 파일 2개 (폴더 전체 20개): IngestionProgressTracker.java, ServiceProgressStreamer.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(IngestionProgressTracker.java, JettyMetrics.java, JettyMetricsIntegration.java, MetricsRequestFilter.java, MicrometerBundle.java, OntologyMetrics.java 외 3개); 새 이름: ServiceProgressSnapshot, threadUtilizationRatio, bindJettyMetrics, registerLegacyGauges, registerRequestCounters, registerResponseCounters, registerTrafficCounters, registerIntCounter, registerResponseCounter, registerTimeGauge, registerProcessCpuSeconds, recordCompaction 외 5개; 없어진 이름: recordInferenceRun
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:resources/services/ingestionpipelines, service:jdbi3, common/src/main/java/org/openmetadata/common/utils

## service:resources/automations
자동화 워크플로 REST API. WorkflowResource 가 Workflow 엔티티의 목록·생성·수정·삭제와 runAutomationsWorkflow 실행을 처리하고 WorkflowMapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorkflowResource.java); 새 이름: typedRequest, authorizeTestConnectionTrigger, authorizeReverseIngestionTrigger, isResolvableService, authorizeQueryRunnerTrigger, requireReadable, deleteOwnQueryRun, requireReadableStored, requireReadableIfStored, isReadable, retainReadableHistory, isRequester 외 8개
- 이어진 모듈: service:security, schema:entity/automations, service:jdbi3, service:security/policyevaluator

## service:resources/services/connections
TestConnectionDefinitionResource 가 연결 테스트 정의 REST API 를 제공한다. 정의를 초기 적재(initialize)하고 목록과 이름·ID 단건 조회를 맡는다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:resources, service:limits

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

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 이 영역의 파일 5개 (폴더 전체 104개): IngestionPipelineBuilder.java, OpenMetadataConnectionBuilder.java, OrphanIngestionPipelineCleanup.java, PipelineStatusUtils.java, QueryRunnerMessage.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:jdbi3, service:, service:secrets, schema:entity/services/ingestionPipelines

## openmetadata-spec/src/main/java/org/openmetadata/sdk
파이프라인 서비스(Airflow 등) 호출 규약. PipelineServiceClientInterface가 파이프라인 실행·로그·중단을 정의하고 RunOptions가 1회 실행 옵션을 담는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PipelineServiceClientInterface.java); 새 이름: addressesPipelinesByName
- 이어진 모듈: service:jdbi3, service:clients/pipeline, service:resources/apps, schema:entity/services/ingestionPipelines

## openmetadata-spec/src/main/java/org/openmetadata/sdk/exception
SDK 예외 클래스 모음. WebServiceException을 바탕으로 검색, CSV 내보내기, 파이프라인 서비스, 사용자 생성, 엔티티 업데이트 등 영역별 오류를 정의한다.
- 파일 14개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(SearchException.java, SearchIndexNotFoundException.java, WebServiceException.java); 새 이름: withStatus, withStatus
- 이어진 모듈: service:exception, service:search, service:jdbi3, service:clients/pipeline
