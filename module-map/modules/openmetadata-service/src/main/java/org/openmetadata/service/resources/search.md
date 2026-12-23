# openmetadata-service/src/main/java/org/openmetadata/service/resources/search

(설명 없음)

## SearchReindexResource.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ CollectionDAO.java; service:resources/ Collection.java; service:security/ Authorizer.java
- API (1): ui:rest/ searchAPI.ts

## SearchResource.java
- 이 파일이 씀 (28): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/searchIndex/ OrphanedIndexCleaner.java; service:apps/scheduler/ AppScheduler.java; service:csv/ CsvAsyncJob.java, CsvAsyncJobArgs.java, CsvAsyncJobManager.java; service:exception/ UnhandledServerException.java; service:jdbi3/ CollectionDAO.java, RoleRepository.java; service:monitoring/ LatencyPhase.java; service:resources/ Collection.java; service:search/ IndexManagementClient.java, SearchClient.java, SearchHealthStatus.java, SearchRepository.java, SearchResultCsvExporter.java, SearchUtils.java; service:search/indexes/ SearchIndex.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java; service:util/ AsyncService.java, CSVExportResponse.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java; openmetadata-spec/src/main/java/org/openmetadata/search/ IndexMapping.java
- 쓰는 스키마 (7): schema:api/search/ orphanCleanupResponse.json, previewSearchRequest.json, searchStats.json; schema:search/ aggregationRequest.json, searchRequest.json; schema:type/ entityReference.json, include.json
- API (4): ui:rest/ domainAPI.ts, glossaryAPI.ts, miscAPI.ts, searchAPI.ts

## VectorSearchResource.java
- 이 파일이 씀 (8): service:/ Entity.java; service:resources/ Collection.java; service:search/ SearchUtils.java; service:search/vector/ VectorIndexService.java; service:search/vector/utils/ DTOs.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java
