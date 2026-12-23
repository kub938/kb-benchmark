# openmetadata-service/src/main/java/org/openmetadata/service/search/security

검색 시 접근 제어 필터. RBACConditionEvaluator 가 정책 조건을 검색 쿼리로 바꾸고 ContextMemorySearchVisibility, AuditReportSearchVisibility 가 문서 가시성을 제한하며 PrivateSearchFields 가 관리자 전용 필드를 막는다.

## AuditReportSearchVisibility.java
- 이 파일을 씀 (8): service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchAggregationManager.java, ElasticSearchRequestBuilder.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchRbacQueries.java, OpenSearchRequestBuilder.java, OpenSearchSearchManager.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:security/policyevaluator/ SubjectContext.java

## ConditionCollector.java
- 이 파일을 씀 (1): service:search/security/ RBACConditionEvaluator.java
- 이 파일이 씀 (2): service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java

## ContextMemoryAnchorPins.java
- 이 파일을 씀 (7): service:search/ SearchListFilter.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchSearchManager.java; service:search/vector/ VectorSearchMemoryAccess.java, VectorSearchQueryBuilder.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json

## ContextMemorySearchVisibility.java
- 이 파일을 씀 (15): service:resources/context/ ContextMemoryVisibility.java; service:search/ SearchListFilter.java, SearchManagementClient.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchEntityManager.java, ElasticSearchRequestBuilder.java, ElasticSearchSearchManager.java, EsUtils.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchEntityManager.java, OpenSearchRequestBuilder.java, OpenSearchSearchManager.java, OsUtils.java; service:search/vector/ VectorSearchMemoryAccess.java, VectorSearchQueryBuilder.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:resources/context/ ContextMemoryVisibility.java; service:search/indexes/ ContextMemoryIndex.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/teams/ user.json; schema:type/ entityReference.json

## PrivateFieldReferences.java
- 이 파일을 씀 (1): service:search/security/ PrivateSearchFields.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## PrivateSearchFields.java
- 이 파일을 씀 (7): service:resources/search/ SearchResource.java; service:search/ OntologyTermSearch.java, SearchRepository.java; service:search/elasticsearch/ ElasticSearchAggregationManager.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchSearchManager.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/ SearchRepository.java; service:search/security/ PrivateFieldReferences.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (2): schema:search/ aggregationRequest.json, searchRequest.json

## RBACConditionEvaluator.java
- 설명: 정책 SpEL 조건을 검색 쿼리로 바꾼다. evaluateConditions 가 허용·거부 규칙을 bool 쿼리로 합치고, hasDomain 은 사용자 도메인 id 를 domains.id term 쿼리로, matchAnyDomain 은 domains.fullyQualifiedName 정확 일치로 만든다. 도메인 계층(상위 도메인)은 반영하지 않는다. ElasticRbacQueries, OpenSearchRbacQueries 가 호출한다.
- 이 파일을 씀 (13): service:search/ SearchUtils.java; service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchAggregationManager.java, ElasticSearchClient.java, ElasticSearchColumnAggregator.java, ElasticSearchDataInsightAggregatorManager.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchClient.java, OpenSearchColumnAggregator.java, OpenSearchDataInsightAggregatorManager.java, OpenSearchRbacQueries.java, OpenSearchSearchManager.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:search/security/ ConditionCollector.java; service:security/policyevaluator/ CompiledRule.java, ServiceAttributeResolver.java, SubjectContext.java
- 쓰는 스키마 (4): schema:entity/policies/accessControl/ resourceDescriptor.json, rule.json; schema:entity/teams/ user.json; schema:type/ entityReference.json
