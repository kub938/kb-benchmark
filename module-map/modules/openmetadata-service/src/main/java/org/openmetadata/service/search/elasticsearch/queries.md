# openmetadata-service/src/main/java/org/openmetadata/service/search/elasticsearch/queries

Elasticsearch 타입드 쿼리 빌더. ElasticQueryBuilder 와 ElasticQueryBuilderFactory 가 bool, term, nested 쿼리를 만들고 ElasticQueryDsl 이 클라이언트 JSON 매퍼로 쿼리 JSON 을 직렬화한다.

## ElasticQueryBuilder.java
- 이 파일을 씀 (7): service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchAggregationManager.java, ElasticSearchRequestBuilder.java, ElasticSearchSearchManager.java, EsUtils.java; service:search/elasticsearch/queries/ ElasticQueryBuilderFactory.java, ElasticQueryDsl.java
- 이 파일이 씀 (1): service:search/queries/ OMQueryBuilder.java
- 짝 구현 (1): service:search/opensearch/queries/ OpenSearchQueryBuilder.java

## ElasticQueryBuilderFactory.java
- 이 파일을 씀 (8): service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchAggregationManager.java, ElasticSearchClient.java, ElasticSearchColumnAggregator.java, ElasticSearchRequestBuilder.java, ElasticSearchSearchManager.java, EsUtils.java; service:search/elasticsearch/queries/ ElasticQueryDsl.java
- 이 파일이 씀 (3): service:search/elasticsearch/queries/ ElasticQueryBuilder.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java
- 짝 구현 (1): service:search/opensearch/queries/ OpenSearchQueryBuilderFactory.java

## ElasticQueryDsl.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchClient.java
- 이 파일이 씀 (7): service:search/elasticsearch/ ElasticSearchSourceBuilderFactory.java, ElasticSearchRequestBuilder.java; service:search/elasticsearch/queries/ ElasticQueryBuilder.java, ElasticQueryBuilderFactory.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java, SearchQueryDsl.java
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json
- 짝 구현 (1): service:search/opensearch/queries/ OpenSearchQueryDsl.java
