# 영역: search

Search: indexing, index mappings and documents, queries and ranking, the ES/OS clients, vector search, reindexing.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:apps/bundles/insights/search/elasticsearch
ElasticSearchDataInsightsClient. Elasticsearch 에 컴포넌트·인덱스 템플릿과 데이터 자산 데이터 스트림을 만들고 삭제한다.
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights, service:apps/bundles/insights/search, service:apps/bundles/insights/search/opensearch, openmetadata-spec/src/main/java/org/openmetadata/search

## service:apps/bundles/insights/search/opensearch
OpenSearchDataInsightsClient. OpenSearch 에 컴포넌트·인덱스 템플릿과 데이터 자산 데이터 스트림을 만들고 삭제한다.
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/search, service:apps/bundles/insights, service:apps/bundles/insights/search/elasticsearch, service:search/opensearch

## service:apps/bundles/searchIndex
검색 인덱스 재색인 앱. SearchIndexApp 과 ReindexingOrchestrator 가 작업을 조정하고, ElasticSearchBulkSink 와 OpenSearchBulkSink 가 벌크 요청과 재시도, 서킷 브레이커, 임베딩을 처리한다.
- 파일 45개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:apps/bundles/searchIndex/distributed, service:search, schema:system, service:jdbi3

## service:apps/bundles/searchIndex/distributed
분산 검색 재색인. DistributedSearchIndexCoordinator 가 파티션과 락을 관리하고 Executor, PartitionWorker, JobRecoveryManager 가 처리와 복구를 맡는다.
- 파일 23개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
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
검색 재색인의 단계별 통계. StageStatsTracker 가 reader, process, sink, vector 단계의 성공과 실패 건수를 집계하고 StageCounter 가 개수를 센다.
- 파일 3개
- 이어진 모듈: service:apps/bundles/searchIndex, service:jdbi3, service:apps/bundles/searchIndex/distributed

## service:events/lifecycle/handlers
엔티티 생명주기 핸들러. SearchIndexHandler 가 검색 문서를 갱신하고 DomainSyncHandler 가 도메인을 동기화하며 IncidentTcrsSyncHandler 가 인시던트 상태를 옮긴다.
- 이 영역의 파일 1개 (폴더 전체 3개): SearchIndexHandler.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DomainSyncHandler.java, IncidentTcrsSyncHandler.java, SearchIndexHandler.java); 새 이름: syncConversationDomains, hasDomainsChange, containsDomainsChange, firstAssignee; 없어진 이름: findDomainsChange, findDomainsInChanges, hasDomainsRemoved
- 이어진 모듈: service:search, service:events/lifecycle, schema:type, service:security/policyevaluator

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, Metric, ContextMemory 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡는다.
- 이 영역의 파일 3개 (폴더 전체 224개): IndexMappingVersionDAO.java, IndexMappingVersionMapper.java, SearchReindexDAOs.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:apps/bundles/searchIndex/distributed, service:jdbi3/locator, service:apps/bundles/searchIndex, service:search

## service:llm
Anthropic, OpenAI, Bedrock, Google Gemini 에 대한 LLM 채팅 완성 클라이언트. LLMCompletionClient 의 동시 호출 제한과 LLMClientHolder 의 공유 인스턴스, 설정별 LLMCompletionClientFactory 를 포함한다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(AnthropicCompletionClient.java, BedrockCompletionClient.java, LLMClientHolder.java, LLMCompletionClient.java, OpenAICompletionClient.java); 새 이름: extractText, inferenceConfig, buildClient, getUnavailableReason, isMemoryExtractionEnabled, isMemoryExtractionSwitchedOn, supportsTemperature, usesMaxCompletionTokens, matchesModelPattern
- 이어진 모듈: service:context/center, schema:configuration, service:jdbi3, service:ontology

## service:resources/search
검색 REST API. SearchResource 가 검색·집계·내보내기·자연어 검색·재색인을 처리하고 VectorSearchResource 가 벡터 검색, SearchReindexResource 가 색인 실패를 조회한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(SearchReindexResource.java, SearchResource.java, VectorSearchResource.java); 새 이름: searchPost, filterSearchResponses, filterTestCaseResponses, cachedSearch, executeSearch, requireNonNegative, aggregateAsCallerMaySee, getIndexedEntityTypes, viewableHits, entityOf
- 이어진 모듈: service:search, service:security, ui:rest, service:jdbi3

