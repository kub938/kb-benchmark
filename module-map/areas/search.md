# 영역: search

Search: indexing, index mappings and documents, queries and ranking, the ES/OS clients, vector search, reindexing.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:apps/bundles/insights/search/elasticsearch
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/search, service:apps/bundles/insights, service:apps/bundles/insights/search/opensearch, openmetadata-spec/src/main/java/org/openmetadata/search

## service:apps/bundles/insights/search/opensearch
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/search, service:apps/bundles/insights, service:apps/bundles/insights/search/elasticsearch, service:search/opensearch

## service:apps/bundles/searchIndex
(설명 없음)
- 파일 35개
- 이어진 모듈: service:apps/bundles/searchIndex/distributed, service:search, schema:system, service:apps/bundles/searchIndex/listeners

## service:apps/bundles/searchIndex/distributed
(설명 없음)
- 파일 18개
- 이어진 모듈: service:apps/bundles/searchIndex, service:jdbi3, service:apps/bundles/rdf/distributed, service:

## service:apps/bundles/searchIndex/listeners
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps/bundles/searchIndex, schema:system, schema:entity/applications, service:apps/bundles/searchIndex/distributed

## service:apps/bundles/searchIndex/promotion
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps/bundles/searchIndex

## service:apps/bundles/searchIndex/stats
(설명 없음)
- 파일 5개
- 이어진 모듈: service:apps/bundles/searchIndex, service:jdbi3, service:apps/bundles/searchIndex/distributed

## service:events/lifecycle/handlers
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 3개): SearchIndexHandler.java
- 이어진 모듈: service:search, service:events/lifecycle, schema:type, service:security/policyevaluator

## service:events/scheduled
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 4개): DatabseAndSearchServiceStatusJob.java
- 이어진 모듈: service:search, service:, service:apps/bundles/searchIndex

## service:jdbi3
(설명 없음)
- 이 영역의 파일 2개 (폴더 전체 142개): IndexMappingVersionDAO.java, IndexMappingVersionMapper.java
- 이어진 모듈: service:jdbi3/locator, service:search, service:util/jdbi

## service:llm
(설명 없음)
- 파일 11개
- 이어진 모듈: schema:configuration, service:, service:util, schema:security/credentials

## service:resources/search
(설명 없음)
- 파일 3개
- 이어진 모듈: service:search, service:security, ui:rest, service:

## service:resources/system
(설명 없음)
- 이 영역의 파일 2개 (폴더 전체 5개): IndexResource.java, SearchSettingsHandler.java
- 이어진 모듈: service:, schema:configuration, service:exception, service:resources/settings

## service:resources/testsupport
(설명 없음)
- 파일 1개
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, service:, service:resources, service:search

## service:search
(설명 없음)
- 파일 51개
- 이어진 모듈: service:search/indexes, service:jdbi3, service:search/elasticsearch, service:search/opensearch

## service:search/capability
(설명 없음)
- 파일 2개
- 이어진 모듈: service:, service:search, service:search/scripts, service:search/validation

## service:search/elasticsearch
(설명 없음)
- 파일 19개
- 이어진 모듈: service:search, service:search/opensearch, service:search/elasticsearch/dataInsightAggregators, schema:api/lineage

## service:search/elasticsearch/aggregations
(설명 없음)
- 파일 15개
- 이어진 모듈: service:search, common/src/main/java/org/openmetadata/common/utils, service:search/elasticsearch

## service:search/elasticsearch/dataInsightAggregators
(설명 없음)
- 파일 14개
- 이어진 모듈: schema:dataInsight/custom, service:search/elasticsearch, service:dataInsight, service:jdbi3

## service:search/elasticsearch/queries
(설명 없음)
- 파일 2개
- 이어진 모듈: service:search/elasticsearch, service:search/queries, service:search/opensearch/queries

