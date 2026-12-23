# 영역: apps-jobs

Applications, the app scheduler and marketplace, background jobs.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:apps
서버 내장 애플리케이션의 공통 기반. AbstractNativeApplication 이 설치·예약·실행을 맡고 ApplicationHandler, ApplicationContext 가 앱 등록과 설정 암복호화를 관리한다.
- 파일 9개
- 이어진 모듈: service:jdbi3, service:, schema:entity/applications, service:apps/scheduler

## service:apps/bundles/autoPilot
AutoPilotApp. 서비스 설치 시 자동 수집용 워크플로를 만들고 삭제하거나 일시중지·재개하는 앱.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:governance/workflows, service:exception, schema:type

## service:apps/bundles/cache
CacheWarmupApp. 대량 SQL과 Redis 파이프라인 쓰기로 엔티티 번들과 관계 캐시를 미리 채우는 앱.
- 파일 1개
- 이어진 모듈: service:cache, service:jdbi3, service:apps/scheduler, schema:entity/applications

## service:apps/bundles/changeEvent
변경 이벤트 알림 소비 기반. AbstractEventConsumer 가 이벤트를 읽어 Destination 별로 전달하고 실패와 재시도를 처리하며 AlertFactory 가 Alert 를 만든다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AbstractEventConsumer.java); 새 이름: deadLetterEvent, persistTick, recordDelivery, recordFailure
- 이어진 모듈: schema:events, service:events/errors, service:resources/events/subscription, service:util

## service:apps/bundles/changeEvent/email
이메일 알림 전송. EmailPublisher 가 변경 이벤트와 테스트 메시지를 EmailMessage 로 만들어 발송한다.
- 파일 2개
- 이어진 모듈: schema:events, service:apps/bundles/changeEvent, service:notifications/recipients/context, service:util/email

## service:apps/bundles/changeEvent/feed
ActivityStreamPublisher. 변경 이벤트를 activity_stream 테이블에 기록하고 활동 이벤트를 브로드캐스트한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ActivityStreamPublisher.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/changeEvent, schema:type, service:, service:events/errors

## service:apps/bundles/changeEvent/gchat
Google Chat 알림. GChatPublisher 가 GChatMessage 카드(Header, Section, Widget)를 만들어 전송한다.
- 파일 2개
- 이어진 모듈: service:formatter/decorators, service:apps/bundles/changeEvent, service:notifications/recipients/context, service:

## service:apps/bundles/changeEvent/generic
GenericPublisher. 일반 웹훅 대상에 변경 이벤트를 JSON 으로 보내고 OAuth2 토큰을 사용하거나 무효화한다.
- 파일 1개
- 이어진 모듈: service:apps/bundles/changeEvent, service:notifications/recipients/context, service:util, service:util/branding

## service:apps/bundles/changeEvent/msteams
Microsoft Teams 알림. MSTeamsPublisher 가 TeamsMessage 어댑티브 카드(ColumnSet, FactSet, Table 등)를 만들어 전송한다.
- 파일 2개
- 이어진 모듈: service:formatter/decorators, service:apps/bundles/changeEvent, service:notifications/channels, service:notifications/channels/teams

## service:apps/bundles/changeEvent/slack
Slack 알림. SlackEventPublisher 가 SlackMessage 와 SlackAttachment, Field 로 변경 이벤트 메시지를 만들어 전송한다.
- 파일 4개
- 이어진 모듈: service:formatter/decorators, service:apps/bundles/changeEvent, service:notifications/channels, service:notifications/channels/slack

## service:apps/bundles/dataContracts
DataContractValidationApp. 기존 데이터 계약과 데이터 제품 계약을 주기적으로 검증하고 실패를 통계에 기록한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:system, service:util, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:apps/bundles/dataRetention
데이터 보존 앱. DataRetention 이 오래된 변경 이벤트, 활동 스레드, 고아 테스트 케이스 등을 정리하고 DataRetentionExtension 으로 추가 정리 단계를 받는다.
- 파일 5개
- 이어진 모듈: service:jdbi3, service:util, schema:entity/applications/configuration/internal, common/src/main/java/org/openmetadata/common/utils