## service:resources/system
시스템 설정과 설정 화면에 쓰는 REST API. SystemResource 가 검색 설정과 용어 관계 유형을 다루고 ConfigResource 가 인증·로그인 설정을 주며 IndexResource 가 index.html 을 서빙한다.
- 이 영역의 파일 2개 (폴더 전체 5개): IndexResource.java, SearchSettingsHandler.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(ConfigResource.java, DiagnosticsResource.java, IndexResource.java, SearchSettingsHandler.java, SystemResource.java); 새 이름: normalizeHtmlBasePath, getSilentCallbackFile, getSilentCallbackEtag, annotateHighlightableFields, listConfiguredSearchFieldsAsAllowed, allowedFieldsFor, validateHighlightFields, storedHighlightFields, unsupportedHighlightMessage, initialAssetProfile, registrySearchOverrides, preserveEffectiveScoring 외 33개
- 이어진 모듈: service:, service:search, schema:configuration, common/src/main/java/org/openmetadata/common/utils

## service:resources/testsupport
통합 테스트가 원격 검색 클러스터를 점검하도록 돕는 관리자 전용 TestSupportSearchResource. 검색 엔진의 문서 수, 검색, 별칭, 매핑, 인덱스 목록을 읽기 전용으로 노출한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestSupportSearchResource.java); 새 이름: document
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, service:, service:resources, service:search

## service:search
검색 계층 공통 코드. SearchRepository, SearchGateway, ReadPolicyFactory 가 읽기 정책을 만들고, ColumnAggregator 와 QueryFilterParser, 인덱스 재생성과 매핑 버전 추적을 맡는다.
- 파일 89개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:jdbi3, service:search/indexes, service:search/elasticsearch, service:search/opensearch

## service:search/capability
엔티티 유형별 검색 인덱싱 능력 플래그 EntityIndexCapability 와, 이를 엔티티 유형 이름으로 등록하고 찾는 전역 저장소 EntityIndexCapabilityRegistry.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityIndexCapability.java); 새 이름: hasFieldDeleted
- 이어진 모듈: service:search, service:, service:search/scripts, service:search/validation

## service:search/elasticsearch
Elasticsearch 구현. ElasticSearchClient 와 SearchManager, EntityManager, IndexManager, ColumnAggregator, ESLineageGraphBuilder 가 검색, 색인, 집계, 리니지 그래프를 처리한다.
- 파일 23개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:search, service:search/opensearch, service:search/security, service:search/elasticsearch/dataInsightAggregators

## service:search/elasticsearch/aggregations
Elasticsearch 집계 변환기 모음. ElasticAggregationsBuilder 가 terms, avg, max, nested, filter, bucketSort, topHits 등 집계 정의를 Elasticsearch 집계로 만들고 하위 집계를 붙인다.
- 파일 15개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ElasticAggregationsBuilder.java, ElasticTermsAggregations.java, ElasticTopHitsAggregations.java); 새 이름: addSourceFilter; 없어진 이름: setSubAggregations
- 이어진 모듈: service:search, common/src/main/java/org/openmetadata/common/utils, service:search/elasticsearch, service:search/security

## service:search/elasticsearch/dataInsightAggregators
Elasticsearch 용 데이터 인사이트 차트 집계기. 일일 활성 사용자, 많이 본 엔티티, 미사용 자산, 요약 카드, 선 차트를 계산하고 ElasticSearchDynamicChartAggregatorFactory 가 고른다.
- 파일 14개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ElasticSearchDynamicChartAggregatorInterface.java, ElasticSearchLineChartAggregator.java); 새 이름: queryFromJson, termsAxis, withSubAggregations, hasCategoricalAxis, chartPopulation, anyOf, withinPopulation
- 이어진 모듈: schema:dataInsight/custom, service:search/elasticsearch, service:dataInsight, service:jdbi3

## service:search/elasticsearch/queries
Elasticsearch 타입드 쿼리 빌더. ElasticQueryBuilder 와 ElasticQueryBuilderFactory 가 bool, term, nested 쿼리를 만들고 ElasticQueryDsl 이 클라이언트 JSON 매퍼로 쿼리 JSON 을 직렬화한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ElasticQueryBuilder.java, ElasticQueryBuilderFactory.java); 새 이름: filter, prefixQuery, prefixQuery
- 이어진 모듈: service:search/elasticsearch, service:search/queries, service:search/opensearch/queries, service:search/vector

