# openmetadata-service/src/main/java/org/openmetadata/service/search/security

검색 결과에 접근 권한을 적용하는 모듈. RBACConditionEvaluator 가 정책 조건을 검색 쿼리로 바꾸고 ConditionCollector 가 조건을 모으며 ContextMemorySearchVisibility 가 메모리 노출을 제한한다.

## ConditionCollector.java
- 이 파일을 씀 (1): service:search/security/ RBACConditionEvaluator.java
- 이 파일이 씀 (2): service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java

## ContextMemorySearchVisibility.java
- 이 파일을 씀 (11): service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchEntityManager.java, ElasticSearchRequestBuilder.java, ElasticSearchSearchManager.java, EsUtils.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchEntityManager.java, OpenSearchRequestBuilder.java, OpenSearchSearchManager.java, OsUtils.java; service:search/vector/ VectorSearchQueryBuilder.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json; schema:entity/teams/ user.json; schema:type/ entityReference.json

## RBACConditionEvaluator.java
- 이 파일을 씀 (7): service:search/ SearchUtils.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchClient.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchClient.java, OpenSearchSearchManager.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:search/security/ ConditionCollector.java; service:security/policyevaluator/ CompiledRule.java, ServiceAttributeResolver.java, SubjectContext.java
- 쓰는 스키마 (4): schema:entity/policies/accessControl/ resourceDescriptor.json, rule.json; schema:entity/teams/ user.json; schema:type/ entityReference.json
