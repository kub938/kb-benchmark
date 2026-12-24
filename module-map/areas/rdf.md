# 영역: rdf

The RDF store, SPARQL, linked data.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:apps/bundles/rdf
RDF 지식 그래프 재색인 앱. RdfIndexApp 이 엔터티를 읽어 RdfReindexer 와 RdfBatchProcessor 로 저장하고, RdfReindexRunLock 이 중복 실행을 막는다.
- 파일 9개
- 이어진 모듈: service:jdbi3, service:rdf, schema:entity/applications, schema:system

## service:apps/bundles/rdf/sink
RDF 재색인용 단일 쓰기 싱크. RdfBulkSink 가 번역된 배치를 큐에 모아 하나의 쓰기 스레드로 RDF 저장소에 반영한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RdfBulkSink.java); 이름은 그대로
- 이어진 모듈: service:apps/bundles/rdf, service:rdf, service:rdf/storage, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, Metric, ContextMemory 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡는다.
- 이 영역의 파일 1개 (폴더 전체 224개): RdfInfraDAOs.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:entity/data, service:ontology, service:jdbi3/locator, service:apps/bundles/rdf

## service:rdf
RDF 와 온톨로지 변환 및 SPARQL 계층. 용어집과 릴리스를 OWL, SKOS, SHACL 로 내보내거나 가져오고, RdfRepository 와 SparqlService 가 Fuseki 질의를 실행한다.
- 파일 87개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 8개 바뀜(KnowledgeGraphAccess.java, RdfIndexingFields.java, RdfOwnedResources.java, RdfProjectionLoaders.java, RdfRepository.java, RdfSourceNormalizer.java 외 2개); 새 이름: PolicyFilterState, checkPolicyFilter, policyFilterValidation, enablementWarnings, policyFilterWarning, missingFilter, lifeCycleParts, refreshPolicyAstSupport, keepFirstValueFor, blankSignature, signatureValue, digest 외 7개
- 이어진 모듈: schema:type, service:ontology, schema:entity/data, service:jdbi3

## service:rdf/agent
에이전트용 SPARQL 엔드포인트. AgentSparqlService 가 SELECT 질의만 검증해 서버 RDF 데이터셋에서 실행하고 오류를 안정적인 코드로 변환한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(AgentSparqlException.java, AgentSparqlFailures.java, AgentSparqlQueryInspector.java, AgentSparqlResult.java, AgentSparqlResultMapper.java, AgentSparqlService.java); 새 이름: projectionNotReady, getProjectionState, rejectDatasetDescription, forRepository, sparqlServiceFor; 없어진 이름: inspectQuery, inspectElement, inspectExprs, projectionNotReady
- 이어진 모듈: schema:api/rdf, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:rdf, service:resources/rdf

## service:rdf/extension
사용자 정의 온톨로지 확장. CustomOntologyRepository 가 저장하고 CustomOntologyValidator 가 클래스·속성 정의와 계층 순환을 검증한다.
- 파일 2개
- 이어진 모듈: service:resources/rdf, schema:api/configuration/rdf, common/src/main/java/org/openmetadata/common/utils, service:jdbi3

## service:rdf/federation
SPARQL 페더레이션 방어. SparqlFederationGuard 가 쿼리의 SERVICE 절 엔드포인트를 허용 목록과 비교하고 SparqlQueryWalker 가 서브쿼리를 포함해 모든 패턴을 순회한다.
- 파일 2개
- 이어진 모듈: service:ontology, service:rdf, service:rdf/agent, service:resources/ontology

## service:rdf/generator
JSON 스키마에서 RDF 모델을 자동으로 만드는 모듈. RdfModelGenerator 가 온톨로지와 JSON-LD 컨텍스트를 쓰고, RdfSchemaWatcher 가 스키마 파일 변경을 감시해 다시 생성한다.
- 파일 2개

## service:rdf/inference
RDF 추론 결과 설명. InferenceExplanationService 가 구체화된 진술의 근거를 질의하고, InferenceRuleRepository 가 규칙 상태를, InferenceRunLock 이 중복 실행을 막는다.
- 파일 4개
- 이어진 모듈: schema:api/configuration/rdf, service:jdbi3, service:rdf, service:resources/ontology

