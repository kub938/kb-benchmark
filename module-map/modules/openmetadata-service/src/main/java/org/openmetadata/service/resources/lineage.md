# openmetadata-service/src/main/java/org/openmetadata/service/resources/lineage

리니지 REST API. LineageResource 가 리니지 조회, 장면, 엣지 추가를 제공하고, LineageEdgeAccess 가 엣지 양끝 권한을 확인하며, OpenLineageResource 가 OpenLineage 이벤트를 받는다.

## LineageEdgeAccess.java
- 이 파일을 씀 (1): service:resources/lineage/ LineageResource.java
- 이 파일이 씀 (12): service:/ Entity.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ EntityRepository.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, include.json

## LineageResource.java
- 이 파일이 씀 (26): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:csv/ CsvAsyncJob.java, CsvAsyncJobArgs.java, CsvAsyncJobManager.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ LineageRepository.java; service:lineage/ LineageHydrator.java, LineagePermissionFilter.java, LineageSceneResolver.java; service:resources/ Collection.java; service:resources/lineage/ LineageEdgeAccess.java; service:search/ SearchAccessDecision.java, SearchRepository.java, SearchUtils.java; service:search/lineage/ AbstractLineageGraphBuilder.java, SearchHitLineageFilter.java, SearchLineagePermissionFilter.java; service:security/ Authorizer.java, DefaultAuthorizer.java, ImpersonationContext.java; service:security/mask/ TestCaseSearchMasker.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; service:util/ CSVExportResponse.java
- 쓰는 스키마 (15): schema:api/lineage/ addLineage.json, entityCountLineageRequest.json, hydrateLineageRequest.json, hydrateLineageResponse.json, lineageAggregationRequest.json, lineageDirection.json, lineagePaginationInfo.json, lineageScene.json, searchLineageRequest.json, searchLineageResult.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:search/ aggregationRequest.json; schema:type/ entityLineage.json, entityReference.json, include.json
- API (2): ui:rest/ lineageAPI.ts, miscAPI.ts

## OpenLineageResource.java
- 이 파일이 씀 (15): service:/ Entity.java; service:jdbi3/ LineageRepository.java; service:limits/ Limits.java; service:openlineage/ OpenLineageEntityCreator.java, OpenLineageEntityResolver.java, OpenLineageEventPlan.java, OpenLineageMapper.java, OpenLineageResponses.java; service:resources/ Collection.java; service:resources/settings/ SettingsCache.java; service:security/ Authorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (8): schema:api/lineage/ addLineage.json; schema:api/lineage/openlineage/ openLineageBatchRequest.json, openLineageResponse.json, openLineageRunEvent.json; schema:configuration/ openLineageSettings.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:settings/ settings.json; schema:type/ entityReference.json