## service:search/fitness
검색 클러스터 적합도 진단. SearchClusterFitnessAnalyzer 가 Elasticsearch/OpenSearch 의 노드와 인덱스 크기를 점검해 SearchClusterFitnessReport 와 용량 가이드(SizingGuidance)를 만든다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:search, service:util, openmetadata-spec/src/main/java/org/openmetadata/search, service:apps/bundles/searchIndex

## service:search/indexes
엔티티를 검색 문서로 바꾸는 인덱스 클래스 모음. TableIndex, DashboardIndex, GlossaryTermIndex 등이 buildSearchIndexDocInternal 로 문서를 만들고 LineageIndex, DocBuildContext, AIContextIndex 가 공통 필드를 더한다.
- 파일 83개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:search, service:, schema:type, schema:entity/data

## service:search/lineage
검색 기반 리니지 그래프 생성. Small, Medium, Large, Streaming 전략과 LineageGraphCache, LineageDomainFilter, SearchLineagePermissionFilter 로 크기와 권한에 맞게 만든다.
- 파일 25개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:api/lineage, service:search, service:search/elasticsearch, service:search/opensearch

## service:search/models
컬럼과 스키마 필드를 평탄화해 검색 문서에 담는 데이터 모델 FlattenColumn 과 FlattenSchemaField.
- 파일 2개
- 이어진 모듈: service:search/indexes, schema:type

## service:search/nlq
자연어 검색(NLQ) 서비스 모듈. NLQService 인터페이스, 설정에 따라 구현을 만드는 NLQServiceFactory, 아무 동작도 하지 않는 NoOpNLQService 를 담는다.
- 파일 3개
- 이어진 모듈: service:search, service:search/elasticsearch, service:search/opensearch, schema:configuration

## service:search/opensearch
OpenSearch 구현. OpenSearchClient 와 SearchManager, EntityManager, IndexManager, ColumnAggregator, OSLineageGraphBuilder 가 검색, 색인, 집계, 리니지 그래프를 처리한다.
- 파일 24개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:search, service:search/elasticsearch, service:search/security, service:search/opensearch/dataInsightAggregator

## service:search/opensearch/aggregations
OpenSearch 집계 변환기 모음. OpenAggregationsBuilder 가 terms, avg, max, nested, filter, bucketSort, topHits 등 집계 정의를 OpenSearch 집계로 만들고 하위 집계를 붙인다.
- 파일 15개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(OpenAggregationsBuilder.java, OpenTermsAggregations.java, OpenTopHitsAggregations.java); 없어진 이름: setSubAggregations
- 이어진 모듈: service:search, common/src/main/java/org/openmetadata/common/utils, service:search/opensearch, service:search/security

## service:search/opensearch/dataInsightAggregator
OpenSearch 용 데이터 인사이트 차트 집계기. 일일 활성 사용자, 많이 본 엔티티, 미사용 자산, 요약 카드, 선 차트를 계산하고 OpenSearchDynamicChartAggregatorFactory 가 고른다.
- 파일 14개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(OpenSearchDynamicChartAggregatorInterface.java, OpenSearchLineChartAggregator.java); 새 이름: queryFromJson, termsAxis, withSubAggregations, hasCategoricalAxis, chartPopulation, anyOf, withinPopulation
- 이어진 모듈: schema:dataInsight/custom, service:search/opensearch, service:dataInsight, service:jdbi3

## service:search/opensearch/queries
OpenSearch 타입드 쿼리 빌더. OpenSearchQueryBuilder 와 OpenSearchQueryBuilderFactory 가 bool, term, nested 쿼리를 만들고 OpenSearchQueryDsl 이 클라이언트 JSON 매퍼로 쿼리 JSON 을 직렬화한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(OpenSearchQueryBuilder.java, OpenSearchQueryBuilderFactory.java); 새 이름: filter, prefixQuery, prefixQuery
- 이어진 모듈: service:search/opensearch, service:search/queries, service:search/elasticsearch/queries, service:search/vector

