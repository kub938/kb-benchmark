# openmetadata-service/src/main/java/org/openmetadata/service/search/security

검색 결과의 접근 제어 필터. RBACConditionEvaluator 와 SearchPolicyPushdown 이 정책을 쿼리로 바꾸고, FieldVisibility 와 ContextMemorySearchVisibility 가 필드와 메모리를 숨긴다.

## AuditReportSearchVisibility.java
- 이 파일을 씀 (4): service:search/elasticsearch/ ElasticSearchRequestBuilder.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchRequestBuilder.java, OpenSearchSearchManager.java
- 이 파일이 씀 (4): service:/ Entity.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:security/policyevaluator/ SubjectContext.java

## ConditionCollector.java
- 이 파일이 씀 (2): service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java

## ContextMemoryAnchorPins.java
- 이 파일을 씀 (4): service:search/ ReadOperation.java, SearchListFilter.java; service:search/vector/ VectorSearchMemoryAccess.java, VectorSearchQueryBuilder.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json

## ContextMemorySearchEvidence.java
- 이 파일을 씀 (4): service:resources/search/ SearchResource.java; service:search/ SearchGateway.java, SearchRepository.java; service:search/vector/ AbstractVectorIndexService.java
- 이 파일이 씀 (10): service:/ Entity.java; service:resources/context/ ContextMemoryEvidenceAccess.java; service:search/fitness/ SearchClusterFitnessAnalyzer.java; service:search/security/ ContextMemorySearchVisibility.java; service:security/ Authorizer.java, CatalogPrincipal.java, ViewPermissionFilter.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## ContextMemorySearchVisibility.java
- 이 파일을 씀 (17): service:resources/context/ ContextMemoryVisibility.java; service:search/ ReadOperation.java, ReadPolicyFactory.java, SearchListFilter.java; service:search/elasticsearch/ ElasticSearchEntityManager.java, ElasticSearchRequestBuilder.java, ElasticSearchSearchManager.java, EsUtils.java; service:search/opensearch/ OpenSearchEntityManager.java, OpenSearchRequestBuilder.java, OpenSearchSearchManager.java, OsUtils.java; service:search/security/ ContextMemorySearchEvidence.java, SearchPolicyPushdown.java; service:search/vector/ VectorDocBuilder.java, VectorSearchMemoryAccess.java, VectorSearchQueryBuilder.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:resources/context/ ContextMemoryVisibility.java; service:search/indexes/ ContextMemoryIndex.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/teams/ user.json; schema:type/ entityReference.json

## DataInsightCopyIndexes.java
- 이 파일을 씀 (1): service:search/ ReadPolicyFactory.java

## DataInsightSnapshotFields.java
- 이 파일을 씀 (1): service:search/security/ DataInsightSnapshotPolicy.java
- 이 파일이 씀 (1): service:/ Entity.java

## DataInsightSnapshotPolicy.java
- 이 파일을 씀 (4): service:search/ ReadPolicy.java, ReadPolicyFactory.java, SearchPolicyRenderer.java; service:search/security/ RBACConditionEvaluator.java
- 이 파일이 씀 (3): service:search/security/ DataInsightSnapshotFields.java, SearchPolicyPushdown.java; service:security/listaccess/ RowPredicate.java

## FieldVisibility.java
- 이 파일을 씀 (14): service:search/ OntologyTermSearch.java, ReadPolicyFactory.java, SearchRepository.java; service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchAggregationManager.java, ElasticSearchRequestBuilder.java, ElasticSearchSearchManager.java; service:search/elasticsearch/aggregations/ ElasticTopHitsAggregations.java; service:search/indexes/ UserIndex.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchRbacQueries.java, OpenSearchRequestBuilder.java, OpenSearchSearchManager.java; service:search/opensearch/aggregations/ OpenTopHitsAggregations.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/ SearchAggregation.java, SearchAggregationNode.java, SearchClient.java, SearchRepository.java; service:search/fitness/ SearchClusterFitnessAnalyzer.java; service:security/listaccess/ AccessScope.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java

## IndexFieldPresence.java
- 이 파일을 씀 (4): service:search/ ReadPolicy.java, ReadPolicyFactory.java, SearchPolicyRenderer.java; service:search/security/ SearchPolicyPushdown.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:security/listaccess/ RowPredicate.java

## NonNestedOwnerIndexes.java
- 이 파일을 씀 (5): service:search/ ReadPolicyFactory.java, SearchClient.java, SearchRepository.java; service:search/elasticsearch/ ElasticSearchClient.java; service:search/opensearch/ OpenSearchClient.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## RBACConditionEvaluator.java
- 이 파일을 씀 (16): service:search/ ReadPolicyFactory.java, SearchClient.java, SearchUtils.java; service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchAggregationManager.java, ElasticSearchClient.java, ElasticSearchDataInsightAggregatorManager.java, ElasticSearchEntityManager.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchAggregationManager.java, OpenSearchClient.java, OpenSearchDataInsightAggregatorManager.java, OpenSearchEntityManager.java, OpenSearchRbacQueries.java, OpenSearchSearchManager.java; service:search/vector/ VectorSearchRbacFilter.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:search/security/ DataInsightSnapshotPolicy.java, SearchPolicyPushdown.java; service:security/ ImpersonationContext.java; service:security/listaccess/ Caller.java, ListAccess.java, PolicyPushdown.java, PolicyPushdownCache.java, PolicyRules.java, PushdownPlan.java, RowFilter.java, RowFilterCompiler.java, RowPredicate.java, TeamDenies.java, TeamTree.java; service:security/policyevaluator/ SubjectCache.java, SubjectContext.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ user.json; schema:type/ entityReference.json

## SearchPolicyPushdown.java
- 이 파일을 씀 (3): service:search/ SearchPolicyRenderer.java; service:search/security/ DataInsightSnapshotPolicy.java, RBACConditionEvaluator.java
- 이 파일이 씀 (10): service:/ Entity.java; service:search/ SearchRepository.java; service:search/queries/ OMQueryBuilder.java, QueryBuilderFactory.java; service:search/security/ ContextMemorySearchVisibility.java, IndexFieldPresence.java; service:security/listaccess/ PolicyPushdown.java, PushdownPlan.java, RowPredicate.java; service:security/policyevaluator/ ServiceAttributeResolver.java
