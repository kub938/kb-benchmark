# 영역: rdf

The RDF store, SPARQL, linked data.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:apps/bundles/rdf
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps/bundles/rdf/distributed, service:rdf, service:jdbi3, schema:type

## service:apps/bundles/rdf/distributed
(설명 없음)
- 파일 10개
- 이어진 모듈: service:apps/bundles/searchIndex/distributed, service:jdbi3, service:apps/bundles/rdf, schema:system

## service:rdf
(설명 없음)
- 파일 10개
- 이어진 모듈: schema:type, service:jdbi3, service:, service:apps/bundles/rdf

## service:rdf/generator
(설명 없음)
- 파일 2개

## service:rdf/reasoning
(설명 없음)
- 파일 1개

## service:rdf/semantic
(설명 없음)
- 파일 2개
- 이어진 모듈: service:, service:rdf, service:resources/rdf, service:search

## service:rdf/sql2sparql
(설명 없음)
- 파일 4개
- 이어진 모듈: service:exception, service:rdf/storage, service:resources/rdf, schema:api/configuration

## service:rdf/storage
(설명 없음)
- 파일 5개
- 이어진 모듈: service:rdf, schema:api/configuration, service:rdf/sql2sparql, service:rdf/translator

## service:rdf/translator
(설명 없음)
- 파일 2개
- 이어진 모듈: service:rdf, openmetadata-spec/src/main/java/org/openmetadata/schema, service:, service:rdf/storage

## service:resources/rdf
(설명 없음)
- 파일 2개
- 이어진 모듈: service:, service:resources, service:security, service:rdf