## service:search/fitness
(설명 없음)
- 파일 10개
- 이어진 모듈: service:search, service:util, service:resources/system, openmetadata-spec/src/main/java/org/openmetadata/search

## service:search/indexes
(설명 없음)
- 파일 78개
- 이어진 모듈: service:search, service:, schema:type, schema:entity/data

## service:search/lineage
(설명 없음)
- 파일 18개
- 이어진 모듈: schema:api/lineage, service:search, common/src/main/java/org/openmetadata/common/utils, service:security/policyevaluator

## service:search/models
(설명 없음)
- 파일 2개
- 이어진 모듈: service:search/indexes, schema:type

## service:search/nlq
(설명 없음)
- 파일 3개
- 이어진 모듈: service:search, service:search/elasticsearch, service:search/opensearch, schema:configuration

## service:search/opensearch
(설명 없음)
- 파일 20개
- 이어진 모듈: service:search, service:search/elasticsearch, service:search/opensearch/dataInsightAggregator, schema:api/lineage

## service:search/opensearch/aggregations
(설명 없음)
- 파일 15개
- 이어진 모듈: service:search, common/src/main/java/org/openmetadata/common/utils, service:search/opensearch

## service:search/opensearch/dataInsightAggregator
(설명 없음)
- 파일 14개
- 이어진 모듈: schema:dataInsight/custom, service:search/opensearch, service:dataInsight, service:jdbi3

## service:search/opensearch/queries
(설명 없음)
- 파일 2개
- 이어진 모듈: service:search/opensearch, service:search/queries, service:search/elasticsearch/queries, service:search/vector

## service:search/queries
(설명 없음)
- 파일 2개
- 이어진 모듈: service:search/security, service:search/elasticsearch, service:search/elasticsearch/queries, service:search/opensearch

## service:search/scripts
(설명 없음)
- 파일 2개
- 이어진 모듈: service:search/capability, service:search, service:search/validation

## service:search/security
(설명 없음)
- 파일 3개
- 이어진 모듈: service:search/elasticsearch, service:search/opensearch, service:search/queries, service:security/policyevaluator

## service:search/validation
(설명 없음)
- 파일 1개
- 이어진 모듈: service:search/capability, service:search/scripts, openmetadata-spec/src/main/java/org/openmetadata/search

## service:search/vector
(설명 없음)
- 파일 12개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema, schema:entity/data, service:, service:search

## service:search/vector/client
(설명 없음)
- 파일 6개
- 이어진 모듈: service:search, service:search/vector, schema:configuration, service:jdbi3

## service:search/vector/utils
(설명 없음)
- 파일 3개
- 이어진 모듈: service:search/vector, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:apps/bundles/searchIndex, openmetadata-mcp/src/main/java/org/openmetadata/mcp/util

## service:secrets/converter
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 53개): ElasticSearchConnectionClassConverter.java
- 이어진 모듈: schema:entity/services/connections/search/elasticSearch, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services/connections/search

## service:workflows/interfaces
(설명 없음)
- 파일 5개
- 이어진 모듈: service:apps/bundles/insights/workflows/costAnalysis/processors, service:search/elasticsearch, service:search/opensearch, service:apps/bundles/insights/workflows/dataAssets

## service:workflows/searchIndex
(설명 없음)
- 파일 3개
- 이어진 모듈: service:jdbi3, schema:system, service:apps/bundles/searchIndex, service:search/elasticsearch

## openmetadata-shaded-deps/elasticsearch-dep/src/main/java/elasticsearch
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-shaded-deps/opensearch-dep/src/main/java/opensearch

## openmetadata-shaded-deps/opensearch-dep/src/main/java/opensearch
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-shaded-deps/elasticsearch-dep/src/main/java/elasticsearch

## openmetadata-spec/src/main/java/org/openmetadata/search
(설명 없음)
- 파일 2개
- 이어진 모듈: service:search, service:apps/bundles/searchIndex, service:search/elasticsearch, service:search/opensearch
