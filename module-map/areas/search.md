# 영역: search

Search: indexing, index mappings and documents, queries and ranking, the ES/OS clients, vector search, reindexing.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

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

## service:events/lifecycle/handlers
엔티티 생명주기 핸들러. SearchIndexHandler 가 검색 문서를 갱신하고 DomainSyncHandler 가 도메인을 동기화하며 IncidentTcrsSyncHandler 가 인시던트 상태를 옮긴다.
- 이 영역의 파일 1개 (폴더 전체 3개): SearchIndexHandler.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DomainSyncHandler.java, SearchIndexHandler.java); 새 이름: syncConversationDomains, hasDomainsChange, containsDomainsChange; 없어진 이름: findDomainsChange, findDomainsInChanges, hasDomainsRemoved
- 이어진 모듈: service:search, service:events/lifecycle, schema:type, service:security/policyevaluator

## service:jdbi3
jdbi3 저장소 계층. EntityRepository 와 테이블·대시보드·용어집·태그·KPI 등 엔티티별 Repository, CollectionDAO, ListFilter 가 DB 저장과 조회, 필드 채우기를 맡는다.
- 이 영역의 파일 3개 (폴더 전체 201개): IndexMappingVersionDAO.java, IndexMappingVersionMapper.java, SearchReindexDAOs.java
- 이어진 모듈: service:jdbi3/locator, service:apps/bundles/searchIndex/distributed, service:apps/bundles/searchIndex, service:apps/bundles/searchIndex/stats

## service:llm
Anthropic, OpenAI, Bedrock, Google Gemini 에 대한 LLM 채팅 완성 클라이언트. LLMCompletionClient 의 동시 호출 제한과 LLMClientHolder 의 공유 인스턴스, 설정별 LLMCompletionClientFactory 를 포함한다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(AnthropicCompletionClient.java, BedrockCompletionClient.java, LLMClientHolder.java, LLMCompletionClient.java, OpenAICompletionClient.java); 새 이름: inferenceConfig, isMemoryExtractionEnabled, supportsTemperature
- 이어진 모듈: service:context/center, schema:configuration, service:ontology, service:

## service:resources/search
검색 REST API. SearchResource 가 검색·집계·내보내기·자연어 검색·재색인을 처리하고 VectorSearchResource 가 벡터 검색, SearchReindexResource 가 색인 실패를 조회한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(SearchReindexResource.java, SearchResource.java); 새 이름: cachedSearch, executeSearch, requireNonNegative, getIndexedEntityTypes
- 이어진 모듈: service:search, service:security, ui:rest, service:jdbi3

## service:resources/system
시스템 설정과 설정 화면에 쓰는 REST API. SystemResource 가 검색 설정과 용어 관계 유형을 다루고 ConfigResource 가 인증·로그인 설정을 주며 IndexResource 가 index.html 을 서빙한다.
- 이 영역의 파일 2개 (폴더 전체 5개): IndexResource.java, SearchSettingsHandler.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(ConfigResource.java, IndexResource.java, SearchSettingsHandler.java, SystemResource.java); 새 이름: getSilentCallbackFile, getSilentCallbackEtag, annotateHighlightableFields, listConfiguredSearchFieldsAsAllowed, allowedFieldsFor, validateHighlightFields, storedHighlightFields, unsupportedHighlightMessage, canonicalSettingName, storedSearchSettings, forResponse, getSettingsSource 외 22개
- 이어진 모듈: service:, schema:configuration, common/src/main/java/org/openmetadata/common/utils, service:exception

## service:resources/testsupport
통합 테스트가 원격 검색 클러스터를 점검하도록 돕는 관리자 전용 TestSupportSearchResource. 검색 엔진의 문서 수, 검색, 별칭, 매핑, 인덱스 목록을 읽기 전용으로 노출한다.
- 파일 1개
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, service:, service:resources, service:search

## service:search
검색 계층의 공통 인터페이스와 유틸. SearchRepository, SearchClient, 컬럼 집계(ColumnAggregator), 쿼리 필터 파서, 색인 재생성(DefaultRecreateHandler), 매핑 버전 추적, 재시도 큐를 둔다.
- 파일 64개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(EntityManagementClient.java, IndexMappingVersionTracker.java, SearchClient.java, SearchEntityTypeCounts.java, SearchRankingHelper.java, SearchRepository.java); 새 이름: updateReferenceCopies, forEachNestedTagList, renameNestedTagsScript, relabelReferenceCopies, putOrRemove, referenceCopyTargets, globalAliasAndIndexesOutsideIt
- 이어진 모듈: service:jdbi3, service:search/indexes, service:search/elasticsearch, service:search/opensearch

