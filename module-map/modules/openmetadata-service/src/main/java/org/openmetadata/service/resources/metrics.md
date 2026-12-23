# openmetadata-service/src/main/java/org/openmetadata/service/resources/metrics

메트릭 REST API. MetricResource 가 메트릭 CRUD와 계층, 자산 목록을, MetricGroupResource 가 메트릭 그룹과 구성원 추가를 제공한다.

## MetricGroupMapper.java
- 이 파일을 씀 (1): service:resources/metrics/ MetricGroupResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (3): schema:api/data/ createMetricGroup.json; schema:entity/data/ metricGroup.json; schema:type/ entityReference.json

## MetricGroupResource.java
- 이 파일을 씀 (1): service:jdbi3/ MetricGroupRepository.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ListFilter.java, MetricGroupRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/metrics/ MetricGroupMapper.java, MetricResource.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (12): schema:api/ bulkAssets.json; schema:api/data/ createMetricGroup.json, restoreEntity.json; schema:entity/data/ metric.json, metricGroup.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ basic.json, bulkOperationResult.json, changeSummaryMap.json, entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ metricGroupsAPI.ts

## MetricMapper.java
- 이 파일을 씀 (1): service:resources/metrics/ MetricResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createMetric.json; schema:entity/data/ metric.json

## MetricResource.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ MetricRelationVisibility.java; service:jdbi3/ MetricRepository.java; service:resources/metrics/ MetricGroupResource.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ListFilter.java, MetricRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/metrics/ MetricMapper.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ CSVExportResponse.java, EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (18): schema:api/ bulkAssets.json, voteRequest.json; schema:api/data/ createMetric.json, metricHierarchyContext.json, metricHierarchyItem.json, metricObservability.json, restoreEntity.json; schema:entity/data/ metric.json; schema:entity/policies/accessControl/ resourceDescriptor.json, resourcePermission.json; schema:type/ basic.json, bulkOperationResult.json, changeEvent.json, changeSummaryMap.json, csvImportResult.json, entityHistory.json, entityReference.json, include.json
- API (3): ui:rest/ csvAPI.ts, metricTabsAPI.ts, metricsAPI.ts