## service:apps/bundles/insights
데이터 인사이트 앱. DataInsightsApp 이 데이터 스트림과 백필 워크플로를 실행하고, DataInsightsReportApp 이 KPI 결과와 소유권·설명·티어 리포트를 보낸다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataInsightsApp.java); 새 이름: getDataAssetTypes, isAliasedFromLiveIndex
- 이어진 모듈: service:jdbi3, service:apps/scheduler, service:exception, service:search

## service:apps/bundles/insights/processors
CreateReportDataProcessor. 데이터 인사이트 리포트 데이터를 생성하는 처리 단계로 통계를 갱신한다.
- 파일 1개
- 이어진 모듈: schema:system, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/webAnalytics, service:exception

## service:apps/bundles/insights/search
데이터 인사이트 검색 설정. DataInsightsSearchInterface 가 인덱스 매핑과 템플릿을 읽어 만들고 EntityIndexMap, IndexTemplate 이 구성을 담는다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(DataInsightsSearchConfiguration.java, DataInsightsSearchInterface.java, EntityIndexMap.java, IndexTemplate.java); 새 이름: MappingFields, prepareDataAssetTemplates, updateDataAssetsDataStream, isMappingConflict, forDataStream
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
- 이어진 모듈: service:apps/bundles/insights/workflows/costAnalysis/processors, service:jdbi3, service:apps/bundles/insights, service:apps/bundles/insights/workflows

## service:apps/bundles/insights/workflows/costAnalysis/processors
비용 분석 처리기. DatabaseServiceTablesProcessor 가 테이블을 읽고 RawCostAnalysis 와 AggregatedCostAnalysis 처리기·집계기가 리포트 데이터를 만든다.
- 파일 4개
- 이어진 모듈: service:apps/bundles/insights/workflows/costAnalysis, schema:system, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:exception

## service:apps/bundles/insights/workflows/dataAssets
데이터 인사이트의 데이터 자산 워크플로. DataAssetsWorkflow 가 엔티티 버전별 스냅샷을 만들어 색인하고 DataInsightsExtensions 로 실행 단위 확장을 적용한다.
- 파일 3개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors, service:workflows/interfaces, service:, service:jdbi3

## service:apps/bundles/insights/workflows/dataAssets/processors
데이터 자산 처리기. DataInsightsEntityEnricherProcessor 가 엔티티를 보강하고 ElasticSearch·OpenSearch 처리기가 벌크 색인 작업을 만든다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataInsightsEntityEnricherProcessor.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps, service:apps/bundles/insights/workflows/dataAssets/processors/enricher, schema:system, service:apps/bundles/insights/workflows/dataAssets

## service:apps/bundles/insights/workflows/dataAssets/processors/enricher
데이터 인사이트 스냅샷 보강 파이프라인. EnrichmentPipeline 이 단계를 실행하고 VersionResolver, SnapshotMaterializer 가 버전 이력을 일별 스냅샷으로 펼친다.
- 파일 11개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps, service:apps/bundles/insights/workflows/dataAssets/processors, openmetadata-spec/src/main/java/org/openmetadata/schema, schema:type

## service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps
데이터 인사이트 스냅샷의 보강 단계 구현. 설명 통계, 소유자 이름과 팀, 태그·티어 출처, 커스텀 속성, 엔티티 상태 같은 필드를 스냅샷에 채운다.
- 파일 10개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher, service:apps/bundles/insights/workflows/dataAssets/processors, openmetadata-spec/src/main/java/org/openmetadata/schema, service:search

## service:apps/bundles/insights/workflows/webAnalytics
WebAnalyticsWorkflow. 웹 분석 이벤트를 읽어 엔티티 조회와 사용자 활동 리포트 데이터로 만들고 오래된 이벤트를 정리한다.
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/webAnalytics/processors, schema:analytics, service:apps/bundles/insights, service:apps/bundles/insights/workflows

## service:apps/bundles/insights/workflows/webAnalytics/processors
웹 분석 처리기. WebAnalyticsEntityViewProcessor 는 URL 별 엔티티 조회를, 사용자 활동 Processor 와 Aggregator 는 사용자별 활동을 집계한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WebAnalyticsUserActivityAggregator.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/insights/workflows/webAnalytics, schema:system, service:exception, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:apps/bundles/insights/workflows/webAnalytics/sources
PaginatedWebAnalyticEventDataSource. 웹 분석 이벤트를 커서와 keyset 방식으로 페이지 단위로 읽는 소스.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:analytics, schema:system, service:

