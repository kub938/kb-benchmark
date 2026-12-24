# openmetadata-service/src/main/java/org/openmetadata/service/resources/search

검색 REST API. SearchResource 가 검색·집계·내보내기·자연어 검색·재색인을 처리하고 VectorSearchResource 가 벡터 검색, SearchReindexResource 가 색인 실패를 조회한다.

## SearchReindexResource.java
- 이 파일이 씀 (5): service:/ Entity.java; service:jdbi3/ CollectionDAO.java, SearchReindexDAOs.java; service:resources/ Collection.java; service:security/ Authorizer.java
- API (1): ui:rest/ searchAPI.ts

## SearchResource.java
- 이 파일이 씀 (39): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/searchIndex/ OrphanedIndexCleaner.java; service:apps/scheduler/ AppScheduler.java; service:cache/ CachedSearchLayer.java; service:csv/ CsvAsyncJob.java, CsvAsyncJobArgs.java, CsvAsyncJobManager.java; service:exception/ UnhandledServerException.java; service:jdbi3/ CollectionDAO.java, RoleRepository.java; service:monitoring/ LatencyPhase.java; service:resources/ Collection.java; service:search/ IndexManagementClient.java, OntologyTermSearch.java, ReadOperation.java, SearchAccessDecision.java, SearchClient.java, SearchGateway.java, SearchHealthStatus.java, SearchRepository.java, SearchResultCsvExporter.java, SearchUtils.java; service:search/indexes/ SearchIndex.java; service:search/lineage/ SearchHitLineageFilter.java; service:search/security/ ContextMemorySearchEvidence.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/listaccess/ AccessScope.java; service:security/mask/ TestCaseSearchMasker.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; service:util/ AsyncService.java, CSVExportResponse.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (8): schema:api/search/ orphanCleanupResponse.json, previewSearchRequest.json, searchStats.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:search/ aggregationRequest.json, searchRequest.json; schema:type/ entityReference.json, include.json
- API (5): ui:rest/ domainAPI.ts, glossaryAPI.ts, miscAPI.ts, searchAPI.ts, topicsAPI.ts

## VectorSearchResource.java
- 이 파일이 씀 (9): service:/ Entity.java; service:resources/ Collection.java; service:search/ SearchUtils.java; service:search/vector/ VectorIndexService.java; service:search/vector/utils/ DTOs.java; service:security/ Authorizer.java, DefaultAuthorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (1): schema:type/ entityReference.json