## service:search/queries
엔진에 매이지 않는 쿼리 빌더 추상화. OMQueryBuilder 와 QueryBuilderFactory 인터페이스를 두고 SearchQueryDsl 이 타입드 빌더 결과를 쿼리 DSL JSON 으로 변환한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(OMQueryBuilder.java, QueryBuilderFactory.java); 이름은 그대로
- 이어진 모듈: service:search/security, service:search/elasticsearch/queries, service:search/opensearch/queries, service:search/elasticsearch

## service:search/scripts
검색 문서를 갱신하는 스크립트 정의. IndexUpdateScript 와, deleted 필드를 Painless 로 바꿔 소프트 삭제를 반영하는 SoftDeleteScript 를 담는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SoftDeleteScript.java); 이름은 그대로
- 이어진 모듈: service:search/capability, service:search

## service:search/security
검색 결과의 접근 제어 필터. RBACConditionEvaluator 와 SearchPolicyPushdown 이 정책을 쿼리로 바꾸고, FieldVisibility 와 ContextMemorySearchVisibility 가 필드와 메모리를 숨긴다.
- 파일 13개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:search, service:search/elasticsearch, service:search/opensearch, service:security/listaccess

## service:search/validation
부팅 시 indexMapping.json 을 점검하는 IndexMappingValidator. 로드한 인덱스 매핑 정의가 올바른지 validate 로 검사한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IndexMappingValidator.java); 이름은 그대로
- 이어진 모듈: service:search/capability, openmetadata-spec/src/main/java/org/openmetadata/search

## service:search/vector
벡터 검색 인덱스. 청크 문서의 저장·삭제·정리(ChunkSetStore, ChunkSetHeal), 엔티티별 본문 추출, OpenSearch/Elasticsearch kNN 검색과 RBAC·메모리 접근 필터를 맡는다.
- 파일 30개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:search, schema:type, service:jdbi3, service:

## service:search/vector/client
임베딩 제공자 클라이언트. EmbeddingClient 기반 위에 Bedrock, OpenAI, Google, Vertex AI, DJL 구현이 있고 서킷 브레이커와 토큰 사용량 보고, EmbeddingUnavailableException 을 둔다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(BedrockEmbeddingClient.java, EmbeddingUnavailableException.java); 이름은 그대로
- 이어진 모듈: service:search/vector, service:search, schema:configuration, service:jdbi3

## service:search/vector/utils
벡터 검색 보조 유틸리티. TextChunkManager 가 텍스트를 청크로 나누고 지문을 계산하며 EmbeddedEntityTypes 가 임베딩 대상 엔티티 유형을 정하고 DTOs 가 요청과 응답 모델을 담는다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DTOs.java, EmbeddedEntityTypes.java, TextChunkManager.java); 새 이름: hasChangedChunks, chunkRuns, containsUnspacedScript, isUnspacedScript, ChunkBuilder, appendRun, appendGraphemeUnits, graphemesOf, appendOtherGroup, appendUnit, appendWithOmissions, appendRetained 외 2개; 없어진 이름: chunkWords, appendWord, withoutOmissions
- 이어진 모듈: service:search/vector, service:search, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:context/center

## service:secrets/converter
서비스 연결 설정의 비밀 값 처리용 변환기. ClassConverterFactory 가 서비스 종류별 ConnectionClassConverter(Mysql, BigQuery, Databricks 등)를 골라 구체 클래스로 바꾼다.
- 이 영역의 파일 2개 (폴더 전체 61개): ElasticSearchConnectionClassConverter.java, OpenSearchConnectionClassConverter.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ClassConverterFactory.java); 이름은 그대로
- 이어진 모듈: schema:entity/services/connections/search/elasticSearch, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services/connections/common, schema:entity/services/connections/search

## service:workflows/interfaces
검색 인덱싱·재인덱싱 워크플로의 공통 인터페이스. Source, Processor, Sink, Stats, TaggedOperation으로 읽기, 처리, 저장 단계를 정의한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Source.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets, service:apps/bundles/insights/workflows/costAnalysis/processors, service:search/elasticsearch, service:search/opensearch

## service:workflows/searchIndex
검색 재인덱싱용 엔티티 읽기. PaginatedEntitiesSource와 PaginatedEntityTimeSeriesSource가 페이지·커서로 읽고 ReindexingUtil이 통계와 오류를 처리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(PaginatedEntitiesSource.java, PaginatedEntityTimeSeriesSource.java, ReindexingUtil.java); 새 이름: matching, escapeQueryStringPhrase; 없어진 이름: reset, reset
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
