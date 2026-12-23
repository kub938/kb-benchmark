# 영역: apps-jobs

Applications, the app scheduler and marketplace, background jobs.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:apps
서버 내장 애플리케이션의 공통 기반. AbstractNativeApplication 이 설치·예약·실행을 맡고 ApplicationHandler, ApplicationContext 가 앱 등록과 설정 암복호화를 관리한다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AbstractNativeApplication.java, ApplicationHandler.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:, schema:entity/applications, service:apps/scheduler

## service:apps/bundles/autoPilot
AutoPilotApp. 서비스 설치 시 자동 수집용 워크플로를 만들고 삭제하거나 일시중지·재개하는 앱.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:governance/workflows, service:exception, schema:type

## service:apps/bundles/cache
CacheWarmupApp. 대량 SQL과 Redis 파이프라인 쓰기로 엔티티 번들과 관계 캐시를 미리 채우는 앱.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CacheWarmupApp.java); 이름은 그대로
- 이어진 모듈: service:cache, service:jdbi3, service:apps/scheduler, schema:entity/applications

## service:apps/bundles/dataContracts
DataContractValidationApp. 기존 데이터 계약과 데이터 제품 계약을 주기적으로 검증하고 실패를 통계에 기록한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataContractValidationApp.java); 새 이름: validateWithInheritance
- 이어진 모듈: service:jdbi3, schema:system, schema:type, service:util

## service:apps/bundles/dataRetention
데이터 보존(DataRetention) 앱. DataRetention 이 오래된 변경 이벤트, 워크플로 실행 기록, 활동 스레드, 고아 관계를 지우고 BatchDrain 이 배치 삭제를 반복한다.
- 파일 6개
- 이어진 모듈: service:jdbi3, service:util, common/src/main/java/org/openmetadata/common/utils, schema:entity/applications/configuration/internal

## service:apps/bundles/insights
Data Insights 앱. DataInsightsApp 이 데이터 자산 데이터 스트림을 만들고 인사이트를 계산하며, DataInsightsReportApp 이 KPI 와 자산 현황 리포트를 팀과 관리자에게 보낸다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataInsightsApp.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:apps/scheduler, service:search, service:exception

## service:apps/bundles/insights/processors
CreateReportDataProcessor. 데이터 인사이트 리포트 데이터를 생성하는 처리 단계로 통계를 갱신한다.
- 파일 1개
- 이어진 모듈: schema:system, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/webAnalytics, service:exception

## service:apps/bundles/insights/search
데이터 인사이트 검색 설정. DataInsightsSearchInterface 가 인덱스 매핑과 템플릿을 읽어 만들고 EntityIndexMap, IndexTemplate 이 구성을 담는다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(DataInsightsSearchConfiguration.java, DataInsightsSearchInterface.java, EntityIndexMap.java, IndexTemplate.java); 새 이름: MappingFields, prepareDataAssetTemplates, updateDataAssetsDataStream, isMappingConflict, forDataStream; 없어진 이름: getIndexTemplateWithClusterAlias
- 이어진 모듈: service:apps/bundles/insights/search/opensearch, service:apps/bundles/insights/workflows/dataAssets, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:dataInsight/custom

## service:apps/bundles/insights/search/elasticsearch
ElasticSearchDataInsightsClient. Elasticsearch 에 컴포넌트·인덱스 템플릿과 데이터 자산 데이터 스트림을 만들고 삭제한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ElasticSearchDataInsightsClient.java); 새 이름: getResourcePath, putWriteIndexMapping, rolloverDataStream
- 이어진 모듈: service:apps/bundles/insights, service:apps/bundles/insights/search, service:apps/bundles/insights/search/opensearch, openmetadata-spec/src/main/java/org/openmetadata/search

