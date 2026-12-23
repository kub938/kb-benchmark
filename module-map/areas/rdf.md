# 영역: rdf

The RDF store, SPARQL, linked data.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:apps/bundles/rdf
RDF 인덱싱 앱. RdfIndexApp 이 엔티티와 관계를 RDF 저장소에 색인하고 RdfBatchProcessor 가 배치와 리니지 관계를 처리한다.
- 파일 3개
- 이어진 모듈: service:apps/bundles/rdf/distributed, service:rdf, service:jdbi3, schema:type

## service:apps/bundles/rdf/distributed
RDF 분산 인덱싱. 코디네이터와 실행기가 파티션을 만들고 워커가 처리하며 완료 추적기, 폴링 알림기, 통계 집계기가 진행을 맞춘다.
- 파일 10개
- 이어진 모듈: service:apps/bundles/searchIndex/distributed, service:jdbi3, service:apps/bundles/rdf, schema:system

## service:rdf
RDF 지식 그래프 핵심 모듈. RdfRepository 가 저장소와 온톨로지를 관리하고 RdfUpdater 가 엔티티 변경을 반영하며, GlossaryRdfImporter 가 OWL/SKOS 온톨로지를 용어집으로 가져온다.
- 파일 10개
- 이어진 모듈: service:jdbi3, schema:type, service:, service:apps/bundles/rdf

## service:rdf/generator
JSON 스키마에서 RDF 모델을 자동으로 만드는 모듈. RdfModelGenerator 가 온톨로지와 JSON-LD 컨텍스트를 쓰고, RdfSchemaWatcher 가 스키마 파일 변경을 감시해 다시 생성한다.
- 파일 2개

## service:rdf/reasoning
RDF 추론 엔진. InferenceEngine 이 ReasoningLevel 에 따라 추론 모델과 사용자 규칙을 만들고, 추론된 트리플을 구하고 모델을 검증한다.
- 파일 1개
- 이어진 모듈: service:rdf

## service:rdf/semantic
RDF 지식과 벡터 임베딩을 합친 의미 기반 검색. EmbeddingService 가 텍스트 임베딩을 만들고 SemanticSearchEngine 이 유사 엔티티 찾기와 추천, 재순위를 한다.
- 파일 2개
- 이어진 모듈: service:, service:rdf, service:resources/rdf, service:search

## service:rdf/sql2sparql
SQL 을 SPARQL 로 바꾸는 모듈. SqlToSparqlTranslator 가 SQL 을 파싱하고 SparqlBuilder 가 쿼리를 만들며, SqlMappingContext 가 테이블과 컬럼 매핑을 갖고 SqlToSparqlService 가 실행한다.
- 파일 4개
- 이어진 모듈: service:exception, service:rdf/storage, service:resources/rdf, schema:api/configuration

## service:rdf/storage
RDF 저장소 구현. RdfStorageInterface 를 JenaFusekiStorage 와 QLeverStorage 가 구현하고, RdfStorageFactory 가 선택하며 회로 차단 시 RdfStorageCircuitOpenException 을 던진다.
- 파일 5개
- 이어진 모듈: service:rdf, schema:api/configuration, service:rdf/sql2sparql, service:rdf/translator

## service:rdf/translator
엔티티를 RDF 로 바꾸는 번역기. JsonLdTranslator 가 엔티티를 JSON-LD 와 RDF 모델로 바꾸고, RdfPropertyMapper 가 컨텍스트 정의에 따라 태그, 인증, 참조 등 속성을 트리플로 만든다.
- 파일 2개
- 이어진 모듈: service:rdf, openmetadata-spec/src/main/java/org/openmetadata/schema, service:, service:rdf/storage

## service:resources/rdf
RDF 지식 그래프 REST API. RdfResource 가 엔티티 RDF 변환, 그래프 탐색, SPARQL 질의를 처리하고 RdfSqlResource 가 SQL 을 SPARQL 로 번역해 실행한다.
- 파일 2개
- 이어진 모듈: service:, service:resources, service:security, service:rdf
