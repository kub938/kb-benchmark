# openmetadata-service/src/main/java/org/openmetadata/service/security/listaccess

목록 조회의 행 단위 접근 제어. RowFilterCompiler 와 ListAccess 가 정책을 RowPredicate 로 바꾸고, SqlRowFilterRenderer 가 SQL WHERE 로, 다른 렌더러가 검색과 Fuseki 질의로 바꾼다.

## AccessScope.java
- 이 파일을 씀 (46): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ EntityNeighborhoodTool.java, FindByTagTool.java, OntologyDescribeTool.java, RdfMcpTool.java, ShaclValidateTool.java, SparqlQueryTool.java; service:jdbi3/ DataInsightSystemChartRepository.java, GlossaryTermRepository.java, KnowledgePageRepository.java, KpiRepository.java; service:rdf/ KnowledgeGraphAccess.java, RdfGraphService.java, RdfProjectionStateResolver.java, RdfRepository.java, RdfSparqlService.java, RdfValidationService.java; service:rdf/agent/ AgentSparqlService.java; service:rdf/sql2sparql/ SqlToSparqlService.java; service:rdf/storage/ AccessFilterExactness.java, ForwardingRdfStorage.java, JenaFusekiStorage.java, RdfStorageInterface.java; service:resources/databases/ DatabaseSchemaResource.java; service:resources/datainsight/ DataInsightChartResource.java; service:resources/kpi/ KpiResource.java; service:resources/rdf/ RdfResource.java, RdfSqlResource.java; service:resources/search/ SearchResource.java; service:search/ DefaultInheritedFieldEntitySearch.java, EntityManagementClient.java, ReadPolicyFactory.java, SearchClient.java, SearchGateway.java, SearchManagementClient.java, SearchRepository.java, TaggedAssetLookup.java; service:search/elasticsearch/ ElasticRbacQueries.java, ElasticSearchClient.java, ElasticSearchEntityManager.java, ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchEntityManager.java, OpenSearchRbacQueries.java, OpenSearchSearchManager.java; service:search/security/ FieldVisibility.java; service:workflows/searchIndex/ ReindexingUtil.java
- 이 파일이 씀 (2): service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java

## Caller.java
- 이 파일을 씀 (4): service:search/security/ RBACConditionEvaluator.java; service:security/listaccess/ ConditionTranslator.java, RowFilterCompiler.java, SubjectCaller.java
- 이 파일이 씀 (1): service:security/listaccess/ PolicyRules.java

## CallerScope.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ ReadableTestDefinitions.java; service:jdbi3/ GlossaryTermRepository.java, ListFilter.java; service:resources/ EntityResource.java; service:resources/drive/ ContextFileResource.java; service:resources/glossary/ GlossaryTermResource.java; service:security/ Authorizer.java, DefaultAuthorizer.java, NoopAuthorizer.java; service:security/listaccess/ ListAccess.java
- 이 파일이 씀 (4): service:security/listaccess/ RowFilter.java, RowPredicate.java, RowStorage.java, SqlRowFilterRenderer.java
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourceDescriptor.json

## ConditionTranslator.java
- 이 파일을 씀 (1): service:security/listaccess/ RowFilterCompiler.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:security/ SecurityUtil.java; service:security/listaccess/ Caller.java, PolicyRules.java, RowPredicate.java, TeamTree.java; service:security/policyevaluator/ CompiledRule.java

## FusekiPolicyAstRenderer.java
- 이 파일을 씀 (1): service:security/listaccess/ ListAccess.java
- 이 파일이 씀 (4): service:/ Entity.java; service:security/listaccess/ PolicyPushdown.java, PushdownPlan.java, RowPredicate.java

## ListAccess.java
- 이 파일을 씀 (4): service:rdf/storage/ JenaFusekiStorage.java; service:resources/ EntityResource.java; service:search/security/ RBACConditionEvaluator.java; service:security/ DefaultAuthorizer.java
- 이 파일이 씀 (19): service:/ Entity.java; service:governance/workflows/ AIAssetApprovalWorkflow.java; service:security/listaccess/ CallerScope.java, FusekiPolicyAstRenderer.java, ListTarget.java, PolicyPushdown.java, PolicyPushdownCache.java, PushdownPlan.java, RowFilter.java, RowFilterCompiler.java, RowStorage.java, RowStorages.java, SubjectCaller.java, TeamDenies.java, TeamPolicySnapshot.java, TeamTree.java; service:security/policyenforcement/ PolicyEnforcement.java; service:security/policyevaluator/ RowDecisionGate.java, SubjectContext.java
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourceDescriptor.json

## ListTarget.java
- 이 파일을 씀 (2): service:security/listaccess/ ListAccess.java, RowFilterCompiler.java
- 이 파일이 씀 (1): service:security/listaccess/ RowStorage.java
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourceDescriptor.json

## MembershipDigest.java
- 이 파일을 씀 (1): service:security/listaccess/ TeamTree.java

## PolicyPushdown.java
- 이 파일을 씀 (6): service:search/ SearchPolicyRenderer.java; service:search/security/ RBACConditionEvaluator.java, SearchPolicyPushdown.java; service:security/listaccess/ FusekiPolicyAstRenderer.java, ListAccess.java, SqlRowFilterRenderer.java
- 이 파일이 씀 (2): service:security/listaccess/ PushdownPlan.java, RowPredicate.java