## service:apps/bundles/insights/search/opensearch
OpenSearchDataInsightsClient. OpenSearch 에 컴포넌트·인덱스 템플릿과 데이터 자산 데이터 스트림을 만들고 삭제한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(OpenSearchDataInsightsClient.java); 새 이름: getResourcePath, putWriteIndexMapping, rolloverDataStream
- 이어진 모듈: service:apps/bundles/insights/search, service:apps/bundles/insights, service:apps/bundles/insights/search/elasticsearch, service:search/opensearch

## service:apps/bundles/insights/sinks
ReportDataSink. 처리된 데이터 인사이트 결과를 리포트 데이터 레코드로 변환해 저장한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:system, service:, service:apps/bundles/insights/workflows/costAnalysis

## service:apps/bundles/insights/template
Data Insights 리포트 이메일 템플릿 모델. DataInsightTotalAssetTemplate, DataInsightDescriptionAndOwnerTemplate 이 전체 자산 수와 설명·소유자 지표의 변화율 문구를 담는다.
- 파일 2개
- 이어진 모듈: service:apps/bundles/insights, service:util/email

## service:apps/bundles/insights/utils
TimestampUtils. 하루의 시작·끝 타임스탬프 계산과 날짜 문자열 변환, 일수 더하기·빼기를 제공한다.
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher, service:apps/bundles/insights, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/costAnalysis/processors

## service:apps/bundles/insights/workflows
데이터 인사이트 워크플로 공통 기반. DataInsightsWorkflow 인터페이스와 WorkflowStats 가 전체 건수와 실패, 단계별 통계를 집계한다.
- 파일 2개
- 이어진 모듈: service:apps/bundles/insights, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/dataAssets, service:apps/bundles/insights/workflows/webAnalytics

## service:apps/bundles/insights/workflows/costAnalysis
CostAnalysisWorkflow. 데이터베이스 서비스의 테이블 비용 분석 원본·집계 리포트 데이터를 만들고 기존 날짜의 기록을 삭제한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CostAnalysisWorkflow.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/insights/workflows/costAnalysis/processors, service:jdbi3, service:apps/bundles/insights, service:apps/bundles/insights/workflows

## service:apps/bundles/insights/workflows/costAnalysis/processors
비용 분석 처리기. DatabaseServiceTablesProcessor 가 테이블을 읽고 RawCostAnalysis 와 AggregatedCostAnalysis 처리기·집계기가 리포트 데이터를 만든다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DatabaseServiceTablesProcessor.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/insights/workflows/costAnalysis, schema:system, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:exception

## service:apps/bundles/insights/workflows/dataAssets
데이터 인사이트의 데이터 자산 워크플로. DataAssetsWorkflow 가 엔티티 버전별 스냅샷을 만들어 색인하고 DataInsightsExtensions 로 실행 단위 확장을 적용한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DataAssetsWorkflow.java, DataInsightsExtension.java, DataInsightsExtensions.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors, service:workflows/interfaces, service:, service:jdbi3

## service:apps/bundles/insights/workflows/dataAssets/processors
데이터 자산 처리기. DataInsightsEntityEnricherProcessor 가 엔티티를 보강하고 ElasticSearch·OpenSearch 처리기가 벌크 색인 작업을 만든다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataInsightsEntityEnricherProcessor.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps, service:apps/bundles/insights/workflows/dataAssets/processors/enricher, schema:system, service:apps/bundles/insights/workflows/dataAssets

## service:apps/bundles/insights/workflows/dataAssets/processors/enricher
데이터 인사이트 스냅샷 보강 파이프라인. EnrichmentPipeline 이 단계를 실행하고 VersionResolver, SnapshotMaterializer 가 버전 이력을 일별 스냅샷으로 펼친다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(EnrichmentTarget.java, VersionResolver.java, VersionedWindow.java); 새 이름: appendCreationWindow
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps, service:apps/bundles/insights/workflows/dataAssets/processors, openmetadata-spec/src/main/java/org/openmetadata/schema, schema:type

