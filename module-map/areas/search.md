# 영역: search

Search: indexing, index mappings and documents, queries and ranking, the ES/OS clients, vector search, reindexing.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:apps/bundles/insights/search/elasticsearch
ElasticSearchDataInsightsClient. Elasticsearch 에 컴포넌트·인덱스 템플릿과 데이터 자산 데이터 스트림을 만들고 삭제한다.
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/search, service:apps/bundles/insights, service:apps/bundles/insights/search/opensearch, openmetadata-spec/src/main/java/org/openmetadata/search

## service:apps/bundles/insights/search/opensearch
OpenSearchDataInsightsClient. OpenSearch 에 컴포넌트·인덱스 템플릿과 데이터 자산 데이터 스트림을 만들고 삭제한다.
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/search, service:apps/bundles/insights, service:apps/bundles/insights/search/elasticsearch, service:search/opensearch

## service:apps/bundles/searchIndex
검색 재색인 앱. SearchIndexApp 과 ReindexingOrchestrator 가 엔티티를 색인하고 ES·OS 벌크 싱크, 서킷 브레이커, 통계, 진행 리스너를 쓴다.
- 파일 35개
- 이어진 모듈: service:apps/bundles/searchIndex/distributed, service:search, schema:system, service:apps/bundles/searchIndex/listeners

## service:apps/bundles/searchIndex/distributed
분산 검색 재색인. DistributedSearchIndexCoordinator 가 파티션과 락을 관리하고 Executor, PartitionWorker, JobRecoveryManager 가 처리와 복구를 맡는다.
- 파일 18개
- 이어진 모듈: service:apps/bundles/searchIndex, service:jdbi3, service:apps/bundles/rdf/distributed, service:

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
- 이어진 모듈: service:apps/bundles/searchIndex, service:jdbi3, service:apps/bundles/searchIndex/distributed

## service:events/lifecycle/handlers
엔티티 생명주기 핸들러. SearchIndexHandler 가 검색 문서를 갱신하고 DomainSyncHandler 가 도메인을 동기화하며 IncidentTcrsSyncHandler 가 인시던트 상태를 옮긴다.
- 이 영역의 파일 1개 (폴더 전체 3개): SearchIndexHandler.java
- 이어진 모듈: service:search, service:events/lifecycle, schema:type, service:security/policyevaluator

## service:events/scheduled
주기 실행 작업. EventSubscriptionScheduler 가 알림 구독 발행을 예약하고 DatabseAndSearchServiceStatusJob 이 DB 와 검색 서비스 상태를 점검한다.
- 이 영역의 파일 1개 (폴더 전체 4개): DatabseAndSearchServiceStatusJob.java
- 이어진 모듈: service:search, service:, service:apps/bundles/searchIndex

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 2개 (폴더 전체 142개): IndexMappingVersionDAO.java, IndexMappingVersionMapper.java
- 이어진 모듈: service:jdbi3/locator, service:search, service:util/jdbi

## service:llm
Anthropic, OpenAI, Bedrock, Google Gemini 에 대한 LLM 채팅 완성 클라이언트. LLMCompletionClient 의 동시 호출 제한과 LLMClientHolder 의 공유 인스턴스, 설정별 LLMCompletionClientFactory 를 포함한다.
- 파일 11개
- 이어진 모듈: schema:configuration, service:, service:util, schema:security/credentials

## service:resources/search
검색 REST API. SearchResource 가 검색·집계·내보내기·자연어 검색·재색인을 처리하고 VectorSearchResource 가 벡터 검색, SearchReindexResource 가 색인 실패를 조회한다.
- 파일 3개
- 이어진 모듈: service:search, service:security, ui:rest, service:

## service:resources/system
시스템 설정과 설정 화면에 쓰는 REST API. SystemResource 가 검색 설정과 용어 관계 유형을 다루고 ConfigResource 가 인증·로그인 설정을 주며 IndexResource 가 index.html 을 서빙한다.
- 이 영역의 파일 2개 (폴더 전체 5개): IndexResource.java, SearchSettingsHandler.java
- 이어진 모듈: service:, schema:configuration, service:exception, service:resources/settings

## service:resources/testsupport
통합 테스트가 원격 검색 클러스터를 점검하도록 돕는 관리자 전용 TestSupportSearchResource. 검색 엔진의 문서 수, 검색, 별칭, 매핑, 인덱스 목록을 읽기 전용으로 노출한다.
- 파일 1개
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, service:, service:resources, service:search