## service:search/capability
엔티티 유형별 검색 인덱싱 능력 플래그 EntityIndexCapability 와, 이를 엔티티 유형 이름으로 등록하고 찾는 전역 저장소 EntityIndexCapabilityRegistry.
- 파일 2개
- 이어진 모듈: service:, service:search, service:search/scripts, service:search/validation

## service:search/elasticsearch
Elasticsearch 구현체. ElasticSearchClient, 검색·엔티티·색인 관리자, 리니지 그래프 빌더(ESLineageGraphBuilder), RBAC 쿼리, 컬럼 집계, 색인 Sink와 프로세서를 제공한다.
- 파일 22개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(ESLineageGraphBuilder.java, ElasticSearchClient.java, ElasticSearchEntityManager.java, ElasticSearchSearchManager.java, EsUtils.java); 새 이름: fetchRootEntity, updateReferenceCopies, updateReferenceCopies, nestedTermsQueries, updateAnyMatchInBackground
- 이어진 모듈: service:search, service:search/opensearch, service:search/elasticsearch/dataInsightAggregators, schema:api/lineage

## service:search/elasticsearch/aggregations
Elasticsearch 집계 변환기 모음. ElasticAggregationsBuilder 가 terms, avg, max, nested, filter, bucketSort, topHits 등 집계 정의를 Elasticsearch 집계로 만들고 하위 집계를 붙인다.
- 파일 15개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ElasticTermsAggregations.java, ElasticTopHitsAggregations.java); 새 이름: addSourceFilter
- 이어진 모듈: service:search, common/src/main/java/org/openmetadata/common/utils, service:search/elasticsearch

## service:search/elasticsearch/dataInsightAggregators
Elasticsearch 용 데이터 인사이트 차트 집계기. 일일 활성 사용자, 많이 본 엔티티, 미사용 자산, 요약 카드, 선 차트를 계산하고 ElasticSearchDynamicChartAggregatorFactory 가 고른다.
- 파일 14개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ElasticSearchDynamicChartAggregatorInterface.java, ElasticSearchLineChartAggregator.java); 새 이름: queryFromJson, termsAxis, withSubAggregations
- 이어진 모듈: schema:dataInsight/custom, service:search/elasticsearch, service:dataInsight, service:jdbi3

## service:search/elasticsearch/queries
Elasticsearch 용 쿼리 빌더 ElasticQueryBuilder 와 ElasticQueryBuilderFactory. bool, term, terms, exists, nested 쿼리와 matchAll, matchNone 쿼리를 조립한다.
- 파일 2개
- 이어진 모듈: service:search/elasticsearch, service:search/queries, service:search/opensearch/queries

## service:search/fitness
검색 클러스터 적합도 진단. SearchClusterFitnessAnalyzer 가 Elasticsearch/OpenSearch 의 노드와 인덱스 크기를 점검해 SearchClusterFitnessReport 와 용량 가이드(SizingGuidance)를 만든다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SearchClusterFitnessAnalyzer.java); 새 이름: collapseRebuildSiblings, preferOver, stripRebuildSuffix
- 이어진 모듈: service:search, service:util, service:resources/system, openmetadata-spec/src/main/java/org/openmetadata/search

## service:search/indexes
엔티티별 검색 색인 문서 빌더. TableIndex, DashboardIndex 등이 buildSearchIndexDocInternal로 검색 문서를 만들고 LineageIndex, TaggableIndex 같은 믹스인으로 공통 필드를 채운다.
- 파일 81개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(GlossaryTermIndex.java, McpServerIndex.java, QueryCostRecordIndex.java, SearchEntityIndex.java, TeamIndex.java); 새 이름: getRequiredReindexFields
- 이어진 모듈: service:search, service:, schema:entity/data, schema:type

## service:search/lineage
검색 기반 계보 그래프 빌더. LineageStrategySelector 가 그래프 크기별 Small·Medium·Large·StreamingGraphStrategy 를 고르고 LineageDomainFilter 와 Guava 캐시가 결과를 다듬는다.
- 파일 19개
- 이어진 모듈: schema:api/lineage, service:search/elasticsearch, service:search/opensearch, service:search