## service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps
데이터 인사이트 스냅샷의 보강 단계 구현. 설명 통계, 소유자 이름과 팀, 태그·티어 출처, 커스텀 속성, 엔티티 상태 같은 필드를 스냅샷에 채운다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DescriptionStatsStep.java, EntityStatusStep.java, TierStep.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher, service:apps/bundles/insights/workflows/dataAssets/processors, openmetadata-spec/src/main/java/org/openmetadata/schema, service:search

## service:apps/bundles/insights/workflows/webAnalytics
WebAnalyticsWorkflow. 웹 분석 이벤트를 읽어 엔티티 조회와 사용자 활동 리포트 데이터로 만들고 오래된 이벤트를 정리한다.
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/webAnalytics/processors, schema:analytics, service:apps/bundles/insights, service:apps/bundles/insights/workflows

## service:apps/bundles/insights/workflows/webAnalytics/processors
웹 분석 처리기. WebAnalyticsEntityViewProcessor 는 URL 별 엔티티 조회를, 사용자 활동 Processor 와 Aggregator 는 사용자별 활동을 집계한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(WebAnalyticsEntityViewProcessor.java, WebAnalyticsUserActivityAggregator.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/insights/workflows/webAnalytics, schema:system, service:exception, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:apps/bundles/insights/workflows/webAnalytics/sources
PaginatedWebAnalyticEventDataSource. 웹 분석 이벤트를 커서와 keyset 방식으로 페이지 단위로 읽는 소스.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PaginatedWebAnalyticEventDataSource.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, schema:analytics, schema:system, service:

## service:apps/bundles/mcp
MCP 애플리케이션. McpApplication 과 McpAppConstants 가 apps_extension_time_series 에 기록하는 MCP 앱 이름을 정의한다.
- 파일 2개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp, openmetadata-mcp/src/main/java/org/openmetadata/mcp/usage, service:apps, service:jdbi3

## service:apps/bundles/rdf
RDF 색인 앱. RdfIndexApp 이 엔티티를 RDF 저장소에 전체 재색인하고 RdfReindexer, RdfBatchProcessor 가 배치 쓰기를, RdfInferenceApp 이 추론 구체화를 맡는다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(RdfBatchProcessor.java, RdfIndexApp.java, RdfInferenceApp.java, RdfReindexer.java); 새 이름: retainLiveEnds, toEnd, fromEnd, retainLiveTargetTerms, skipRun, liveRows; 없어진 이름: isExcludedRelationshipEndpoint, hasAnyFailure
- 이어진 모듈: service:jdbi3, service:rdf, schema:system, schema:entity/applications

## service:apps/bundles/rdf/sink
RDF 재색인용 단일 쓰기 싱크. RdfBulkSink 가 번역된 배치를 큐에 모아 하나의 쓰기 스레드로 RDF 저장소에 반영한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RdfBulkSink.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/rdf, service:rdf, service:rdf/storage, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:apps/bundles/searchIndex
검색 인덱스 재색인(SearchIndexApp) 앱. ReindexingOrchestrator, ElasticSearchBulkSink·OpenSearchBulkSink, 벌크 재시도와 서킷브레이커, 분산 재색인 통계와 진행 알림을 맡는다.
- 파일 41개
- 이어진 모듈: service:apps/bundles/searchIndex/distributed, service:search, schema:system, service:apps/bundles/searchIndex/listeners

## service:apps/bundles/searchIndex/distributed
분산 검색 재색인. DistributedSearchIndexCoordinator 가 파티션과 락을 관리하고 Executor, PartitionWorker, JobRecoveryManager 가 처리와 복구를 맡는다.
- 파일 18개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(DistributedJobParticipant.java, DistributedSearchIndexCoordinator.java, DistributedSearchIndexExecutor.java, JobRecoveryManager.java, PartitionWorker.java); 새 이름: startJobIfReady, endJobStoppedBeforeStart, finalResult, markStopped
- 이어진 모듈: service:apps/bundles/searchIndex, service:jdbi3, service:, service:search

## service:apps/bundles/searchIndex/listeners
재색인 진행 리스너. LoggingProgressListener 는 로그로, QuartzProgressListener 는 Quartz 작업 상태로, SlackProgressListener 는 Slack 으로 알린다.
- 파일 3개
- 이어진 모듈: service:apps/bundles/searchIndex, schema:system, schema:entity/applications, service:apps/bundles/searchIndex/distributed

## service:apps/bundles/searchIndex/promotion
검색 인덱스 재색인 시 엔티티별 레코드 성공 비율을 계산해, 임시 인덱스를 승격할지 판단한다. RatioPromotionPolicy 와 EntityPromotionContext 를 쓴다.
- 파일 3개
- 이어진 모듈: service:apps/bundles/searchIndex

## service:apps/bundles/searchIndex/stats
검색 인덱싱 작업의 읽기, 처리, 싱크, 벡터 단계별 성공과 실패 건수를 센다. EntityStatsTracker, StageStatsTracker, JobStatsManager 가 작업 통계를 모은다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(JobStatsManager.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:apps/bundles/searchIndex, service:apps/bundles/searchIndex/distributed

## service:apps/logging
내부 앱 실행 로그를 실행별 파일로 남기는 Logback appender. AppRunLogAppender 가 로그를 잡아 RunLogBuffer 에 쌓고 파일에 쓰며 오래된 로그를 지운다.
- 파일 2개
- 이어진 모듈: service:apps/scheduler

## service:apps/scheduler
앱 스케줄러. AppScheduler 가 Quartz 로 앱을 등록·실행하고 AppTriggerRetry 가 실행 재시도를, OmAppJobListener 가 실행 상태 기록을 맡는다.
- 파일 5개
- 이어진 모듈: service:apps, service:jdbi3, schema:entity/applications, service:apps/bundles/insights

## service:jdbi3
jdbi3 저장소 계층. EntityRepository 와 테이블·대시보드·용어집·태그·KPI 등 엔티티별 Repository, CollectionDAO, ListFilter 가 DB 저장과 조회, 필드 채우기를 맡는다.
- 이 영역의 파일 2개 (폴더 전체 201개): AppMarketPlaceRepository.java, AppRepository.java
- 이어진 모듈: service:util, service:resources/apps, schema:type, service:apps

## service:jobs
백그라운드 작업 실행기. GenericBackgroundWorker 가 background_jobs 를 가져와 JobHandler 로 실행하고 BackgroundJobCleanupScheduler 가 오래된 작업을 정리한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(BackgroundJobCleanupScheduler.java, GenericBackgroundWorker.java, JobDAO.java); 새 이름: requeueStaleMemoryJobs, isMemoryJob, enqueuePageMemoryJob, enqueueFileMemoryJob, countInFlightMemoryGlossaryJobs, enqueueMemoryGlossaryDerivationJob, enqueueMemoryGlossaryDerivationBatch; 없어진 이름: runCleanupSafely
- 이어진 모듈: service:, service:context/center, schema:jobs, service:csv

## service:resources/apps
애플리케이션 관리 REST API. AppResource 가 앱 설치·실행 이력·스케줄과 런타임 비밀값 제거를 맡고, AppMarketPlaceResource 가 마켓플레이스 앱 정의를 다룬다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppResource.java); 새 이름: touchesScheduleOrConfig, overridesConfiguredValue, authorizeAppOperation
- 이어진 모듈: service:jdbi3, service:util, schema:entity/applications, schema:type

## service:util
서버 공용 유틸. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, DescriptionSanitizer, ChildFieldResolver, FlowableCleanup, OutboundUrlPolicy, ODCSConverter 등이 있다.
- 이 영역의 파일 1개 (폴더 전체 93개): AppMarketPlaceUtil.java
- 이어진 모듈: service:jdbi3, service:resources/apps, schema:entity/applications/marketplace, schema:type