## service:rdf/insights
RDF 그래프 인사이트. PageRank 중심성, Louvain 커뮤니티 탐지, 리니지 경로 탐색(LineagePathFinder), 태그 동시 출현과 데이터셋 추천 SPARQL 을 RdfInsightsService 가 제공한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(CentralityComputation.java, CommunityComputation.java, LineagePathFinder.java, RdfInsightsService.java); 이름은 그대로
- 이어진 모듈: service:rdf, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:resources/rdf

## service:rdf/maintenance
RDF 저장소 유지보수. RdfStorageMaintenanceService 가 Fuseki 데이터셋을 일정 주기로 압축하고, 디스크 여유가 부족하면 긴급 압축을 실행한다.
- 파일 1개
- 이어진 모듈: service:rdf, service:rdf/storage, service:apps/bundles/rdf, service:jdbi3

## service:rdf/reasoning
추론 결과가 현재 서빙 그래프, 온톨로지, 규칙과 일치하는지 판단하는 ReasoningFreshness 하나를 가진 작은 모듈이다.
- 파일 1개
- 이어진 모듈: schema:api/rdf

## service:rdf/rebuild
RDF 온라인 재구축. RdfDatasetManager 가 데이터셋 세대와 전환을 관리하고, RdfRebuildStore 와 RdfMutation 이 변경을 기록하며 RdfLiveWritePause 가 쓰기를 일시 중지한다.
- 파일 7개
- 이어진 모듈: service:rdf/storage, service:rdf, service:apps/bundles/rdf, service:jdbi3

## service:rdf/semantic
RDF 지식과 벡터 임베딩을 합친 의미 기반 검색. EmbeddingService 가 텍스트 임베딩을 만들고 SemanticSearchEngine 이 유사 엔티티 찾기와 추천, 재순위를 한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SemanticSearchEngine.java); 새 이름: buildInferenceQuery
- 이어진 모듈: service:, service:rdf, service:resources/rdf, service:search

## service:rdf/sql2sparql
SQL 을 SPARQL 로 바꾸는 모듈. SqlToSparqlTranslator 가 SQL 을 파싱하고 SparqlBuilder 가 쿼리를 만들며, SqlMappingContext 가 테이블과 컬럼 매핑을 갖고 SqlToSparqlService 가 실행한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(SparqlBuilder.java, SqlMappingContext.java, SqlToSparqlService.java); 이름은 그대로
- 이어진 모듈: service:exception, service:rdf/storage, service:resources/rdf, service:security/listaccess

## service:rdf/storage
RDF 저장소 구현. JenaFusekiStorage 와 QLeverStorage 가 엔티티와 관계를 쓰고 SPARQL 을 실행하며, RdfEntityWritePlanner 가 차이만 쓸 계획을 세우고 FusekiCompaction 이 압축한다.
- 파일 28개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:rdf, service:rdf/rebuild, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:security/listaccess

## service:rdf/translator
엔티티를 RDF 트리플로 바꾸는 번역기. JsonLdTranslator 와 RdfPropertyMapper 가 속성을 매핑하고 품질, 테스트 결과, 사용량, 테이블 키, 개념 바인딩 매퍼가 추가 사실을 낸다.
- 파일 15개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(JsonLdTranslator.java, RdfPropertyMapper.java, RdfTableKeyMapper.java); 새 이름: typedLiteral, inferForeignKeyCardinality, uniqueKeySets, markedUniqueColumns
- 이어진 모듈: service:rdf, common/src/main/java/org/openmetadata/common/utils, service:, schema:type

## service:resources/rdf
RDF 관련 REST API. RdfResource 가 SPARQL, 그래프, 추론 규칙, 저장 쿼리를 제공하고 LodResource 가 내용 협상을, RdfSqlResource 가 SQL→SPARQL 변환을 맡는다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(AgentSparqlTransport.java, RdfQueryResourceContext.java, RdfResource.java, RdfSqlResource.java); 새 이름: RdfQueryResourceContext, bindingGraphLinks; 없어진 이름: configuredProjectionState, inferenceRuleService, createInferenceRuleService, listInferenceRules, getInferenceRule, upsertInferenceRule, deleteInferenceRule, materializeInferenceRules, validateInferenceRule
- 이어진 모듈: service:rdf, schema:api/rdf, service:, service:rdf/agent