## service:search/models
컬럼과 스키마 필드를 평탄화해 검색 문서에 담는 데이터 모델 FlattenColumn 과 FlattenSchemaField.
- 파일 2개
- 이어진 모듈: service:search/indexes, schema:type

## service:search/nlq
자연어 검색(NLQ) 서비스 모듈. NLQService 인터페이스, 설정에 따라 구현을 만드는 NLQServiceFactory, 아무 동작도 하지 않는 NoOpNLQService 를 담는다.
- 파일 3개
- 이어진 모듈: service:search, service:search/elasticsearch, service:search/opensearch, schema:configuration

## service:search/opensearch
OpenSearch 구현체. OpenSearchClient, 검색·엔티티·색인 관리자, OSLineageGraphBuilder, RBAC 쿼리, 컬럼 집계, 색인 Sink와 프로세서로 Elasticsearch 쪽과 같은 기능을 제공한다.
- 파일 23개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(OSLineageGraphBuilder.java, OpenSearchClient.java, OpenSearchEntityManager.java, OpenSearchSearchManager.java, OsUtils.java); 새 이름: fetchRootEntity, updateReferenceCopies, updateReferenceCopies, nestedTermsQueries, updateAnyMatchInBackground, loadVectorIndexMapping
- 이어진 모듈: service:search, service:search/elasticsearch, service:search/opensearch/dataInsightAggregator, schema:api/lineage

## service:search/opensearch/aggregations
OpenSearch 집계 변환기 모음. OpenAggregationsBuilder 가 terms, avg, max, nested, filter, bucketSort, topHits 등 집계 정의를 OpenSearch 집계로 만들고 하위 집계를 붙인다.
- 파일 15개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(OpenTermsAggregations.java, OpenTopHitsAggregations.java); 새 이름: addSourceFilter
- 이어진 모듈: service:search, common/src/main/java/org/openmetadata/common/utils, service:search/opensearch

## service:search/opensearch/dataInsightAggregator
OpenSearch 용 데이터 인사이트 차트 집계기. 일일 활성 사용자, 많이 본 엔티티, 미사용 자산, 요약 카드, 선 차트를 계산하고 OpenSearchDynamicChartAggregatorFactory 가 고른다.
- 파일 14개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(OpenSearchDynamicChartAggregatorInterface.java, OpenSearchLineChartAggregator.java); 새 이름: queryFromJson, termsAxis, withSubAggregations
- 이어진 모듈: schema:dataInsight/custom, service:search/opensearch, service:dataInsight, service:jdbi3

## service:search/opensearch/queries
OpenSearch 용 쿼리 빌더 OpenSearchQueryBuilder 와 OpenSearchQueryBuilderFactory. bool, term, terms, exists, nested 쿼리와 matchAll, matchNone 쿼리를 조립한다.
- 파일 2개
- 이어진 모듈: service:search/opensearch, service:search/queries, service:search/elasticsearch/queries, service:search/vector

## service:search/queries
검색 엔진에 독립적인 쿼리 빌더 추상화 OMQueryBuilder 와 이를 만드는 QueryBuilderFactory.
- 파일 2개
- 이어진 모듈: service:search/security, service:search/elasticsearch, service:search/opensearch, service:search/elasticsearch/queries

## service:search/scripts
검색 문서를 갱신하는 스크립트 정의. IndexUpdateScript 와, deleted 필드를 Painless 로 바꿔 소프트 삭제를 반영하는 SoftDeleteScript 를 담는다.
- 파일 2개
- 이어진 모듈: service:search/capability, service:search, service:search/validation

## service:search/security
검색 시점 접근 제어. RBACConditionEvaluator가 정책 조건을 검색 쿼리로 바꾸고 ContextMemorySearchVisibility가 볼 수 없는 Context Memory 문서를 걸러낸다.
- 파일 4개
- 이어진 모듈: service:search/elasticsearch, service:search/opensearch, service:search/queries, service:search

## service:search/validation
부팅 시 indexMapping.json 을 점검하는 IndexMappingValidator. 로드한 인덱스 매핑 정의가 올바른지 validate 로 검사한다.
- 파일 1개
- 이어진 모듈: service:search/capability, service:search/scripts, openmetadata-spec/src/main/java/org/openmetadata/search