## PolicyPushdownCache.java
- 이 파일을 씀 (7): service:/ OpenMetadataApplication.java; service:search/elasticsearch/ ElasticRbacQueries.java; service:search/opensearch/ OpenSearchRbacQueries.java, OpenSearchSearchManager.java; service:search/security/ RBACConditionEvaluator.java; service:search/vector/ VectorSearchRbacFilter.java; service:security/listaccess/ ListAccess.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:config/ CacheConfiguration.java; service:security/ ImpersonationContext.java; service:security/listaccess/ TeamPolicySnapshot.java; service:security/policyevaluator/ ServiceAttributeResolver.java, SubjectCache.java, SubjectContext.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## PolicyRules.java
- 이 파일을 씀 (5): service:search/security/ RBACConditionEvaluator.java; service:security/listaccess/ Caller.java, ConditionTranslator.java, RowFilterCompiler.java, SubjectCaller.java
- 이 파일이 씀 (2): service:/ Entity.java; service:security/policyevaluator/ CompiledRule.java

## PushdownPlan.java
- 이 파일을 씀 (8): service:rdf/storage/ JenaFusekiStorage.java; service:search/ SearchPolicyRenderer.java; service:search/security/ RBACConditionEvaluator.java, SearchPolicyPushdown.java; service:security/listaccess/ FusekiPolicyAstRenderer.java, ListAccess.java, PolicyPushdown.java, SqlRowFilterRenderer.java

## RowCoverage.java
- 이 파일을 씀 (2): service:security/listaccess/ RowFilterCompiler.java, SqlRowFilterRenderer.java
- 이 파일이 씀 (4): service:/ Entity.java; service:security/listaccess/ RowPredicate.java, RowStorage.java, ValueSource.java

## RowFilter.java
- 이 파일을 씀 (4): service:search/security/ RBACConditionEvaluator.java; service:security/listaccess/ CallerScope.java, ListAccess.java, RowFilterCompiler.java
- 이 파일이 씀 (1): service:security/listaccess/ RowPredicate.java

## RowFilterCompiler.java
- 이 파일을 씀 (2): service:search/security/ RBACConditionEvaluator.java; service:security/listaccess/ ListAccess.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:security/ DefaultAuthorizer.java; service:security/listaccess/ Caller.java, ConditionTranslator.java, ListTarget.java, PolicyRules.java, RowCoverage.java, RowFilter.java, RowPredicate.java, TeamDenies.java, TeamTree.java; service:security/policyevaluator/ CompiledRule.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json, rule.json

## RowPredicate.java
- 이 파일을 씀 (17): service:search/ ReadPolicy.java, ReadPolicyFactory.java, SearchPolicyRenderer.java; service:search/elasticsearch/ ElasticSearchSearchManager.java; service:search/opensearch/ OpenSearchSearchManager.java; service:search/security/ DataInsightSnapshotPolicy.java, IndexFieldPresence.java, RBACConditionEvaluator.java, SearchPolicyPushdown.java; service:security/listaccess/ CallerScope.java, ConditionTranslator.java, FusekiPolicyAstRenderer.java, PolicyPushdown.java, RowCoverage.java, RowFilter.java, RowFilterCompiler.java, SqlRowFilterRenderer.java
- 이 파일이 씀 (2): service:security/listaccess/ TeamTree.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemoryStatus.json

## RowStorage.java
- 이 파일을 씀 (7): service:security/listaccess/ CallerScope.java, ListAccess.java, ListTarget.java, RowCoverage.java, RowStorages.java, SqlRowFilterRenderer.java, ValueSource.java
- 이 파일이 씀 (1): service:security/listaccess/ ValueSource.java

## RowStorages.java
- 이 파일을 씀 (1): service:security/listaccess/ ListAccess.java
- 이 파일이 씀 (5): service:/ Entity.java; service:jdbi3/ EntityDAO.java, EntityRepository.java; service:security/listaccess/ RowStorage.java, ValueSource.java

## SqlRowFilterRenderer.java
- 이 파일을 씀 (1): service:security/listaccess/ CallerScope.java
- 이 파일이 씀 (9): service:/ Entity.java; service:resources/databases/ DatasourceConfig.java; service:security/listaccess/ PolicyPushdown.java, PushdownPlan.java, RowCoverage.java, RowPredicate.java, RowStorage.java, ValueSource.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (1): schema:type/ entityRelationship.json

## SubjectCaller.java
- 이 파일을 씀 (1): service:security/listaccess/ ListAccess.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ ImpersonationContext.java; service:security/listaccess/ Caller.java, PolicyRules.java; service:security/policyevaluator/ SubjectCache.java, SubjectContext.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## TeamDenies.java
- 이 파일을 씀 (4): service:search/security/ RBACConditionEvaluator.java; service:security/listaccess/ ListAccess.java, RowFilterCompiler.java, TeamPolicySnapshot.java
- 이 파일이 씀 (1): service:security/policyevaluator/ CompiledRule.java

## TeamPolicySnapshot.java
- 이 파일을 씀 (2): service:security/listaccess/ ListAccess.java, PolicyPushdownCache.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:security/listaccess/ TeamDenies.java, TeamTree.java; service:security/policyevaluator/ CompiledRule.java, SubjectCache.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:entity/policies/ policy.json; schema:entity/policies/accessControl/ rule.json; schema:type/ entityReference.json, entityRelationship.json, include.json

## TeamTree.java
- 이 파일을 씀 (6): service:search/security/ RBACConditionEvaluator.java; service:security/listaccess/ ConditionTranslator.java, ListAccess.java, RowFilterCompiler.java, RowPredicate.java, TeamPolicySnapshot.java
- 이 파일이 씀 (1): service:security/listaccess/ MembershipDigest.java

## ValueSource.java
- 이 파일을 씀 (4): service:security/listaccess/ RowCoverage.java, RowStorage.java, RowStorages.java, SqlRowFilterRenderer.java
- 이 파일이 씀 (1): service:security/listaccess/ RowStorage.java
