# openmetadata-service/src/main/java/org/openmetadata/service/search/security

(설명 없음)

## ConditionCollector.java
- 이 파일을 씀 (1): service:search/security/ RBACConditionEvaluator.java
- 이 파일이 씀 (2): service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java

## ContextMemorySearchVisibility.java
- 이 파일을 씀 (11): service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchEntityManager.java, ElasticSearchRequestBuilder.java, ElasticSearchSearchManager.java, EsUtils.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchEntityManager.java, OpenSearchRequestBuilder.java, OpenSearchSearchManager.java, OsUtils.java; service:search/vector/ VectorSearchQueryBuilder.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json; schema:entity/teams/ user.json; schema:type/ entityReference.json

## RBACConditionEvaluator.java
- 이 파일을 씀 (7): service:search/ SearchUtils.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchClient.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchClient.java, OpenSearchSearchManager.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:search/security/ ConditionCollector.java; service:security/policyevaluator/ CompiledRule.java, SubjectContext.java
- 쓰는 스키마 (4): schema:entity/policies/accessControl/ resourceDescriptor.json, rule.json; schema:entity/teams/ user.json; schema:type/ entityReference.json
