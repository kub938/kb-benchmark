# 영역: rdf

The RDF store, SPARQL, linked data.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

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

## service:jdbi3
jdbi3 저장소 계층. EntityRepository 와 테이블·대시보드·용어집·태그·KPI 등 엔티티별 Repository, CollectionDAO, ListFilter 가 DB 저장과 조회, 필드 채우기를 맡는다.
- 이 영역의 파일 1개 (폴더 전체 201개): RdfInfraDAOs.java
- 이어진 모듈: schema:entity/data, service:ontology, service:jdbi3/locator, service:rdf/inference

## service:rdf
RDF 지식그래프. RdfRepository 와 RdfLiveWriteStore 가 엔티티를 그래프로 쓰고, 용어집·온톨로지 OWL/SKOS 내보내기·가져오기와 SPARQL 질의 서비스를 제공한다.
- 파일 69개
- 이어진 모듈: schema:type, schema:entity/data, service:jdbi3, service:ontology

## service:rdf/agent
에이전트용 SPARQL 엔드포인트. AgentSparqlService 가 SELECT 질의만 검증해 서버 RDF 데이터셋에서 실행하고 오류를 안정적인 코드로 변환한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AgentSparqlException.java, AgentSparqlResult.java, AgentSparqlService.java); 새 이름: projectionNotReady, getProjectionState, forRepository, sparqlServiceFor; 없어진 이름: projectionNotReady
- 이어진 모듈: schema:api/rdf, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:rdf, service:resources/rdf

## service:rdf/extension
사용자 정의 온톨로지 확장. CustomOntologyRepository 가 저장하고 CustomOntologyValidator 가 클래스·속성 정의와 계층 순환을 검증한다.
- 파일 2개
- 이어진 모듈: service:resources/rdf, schema:api/configuration/rdf, common/src/main/java/org/openmetadata/common/utils, service:jdbi3

## service:rdf/federation
SPARQL 연합 질의 가드. SparqlFederationGuard 가 SERVICE 절의 엔드포인트가 허용 목록에 있는지 검사해 아니면 거부한다.
- 파일 1개
- 이어진 모듈: service:rdf, service:ontology, service:resources/ontology, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools

## service:rdf/generator
JSON 스키마에서 RDF 모델을 자동으로 만드는 모듈. RdfModelGenerator 가 온톨로지와 JSON-LD 컨텍스트를 쓰고, RdfSchemaWatcher 가 스키마 파일 변경을 감시해 다시 생성한다.
- 파일 2개

## service:rdf/inference
RDF 추론 규칙 관리와 구체화. InferenceRuleService, InferenceRuleValidator로 CONSTRUCT 규칙을 검증하고 InferenceMaterializer가 Fuseki에서 실행하며 InferenceRunLock으로 중복 실행을 막는다.
- 파일 14개
- 이어진 모듈: schema:api/configuration/rdf, service:apps/bundles/rdf, service:rdf, service:jdbi3

## service:rdf/insights
RDF 그래프 인사이트. PageRank 중심성, Louvain 커뮤니티 탐지, 리니지 경로 탐색(LineagePathFinder), 태그 동시 출현과 데이터셋 추천 SPARQL 을 RdfInsightsService 가 제공한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(CentralityComputation.java, CommunityComputation.java, LineagePathFinder.java, RdfInsightsService.java); 이름은 그대로
- 이어진 모듈: service:rdf, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:resources/rdf

## service:rdf/reasoning
추론 결과가 현재 서빙 그래프, 온톨로지, 규칙과 일치하는지 판단하는 ReasoningFreshness 하나를 가진 작은 모듈이다.
- 파일 1개
- 이어진 모듈: schema:api/rdf

## service:rdf/rebuild
RDF 저장소 온라인 재구축. RdfDatasetManager 가 데이터셋 전환을, RdfRebuildStore 가 변경 저널과 잠금을, RebuildingRdfStorage 가 재구축 중 쓰기를 가로채 기록한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(RdfDatasetManager.java, RdfMutation.java, RdfRebuildStore.java, RebuildingRdfStorage.java); 새 이름: servingGeneration, servingGeneration, newGeneration, replaceGraph
- 이어진 모듈: service:rdf, service:rdf/storage, service:apps/bundles/rdf, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:rdf/semantic
RDF 지식과 벡터 임베딩을 합친 의미 기반 검색. EmbeddingService 가 텍스트 임베딩을 만들고 SemanticSearchEngine 이 유사 엔티티 찾기와 추천, 재순위를 한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SemanticSearchEngine.java); 새 이름: buildInferenceQuery
- 이어진 모듈: service:, service:rdf, service:resources/rdf, service:search

## service:rdf/sql2sparql
SQL 을 SPARQL 로 바꾸는 모듈. SqlToSparqlTranslator 가 SQL 을 파싱하고 SparqlBuilder 가 쿼리를 만들며, SqlMappingContext 가 테이블과 컬럼 매핑을 갖고 SqlToSparqlService 가 실행한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(SparqlBuilder.java, SqlMappingContext.java); 이름은 그대로
- 이어진 모듈: service:exception, service:rdf/storage, service:resources/rdf, schema:api/configuration

## service:rdf/storage
RDF 저장소 백엔드. JenaFusekiStorage, QLeverStorage 가 RdfStorageInterface 를 구현하고 RdfWriteRetry, SerializedRdfPayload 가 쓰기 재시도와 크기 제한을 처리한다.
- 파일 13개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(ForwardingRdfStorage.java, InferenceInvalidatingRdfStorage.java, JenaFusekiStorage.java, RdfStorageInterface.java); 새 이름: replaceGraph, replaceGraph, replaceGraph, replaceGraph
- 이어진 모듈: service:rdf, service:rdf/rebuild, schema:api/configuration, service:rdf/agent

## service:rdf/translator
엔티티 JSON 을 RDF 로 바꾸는 번역기. JsonLdTranslator, RdfPropertyMapper, RdfQualityMapper, RdfUsageMapper, LiveReferenceFilter 가 삭제된 참조를 빼고 트리플을 만든다.
- 파일 10개
- 이어진 모듈: service:rdf, common/src/main/java/org/openmetadata/common/utils, service:, service:util

## service:resources/rdf
RDF 관련 REST API. RdfResource 가 SPARQL, 그래프, 추론 규칙, 저장 쿼리를 제공하고 LodResource 가 내용 협상을, RdfSqlResource 가 SQL→SPARQL 변환을 맡는다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(RdfQueryResourceContext.java, RdfResource.java); 새 이름: RdfQueryResourceContext; 없어진 이름: configuredProjectionState
- 이어진 모듈: service:rdf, schema:api/rdf, service:, service:rdf/agent