## service:search
검색 계층의 공통 모듈. SearchRepository 와 SearchClient 인터페이스, 인덱스 재생성(DefaultRecreateHandler), 재색인 재시도 큐, 필터 파서, 랭킹 도우미, 컬럼 집계를 담는다.
- 파일 51개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(EntityBuilderConstant.java, SearchSourceBuilderFactory.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:search/indexes, service:search/elasticsearch, service:search/opensearch

## service:search/capability
엔티티 유형별 검색 인덱싱 능력 플래그 EntityIndexCapability 와, 이를 엔티티 유형 이름으로 등록하고 찾는 전역 저장소 EntityIndexCapabilityRegistry.
- 파일 2개
- 이어진 모듈: service:, service:search, service:search/scripts, service:search/validation

## service:search/elasticsearch
Elasticsearch 용 검색 구현. ElasticSearchClient 와 Search/Entity/Index 관리자, 계보 그래프 빌더, 컬럼 집계기, 소스 빌더 팩토리, 색인 Sink 와 프로세서를 담는다.
- 파일 19개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ElasticQueryBuilder.java, ElasticSearchSearchManager.java, ElasticSearchSourceBuilderFactory.java); 새 이름: simpleQueryStringQuery; 없어진 이름: buildDataQualitySearchBuilderV2
- 이어진 모듈: service:search, service:search/opensearch, service:search/elasticsearch/dataInsightAggregators, schema:api/lineage

## service:search/elasticsearch/aggregations
Elasticsearch 집계 변환기 모음. ElasticAggregationsBuilder 가 terms, avg, max, nested, filter, bucketSort, topHits 등 집계 정의를 Elasticsearch 집계로 만들고 하위 집계를 붙인다.
- 파일 15개
- 이어진 모듈: service:search, common/src/main/java/org/openmetadata/common/utils, service:search/elasticsearch

## service:search/elasticsearch/dataInsightAggregators
Elasticsearch 용 데이터 인사이트 차트 집계기. 일일 활성 사용자, 많이 본 엔티티, 미사용 자산, 요약 카드, 선 차트를 계산하고 ElasticSearchDynamicChartAggregatorFactory 가 고른다.
- 파일 14개
- 이어진 모듈: schema:dataInsight/custom, service:search/elasticsearch, service:dataInsight, service:jdbi3

## service:search/elasticsearch/queries
Elasticsearch 용 쿼리 빌더 ElasticQueryBuilder 와 ElasticQueryBuilderFactory. bool, term, terms, exists, nested 쿼리와 matchAll, matchNone 쿼리를 조립한다.
- 파일 2개
- 이어진 모듈: service:search/elasticsearch, service:search/queries, service:search/opensearch/queries

## service:search/fitness
검색 클러스터 적합도 진단. SearchClusterFitnessAnalyzer 가 Elasticsearch/OpenSearch 의 노드와 인덱스 크기를 점검해 SearchClusterFitnessReport 와 용량 가이드(SizingGuidance)를 만든다.
- 파일 10개
- 이어진 모듈: service:search, service:util, service:resources/system, openmetadata-spec/src/main/java/org/openmetadata/search

## service:search/indexes
엔티티를 검색 문서로 변환하는 인덱스 클래스 모음. SearchIndex 를 구현한 TableIndex, DashboardIndex, GlossaryTermIndex 등이 buildSearchIndexDocInternal 로 문서를 만들고 계보와 태그 믹스인을 쓴다.
- 파일 78개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestCaseIndex.java); 이름은 그대로
- 이어진 모듈: service:search, service:, schema:type, schema:entity/data

## service:search/lineage
검색 기반 계보 그래프 계산. AbstractLineageGraphBuilder 와 그래프 크기별 전략(Small, Medium, Large, Streaming), Guava 캐시, 도메인 가지치기(LineageDomainFilter)를 담는다.
- 파일 18개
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
OpenSearch 용 검색 구현. OpenSearchClient 와 Search/Entity/Index 관리자, OSLineageGraphBuilder, 컬럼 집계기, 소스 빌더 팩토리, 색인 Sink 와 프로세서, 벡터가 아닌 일반 질의 도우미를 담는다.
- 파일 20개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(OpenSearchQueryBuilder.java, OpenSearchSearchManager.java, OpenSearchSourceBuilderFactory.java); 새 이름: simpleQueryStringQuery; 없어진 이름: buildDataQualitySearchBuilderV2
- 이어진 모듈: service:search, service:search/elasticsearch, service:search/opensearch/dataInsightAggregator, schema:api/lineage

## service:search/opensearch/aggregations
OpenSearch 집계 변환기 모음. OpenAggregationsBuilder 가 terms, avg, max, nested, filter, bucketSort, topHits 등 집계 정의를 OpenSearch 집계로 만들고 하위 집계를 붙인다.
- 파일 15개
- 이어진 모듈: service:search, common/src/main/java/org/openmetadata/common/utils, service:search/opensearch