## service:search/vector
벡터 임베딩 검색. VectorEmbeddingHandler가 엔티티 변경 시 임베딩을 갱신하고 VectorDocBuilder가 청크 문서를 만들며, OpenSearchVectorService와 VectorSearchQueryBuilder가 하이브리드 검색을 수행한다.
- 파일 15개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(OpenSearchVectorService.java, VectorSearchQueryBuilder.java); 이름은 그대로
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema, schema:entity/data, service:, service:jdbi3

## service:search/vector/client
임베딩 모델 호출 클라이언트. EmbeddingClient 를 기반으로 BedrockEmbeddingClient, OpenAIEmbeddingClient, GoogleEmbeddingClient, DjlEmbeddingClient 가 텍스트를 벡터로 바꾸고 회로 차단기를 둔다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(BedrockEmbeddingClient.java, EmbeddingClient.java, OpenAIEmbeddingClient.java); 새 이름: titanUsage, doEmbedWithUsage, parseEmbeddingResult, EmbeddingUsage, EmbeddingResult, UsageListener, doEmbedWithUsage, setUsageListener, invokeProvider, submittedOr, notifyUsage, doEmbedWithUsage 외 3개; 없어진 이름: parseEmbeddingResponse
- 이어진 모듈: service:search, service:search/vector, schema:configuration, service:jdbi3

## service:search/vector/utils
벡터 색인 보조 유틸. TextChunkManager 가 텍스트를 청크로 나누고 지문을 계산하며 AvailableEntityTypes 가 벡터 색인 대상 유형을 판별하고 DTOs 가 요청·응답 모델을 정의한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AvailableEntityTypes.java); 이름은 그대로
- 이어진 모듈: service:search/vector, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:apps/bundles/searchIndex, openmetadata-mcp/src/main/java/org/openmetadata/mcp/util

## service:secrets/converter
서비스 연결 설정을 구체 클래스로 변환하는 ClassConverter 모음. ClassConverterFactory가 BigQuery, Hive, Postgres 등 커넥션별 컨버터를 골라 Object 필드를 실제 타입으로 바꾼다.
- 이 영역의 파일 2개 (폴더 전체 55개): ElasticSearchConnectionClassConverter.java, OpenSearchConnectionClassConverter.java
- 이어진 모듈: schema:entity/services/connections/search/elasticSearch, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services/connections/common, schema:entity/services/connections/search

## service:workflows/interfaces
검색 인덱싱·재인덱싱 워크플로의 공통 인터페이스. Source, Processor, Sink, Stats, TaggedOperation으로 읽기, 처리, 저장 단계를 정의한다.
- 파일 5개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets, service:apps/bundles/insights/workflows/costAnalysis/processors, service:search/elasticsearch, service:search/opensearch

## service:workflows/searchIndex
검색 재인덱싱용 엔티티 읽기. PaginatedEntitiesSource와 PaginatedEntityTimeSeriesSource가 페이지·커서로 읽고 ReindexingUtil이 통계와 오류를 처리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(PaginatedEntitiesSource.java, PaginatedEntityTimeSeriesSource.java, ReindexingUtil.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, schema:system, service:apps/bundles/searchIndex, service:search/elasticsearch

## openmetadata-shaded-deps/elasticsearch-dep/src/main/java/elasticsearch
elasticsearch 셰이딩 의존성 모듈에 있는 빈 자리용 클래스 ElasticSearchNoop. 실질적인 기능 로직은 없다.
- 파일 1개
- 이어진 모듈: openmetadata-shaded-deps/opensearch-dep/src/main/java/opensearch

## openmetadata-shaded-deps/opensearch-dep/src/main/java/opensearch
opensearch 셰이딩 의존성 모듈에 있는 빈 자리용 클래스 OpenSearchNoop. 실질적인 기능 로직은 없다.
- 파일 1개
- 이어진 모듈: openmetadata-shaded-deps/elasticsearch-dep/src/main/java/elasticsearch

## openmetadata-spec/src/main/java/org/openmetadata/search
검색 인덱스 매핑 설정. IndexMapping이 인덱스 이름, 별칭, 매핑 파일을 담고 IndexMappingLoader가 매핑 설정을 읽어 싱글턴으로 제공한다.
- 파일 2개
- 이어진 모듈: service:search, service:apps/bundles/searchIndex, service:search/elasticsearch, service:search/opensearch
