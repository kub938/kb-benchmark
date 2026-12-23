# openmetadata-service/src/main/java/org/openmetadata/service/lineage

리니지 장면(Lineage Scene) 구성. LineageSceneResolver 와 Loader, Query, Mapper 가 검색 인덱스로 노드와 엣지를 모으고, LineageHydrator 가 권한에 맞게 걸러 낸다.

## DashboardChartLineageSync.java
- 이 파일을 씀 (1): service:jdbi3/ DashboardRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:jdbi3/ CoreRelationshipDAOs.java, LineageRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/lineage/ addLineage.json; schema:entity/data/ dashboard.json; schema:type/ entityLineage.json, entityReference.json, entityRelationship.json

## LineageEdgePipeline.java
- 이 파일을 씀 (2): service:jdbi3/ LineageRepository.java; service:migration/utils/v210/ LineageEdgePipelineCleanupMigration.java
- 이 파일이 씀 (1): service:/ Entity.java

## LineageGraphPruner.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ ColumnLineageScope.java; service:jdbi3/ LineageRepository.java; service:lineage/ LineagePermissionFilter.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (2): schema:type/ entityLineage.json, entityReference.json

## LineageHydrator.java
- 이 파일을 씀 (3): service:lineage/ LineageSceneLoader.java, LineageSceneResolver.java; service:resources/lineage/ LineageResource.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java; service:security/ Authorizer.java, ViewOperations.java, ViewPermissionFilter.java; service:security/policyevaluator/ ResourceContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (7): schema:api/lineage/ esLineageData.json, hydrateLineageRequest.json, hydrateLineageResponse.json, nodeInformation.json, searchLineageResult.json; schema:type/ entityReference.json, include.json

## LineagePermissionFilter.java
- 이 파일을 씀 (5): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetEntityTool.java, GetLineageTool.java, RootCauseAnalysisTool.java; service:aicontext/ AIContextBuilder.java; service:resources/lineage/ LineageResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:lineage/ LineageGraphPruner.java; service:security/ Authorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityLineage.json, entityReference.json

## LineageSceneCache.java
- 이 파일을 씀 (3): service:lineage/ LineageSceneRequest.java, LineageSceneResolver.java; service:util/ LineageUtil.java
- 이 파일이 씀 (1): service:search/lineage/ LineageGraphConfiguration.java
- 쓰는 스키마 (1): schema:api/lineage/ lineageScene.json

## LineageSceneCounts.java
- 이 파일을 씀 (1): service:lineage/ LineageSceneLoader.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:lineage/ LineageSceneMapper.java, LineageSceneQuery.java, LineageSceneRequest.java, LineageSceneSearch.java; service:search/ SearchAggregation.java, SearchAggregationNode.java, SearchRepository.java
- 쓰는 스키마 (4): schema:api/lineage/ lineageScene.json, nodeInformation.json, searchLineageResult.json; schema:tests/ dataQualityReport.json

## LineageSceneEdges.java
- 이 파일을 씀 (3): service:lineage/ LineageSceneGraph.java, LineageSceneLoader.java, LineageSceneResolver.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:lineage/ LineageSceneLoader.java, LineageSceneMapper.java; service:search/ SearchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:api/lineage/ esLineageData.json, lineageScene.json, nodeInformation.json, searchLineageResult.json; schema:type/ entityLineage.json, entityReference.json

## LineageSceneFieldIndex.java
- 이 파일을 씀 (1): service:lineage/ LineageSceneMapper.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:lineage/ LineageSceneMapper.java
- 쓰는 스키마 (1): schema:api/lineage/ lineageScene.json

## LineageSceneGraph.java
- 이 파일을 씀 (1): service:lineage/ LineageSceneResolver.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:lineage/ LineageSceneEdges.java, LineageSceneHierarchy.java, LineageSceneMapper.java
- 쓰는 스키마 (3): schema:api/lineage/ esLineageData.json, lineageScene.json, searchLineageResult.json

## LineageSceneHierarchy.java
- 이 파일을 씀 (3): service:lineage/ LineageSceneGraph.java, LineageSceneLoader.java, LineageSceneResolver.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:lineage/ LineageSceneMapper.java
- 쓰는 스키마 (1): schema:api/lineage/ lineageScene.json

## LineageSceneLoader.java
- 이 파일을 씀 (2): service:lineage/ LineageSceneEdges.java, LineageSceneResolver.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:lineage/ LineageHydrator.java, LineageSceneCounts.java, LineageSceneEdges.java, LineageSceneHierarchy.java, LineageSceneMapper.java, LineageSceneQuery.java, LineageSceneRequest.java, LineageSceneSearch.java, LineageSceneTasks.java; service:search/ SearchClient.java, SearchRepository.java, SearchUtils.java
- 쓰는 스키마 (5): schema:api/lineage/ esLineageData.json, lineageScene.json, nodeInformation.json, searchLineageRequest.json, searchLineageResult.json

## LineageSceneMapper.java
- 이 파일을 씀 (8): service:lineage/ LineageSceneCounts.java, LineageSceneEdges.java, LineageSceneFieldIndex.java, LineageSceneGraph.java, LineageSceneHierarchy.java, LineageSceneLoader.java, LineageSceneResolver.java, LineageSceneSearch.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:lineage/ LineageSceneFieldIndex.java
- 쓰는 스키마 (4): schema:api/lineage/ esLineageData.json, lineageScene.json, nodeInformation.json, searchLineageResult.json

## LineageSceneQuery.java
- 이 파일을 씀 (5): service:lineage/ LineageSceneCounts.java, LineageSceneLoader.java, LineageSceneRequest.java, LineageSceneResolver.java, LineageSceneSearch.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:lineage/ LineageSceneRequest.java, LineageSceneSearch.java; service:search/lineage/ LineageDomainFilter.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## LineageSceneRequest.java
- 이 파일을 씀 (5): service:lineage/ LineageSceneCounts.java, LineageSceneLoader.java, LineageSceneQuery.java, LineageSceneResolver.java, LineageSceneSearch.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:lineage/ LineageSceneCache.java, LineageSceneQuery.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (2): schema:api/lineage/ lineageScene.json; schema:type/ include.json

## LineageSceneResolver.java
- 이 파일을 씀 (1): service:resources/lineage/ LineageResource.java
- 이 파일이 씀 (13): service:/ Entity.java; service:lineage/ LineageHydrator.java, LineageSceneCache.java, LineageSceneEdges.java, LineageSceneGraph.java, LineageSceneHierarchy.java, LineageSceneLoader.java, LineageSceneMapper.java, LineageSceneQuery.java, LineageSceneRequest.java; service:search/ SearchRepository.java; service:search/lineage/ LineageDomainFilter.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (2): schema:api/lineage/ lineageScene.json, searchLineageResult.json

## LineageSceneSearch.java
- 이 파일을 씀 (3): service:lineage/ LineageSceneCounts.java, LineageSceneLoader.java, LineageSceneQuery.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:lineage/ LineageSceneMapper.java, LineageSceneQuery.java, LineageSceneRequest.java; service:search/ SearchClient.java, SearchRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/lineage/ lineageScene.json; schema:search/ searchRequest.json

## LineageSceneTasks.java
- 이 파일을 씀 (1): service:lineage/ LineageSceneLoader.java
- 이 파일이 씀 (1): service:monitoring/ RequestLatencyContext.java
