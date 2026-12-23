# openmetadata-service/src/main/java/org/openmetadata/service/search/queries

엔진에 매이지 않는 쿼리 빌더 추상화. OMQueryBuilder 와 QueryBuilderFactory 인터페이스를 두고 SearchQueryDsl 이 타입드 빌더 결과를 쿼리 DSL JSON 으로 변환한다.

## OMQueryBuilder.java
- 이 파일을 씀 (19): service:search/ SearchPolicyRenderer.java; service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchSearchManager.java; service:search/elasticsearch/queries/ ElasticQueryBuilder.java, ElasticQueryBuilderFactory.java, ElasticQueryDsl.java; service:search/opensearch/ OpenSearchRbacQueries.java, OpenSearchSearchManager.java; service:search/opensearch/queries/ OpenSearchQueryBuilder.java, OpenSearchQueryBuilderFactory.java, OpenSearchQueryDsl.java; service:search/queries/ QueryBuilderFactory.java, SearchQueryDsl.java; service:search/security/ AuditReportSearchVisibility.java, ConditionCollector.java, ContextMemorySearchVisibility.java, RBACConditionEvaluator.java, SearchPolicyPushdown.java; service:search/vector/ VectorSearchRbacFilter.java

## QueryBuilderFactory.java
- 이 파일을 씀 (13): service:search/ SearchPolicyRenderer.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/elasticsearch/queries/ ElasticQueryBuilderFactory.java, ElasticQueryDsl.java; service:search/opensearch/ OpenSearchClient.java; service:search/opensearch/queries/ OpenSearchQueryBuilderFactory.java, OpenSearchQueryDsl.java; service:search/queries/ SearchQueryDsl.java; service:search/security/ AuditReportSearchVisibility.java, ConditionCollector.java, ContextMemorySearchVisibility.java, RBACConditionEvaluator.java, SearchPolicyPushdown.java
- 이 파일이 씀 (1): service:search/queries/ OMQueryBuilder.java

## SearchQueryDsl.java
- 이 파일을 씀 (6): service:search/ SearchClient.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/elasticsearch/queries/ ElasticQueryDsl.java; service:search/opensearch/ OpenSearchClient.java; service:search/opensearch/queries/ OpenSearchQueryDsl.java; service:search/vector/ VectorSearchRbacFilter.java
- 이 파일이 씀 (2): service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json
