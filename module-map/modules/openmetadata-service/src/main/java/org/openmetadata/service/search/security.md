# openmetadata-service/src/main/java/org/openmetadata/service/search/security

검색 시점 접근 제어. RBACConditionEvaluator가 정책 조건을 검색 쿼리로 바꾸고 ContextMemorySearchVisibility가 볼 수 없는 Context Memory 문서를 걸러낸다.

## ConditionCollector.java
- 이 파일을 씀 (1): service:search/security/ RBACConditionEvaluator.java
- 이 파일이 씀 (2): service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java

## ContextMemoryAnchorPins.java
- 이 파일을 씀 (7): service:search/ SearchListFilter.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchSearchManager.java; service:search/vector/ VectorSearchMemoryAccess.java, VectorSearchQueryBuilder.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json

## ContextMemorySearchVisibility.java
- 이 파일을 씀 (14): service:search/ SearchListFilter.java, SearchManagementClient.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchEntityManager.java, ElasticSearchRequestBuilder.java, ElasticSearchSearchManager.java, EsUtils.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchEntityManager.java, OpenSearchRequestBuilder.java, OpenSearchSearchManager.java, OsUtils.java; service:search/vector/ VectorSearchMemoryAccess.java, VectorSearchQueryBuilder.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:resources/context/ ContextMemoryVisibility.java; service:search/indexes/ ContextMemoryIndex.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/teams/ user.json; schema:type/ entityReference.json

## RBACConditionEvaluator.java
- 이 파일을 씀 (9): service:search/ SearchUtils.java; service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchAggregationManager.java, ElasticSearchClient.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchClient.java, OpenSearchRbacQueries.java, OpenSearchSearchManager.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:search/security/ ConditionCollector.java; service:security/policyevaluator/ CompiledRule.java, ServiceAttributeResolver.java, SubjectContext.java
- 쓰는 스키마 (4): schema:entity/policies/accessControl/ resourceDescriptor.json, rule.json; schema:entity/teams/ user.json; schema:type/ entityReference.json
