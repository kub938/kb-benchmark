# openmetadata-service/src/main/java/org/openmetadata/service/search/opensearch/queries

OpenSearch 타입드 쿼리 빌더. OpenSearchQueryBuilder 와 OpenSearchQueryBuilderFactory 가 bool, term, nested 쿼리를 만들고 OpenSearchQueryDsl 이 클라이언트 JSON 매퍼로 쿼리 JSON 을 직렬화한다.

## OpenSearchQueryBuilder.java
- 이 파일을 씀 (7): service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchRbacQueries.java, OpenSearchRequestBuilder.java, OpenSearchSearchManager.java, OsUtils.java; service:search/opensearch/queries/ OpenSearchQueryBuilderFactory.java, OpenSearchQueryDsl.java
- 이 파일이 씀 (1): service:search/queries/ OMQueryBuilder.java
- 짝 구현 (1): service:search/elasticsearch/queries/ ElasticQueryBuilder.java

## OpenSearchQueryBuilderFactory.java
- 이 파일을 씀 (10): service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchClient.java, OpenSearchColumnAggregator.java, OpenSearchRbacQueries.java, OpenSearchRequestBuilder.java, OpenSearchSearchManager.java, OsUtils.java; service:search/opensearch/queries/ OpenSearchQueryDsl.java; service:search/vector/ VectorSearchMemoryAccess.java, VectorSearchQueryBuilder.java
- 이 파일이 씀 (3): service:search/opensearch/queries/ OpenSearchQueryBuilder.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java
- 짝 구현 (1): service:search/elasticsearch/queries/ ElasticQueryBuilderFactory.java

## OpenSearchQueryDsl.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchClient.java
- 이 파일이 씀 (7): service:search/opensearch/ OpenSearchSourceBuilderFactory.java, OpenSearchRequestBuilder.java; service:search/opensearch/queries/ OpenSearchQueryBuilder.java, OpenSearchQueryBuilderFactory.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java, SearchQueryDsl.java
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json
- 짝 구현 (1): service:search/elasticsearch/queries/ ElasticQueryDsl.java