## service:apps/bundles/mcp
MCP 애플리케이션. McpApplication 과 McpAppConstants 가 apps_extension_time_series 에 기록하는 MCP 앱 이름을 정의한다.
- 파일 2개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp, openmetadata-mcp/src/main/java/org/openmetadata/mcp/usage, service:apps, service:jdbi3

## service:apps/bundles/rdf
RDF 색인 앱. RdfIndexApp 이 엔티티를 RDF 저장소에 전체 재색인하고 RdfReindexer, RdfBatchProcessor 가 배치 쓰기를, RdfInferenceApp 이 추론 구체화를 맡는다.
- 파일 9개
- 이어진 모듈: service:jdbi3, service:rdf, schema:system, schema:entity/applications

## service:apps/bundles/rdf/sink
RDF 재색인용 단일 쓰기 싱크. RdfBulkSink 가 번역된 배치를 큐에 모아 하나의 쓰기 스레드로 RDF 저장소에 반영한다.
- 파일 1개
- 이어진 모듈: service:apps/bundles/rdf, service:rdf, service:rdf/storage, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:apps/bundles/searchIndex
검색 재색인 앱. SearchIndexApp 과 ReindexingOrchestrator 가 엔티티를 색인하고 ES·OS 벌크 싱크, 서킷 브레이커, 통계, 진행 리스너를 쓴다.
- 파일 35개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(OrphanedIndexCleaner.java, ReindexingOrchestrator.java); 새 이름: detachOrphanedIndexesFromAliases, detachIfOrphaned, isOrphanedIndex, isKnownCanonicalIndex, managedAliases, detachOrphanedIndexesPreFlight
- 이어진 모듈: service:apps/bundles/searchIndex/distributed, service:search, schema:system, service:apps/bundles/searchIndex/listeners

## service:apps/bundles/searchIndex/distributed
분산 검색 재색인. DistributedSearchIndexCoordinator 가 파티션과 락을 관리하고 Executor, PartitionWorker, JobRecoveryManager 가 처리와 복구를 맡는다.
- 파일 18개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DistributedSearchIndexCoordinator.java, JobRecoveryManager.java); 이름은 그대로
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
Quartz 로 앱을 예약하고 실행하는 AppScheduler 와 CustomJobFactory. OmAppJobListener 는 실행 결과를 앱 실행 기록과 상태에 반영한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AppScheduler.java, OmAppJobListener.java); 새 이름: scheduleFor
- 이어진 모듈: service:apps, service:jdbi3, schema:entity/applications, service:apps/bundles/insights

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 2개 (폴더 전체 175개): AppMarketPlaceRepository.java, AppRepository.java
- 이어진 모듈: service:util, service:resources/apps, schema:type, service:apps

## service:jobs
백그라운드 작업 실행기. GenericBackgroundWorker 가 background_jobs 를 가져와 JobHandler 로 실행하고 BackgroundJobCleanupScheduler 가 오래된 작업을 정리한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(BackgroundJobCleanupScheduler.java, GenericBackgroundWorker.java, JobDAO.java); 없어진 이름: runCleanupSafely
- 이어진 모듈: service:, schema:jobs, service:csv, service:jdbi3

## service:resources/apps
애플리케이션 관리 REST API. AppResource 가 앱 설치·실행 이력·스케줄과 런타임 비밀값 제거를 맡고, AppMarketPlaceResource 가 마켓플레이스 앱 정의를 다룬다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppResource.java); 새 이름: authorizeAppOperation
- 이어진 모듈: service:jdbi3, service:util, schema:entity/applications, schema:type

## service:util
서버 공용 유틸리티 모음. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, 고아 관계 정리, CSV 가져오기·내보내기 메시지, 외부 URL 정책 등이 있다.
- 이 영역의 파일 1개 (폴더 전체 90개): AppMarketPlaceUtil.java
- 이어진 모듈: service:jdbi3, service:resources/apps, schema:entity/applications/marketplace, schema:type