## service:search/opensearch/dataInsightAggregator
OpenSearch 용 데이터 인사이트 차트 집계기. 일일 활성 사용자, 많이 본 엔티티, 미사용 자산, 요약 카드, 선 차트를 계산하고 OpenSearchDynamicChartAggregatorFactory 가 고른다.
- 파일 14개
- 이어진 모듈: schema:dataInsight/custom, service:search/opensearch, service:dataInsight, service:jdbi3

## service:search/opensearch/queries
OpenSearch 용 쿼리 빌더 OpenSearchQueryBuilder 와 OpenSearchQueryBuilderFactory. bool, term, terms, exists, nested 쿼리와 matchAll, matchNone 쿼리를 조립한다.
- 파일 2개
- 이어진 모듈: service:search/opensearch, service:search/queries, service:search/elasticsearch/queries, service:search/vector

## service:search/queries
검색 엔진에 독립적인 쿼리 빌더 추상화 OMQueryBuilder 와 이를 만드는 QueryBuilderFactory.
- 파일 2개
- 이어진 모듈: service:search/security, service:search/elasticsearch, service:search/elasticsearch/queries, service:search/opensearch

## service:search/scripts
검색 문서를 갱신하는 스크립트 정의. IndexUpdateScript 와, deleted 필드를 Painless 로 바꿔 소프트 삭제를 반영하는 SoftDeleteScript 를 담는다.
- 파일 2개
- 이어진 모듈: service:search/capability, service:search, service:search/validation

## service:search/security
검색 결과에 접근 권한을 적용하는 모듈. RBACConditionEvaluator 가 정책 조건을 검색 쿼리로 바꾸고 ConditionCollector 가 조건을 모으며 ContextMemorySearchVisibility 가 메모리 노출을 제한한다.
- 파일 3개
- 이어진 모듈: service:search/elasticsearch, service:search/opensearch, service:search/queries, service:security/policyevaluator

## service:search/validation
부팅 시 indexMapping.json 을 점검하는 IndexMappingValidator. 로드한 인덱스 매핑 정의가 올바른지 validate 로 검사한다.
- 파일 1개
- 이어진 모듈: service:search/capability, service:search/scripts, openmetadata-spec/src/main/java/org/openmetadata/search

## service:search/vector
벡터 임베딩 검색 모듈. OpenSearchVectorService, ElasticSearchVectorService 가 청크를 색인·검색하고 VectorDocBuilder 가 문서를 만들며 VectorEmbeddingHandler 가 엔티티 변경에 반응한다.
- 파일 12개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema, schema:entity/data, service:, service:search

## service:search/vector/client
임베딩 모델 호출 클라이언트. EmbeddingClient 를 기반으로 BedrockEmbeddingClient, OpenAIEmbeddingClient, GoogleEmbeddingClient, DjlEmbeddingClient 가 텍스트를 벡터로 바꾸고 회로 차단기를 둔다.
- 파일 6개
- 이어진 모듈: service:search, service:search/vector, schema:configuration, service:jdbi3

## service:search/vector/utils
벡터 색인 보조 유틸. TextChunkManager 가 텍스트를 청크로 나누고 지문을 계산하며 AvailableEntityTypes 가 벡터 색인 대상 유형을 판별하고 DTOs 가 요청·응답 모델을 정의한다.
- 파일 3개
- 이어진 모듈: service:search/vector, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:apps/bundles/searchIndex, openmetadata-mcp/src/main/java/org/openmetadata/mcp/util

## service:secrets/converter
서비스 연결 설정 객체를 구체 클래스로 변환하는 ClassConverter 모음. ClassConverterFactory 가 BigQuery, Mysql, Postgres, Airflow 등 연결 유형별 변환기를 골라 비밀 필드 처리에 쓴다.
- 이 영역의 파일 1개 (폴더 전체 53개): ElasticSearchConnectionClassConverter.java
- 이어진 모듈: schema:entity/services/connections/search/elasticSearch, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services/connections/search

## service:workflows/interfaces
검색 인덱싱·재인덱싱 워크플로의 공통 인터페이스. Source, Processor, Sink, Stats, TaggedOperation으로 읽기, 처리, 저장 단계를 정의한다.
- 파일 5개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets, service:apps/bundles/insights/workflows/costAnalysis/processors, service:search/elasticsearch, service:search/opensearch

## service:workflows/searchIndex
검색 재인덱싱용 엔티티 읽기. PaginatedEntitiesSource와 PaginatedEntityTimeSeriesSource가 페이지·커서로 읽고 ReindexingUtil이 통계와 오류를 처리한다.
- 파일 3개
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
