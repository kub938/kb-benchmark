# openmetadata-service/src/main/java/org/openmetadata/service/resources/lineage

리니지 REST API. LineageResource 가 리니지 조회·검색·품질 리니지·내보내기를 처리하고 OpenLineageResource 가 OpenLineage 이벤트를 받아 리니지로 변환한다.

## LineageResource.java
- 이 파일이 씀 (19): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:csv/ CsvAsyncJob.java, CsvAsyncJobArgs.java, CsvAsyncJobManager.java; service:jdbi3/ LineageRepository.java; service:lineage/ LineageHydrator.java, LineagePermissionFilter.java, LineageSceneResolver.java; service:resources/ Collection.java; service:search/ SearchUtils.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java; service:util/ CSVExportResponse.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (14): schema:api/lineage/ addLineage.json, entityCountLineageRequest.json, hydrateLineageRequest.json, hydrateLineageResponse.json, lineageDirection.json, lineagePaginationInfo.json, lineageScene.json, searchLineageRequest.json, searchLineageResult.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityLineage.json, entityReference.json, include.json, tagLabel.json
- API (3): ui:rest/ lineageAPI.ts, metricTabsAPI.ts, miscAPI.ts

## OpenLineageResource.java
- 이 파일이 씀 (15): service:/ Entity.java; service:jdbi3/ LineageRepository.java; service:limits/ Limits.java; service:openlineage/ OpenLineageEntityCreator.java, OpenLineageEntityResolver.java, OpenLineageEventPlan.java, OpenLineageMapper.java, OpenLineageResponses.java; service:resources/ Collection.java; service:resources/settings/ SettingsCache.java; service:security/ Authorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (7): schema:api/lineage/ addLineage.json; schema:api/lineage/openlineage/ openLineageBatchRequest.json, openLineageResponse.json, openLineageRunEvent.json; schema:configuration/ openLineageSettings.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:settings/ settings.json
