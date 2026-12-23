# openmetadata-service/src/main/java/org/openmetadata/service/search/opensearch/queries

OpenSearch 용 쿼리 빌더 OpenSearchQueryBuilder 와 OpenSearchQueryBuilderFactory. bool, term, terms, exists, nested 쿼리와 matchAll, matchNone 쿼리를 조립한다.

## OpenSearchQueryBuilder.java
- 이 파일을 씀 (6): service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchRbacQueries.java, OpenSearchRequestBuilder.java, OpenSearchSearchManager.java, OsUtils.java; service:search/opensearch/queries/ OpenSearchQueryBuilderFactory.java
- 이 파일이 씀 (1): service:search/queries/ OMQueryBuilder.java
- 짝 구현 (1): service:search/elasticsearch/queries/ ElasticQueryBuilder.java

## OpenSearchQueryBuilderFactory.java
- 이 파일을 씀 (7): service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchClient.java, OpenSearchRequestBuilder.java, OpenSearchSearchManager.java, OsUtils.java; service:search/vector/ VectorSearchMemoryAccess.java, VectorSearchQueryBuilder.java
- 이 파일이 씀 (3): service:search/opensearch/queries/ OpenSearchQueryBuilder.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java
- 짝 구현 (1): service:search/elasticsearch/queries/ ElasticQueryBuilderFactory.java
