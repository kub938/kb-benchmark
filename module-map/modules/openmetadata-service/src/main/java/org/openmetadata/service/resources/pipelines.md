# openmetadata-service/src/main/java/org/openmetadata/service/resources/pipelines

파이프라인 REST API. PipelineResource 가 파이프라인의 목록·조회·일괄 생성과 갱신, 실행 상태(PipelineStatus)와 요약 조회, 태스크 목록 페이지 조회(PipelineTaskList, getTasksPaginatedByFQN)를 처리하고 PipelineMapper 가 변환한다.

## PipelineMapper.java
- 이 파일을 씀 (1): service:resources/pipelines/ PipelineResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createPipeline.json; schema:entity/data/ pipeline.json

## PipelineResource.java
- 이 파일을 씀 (1): service:jdbi3/ PipelineRepository.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, PipelineRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/pipelines/ PipelineMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ FieldInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (14): schema:api/ voteRequest.json; schema:api/data/ createPipeline.json, restoreEntity.json; schema:entity/data/ pipeline.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json, pipelineExecutionTrendList.json, pipelineMetrics.json, pipelineObservabilityResponse.json, pipelineRuntimeTrendList.json, pipelineSummary.json
- API (1): ui:rest/ pipelineAPI.ts
