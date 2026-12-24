# openmetadata-service/src/main/java/org/openmetadata/service/resources/query

쿼리 REST API. QueryResource 가 저장된 쿼리의 목록·조회·생성·수정·팔로워를 처리하고 QueryCostResource 가 쿼리 비용 기록과 집계를 제공한다.

## QueryCostRecordMapper.java
- 이 파일을 씀 (1): service:resources/query/ QueryCostResource.java
- 이 파일이 씀 (2): service:/ Entity.java; service:mapper/ EntityTimeSeriesMapper.java
- 쓰는 스키마 (5): schema:api/data/ createQueryCostRecord.json; schema:entity/data/ query.json, queryCostRecord.json; schema:entity/teams/ user.json; schema:type/ include.json

## QueryCostResource.java
- 이 파일을 씀 (1): service:jdbi3/ QueryCostRepository.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, QueryCostRepository.java; service:resources/ Collection.java, EntityTimeSeriesResource.java; service:resources/query/ QueryCostRecordMapper.java; service:security/ Authorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java
- 쓰는 스키마 (5): schema:api/data/ createQueryCostRecord.json; schema:entity/data/ queryCostRecord.json, queryCostSearchResult.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json

## QueryMapper.java
- 이 파일을 씀 (1): service:resources/query/ QueryResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (3): schema:api/data/ createQuery.json; schema:entity/data/ query.json; schema:type/ votes.json

## QueryResource.java
- 이 파일을 씀 (1): service:jdbi3/ QueryRepository.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ListFilter.java, QueryRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/query/ QueryMapper.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java; service:util/ EntityUtil.java, JsonPatchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (11): schema:api/ voteRequest.json; schema:api/data/ createQuery.json, restoreEntity.json; schema:entity/data/ query.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkOperationResult.json, changeEvent.json, changeSummaryMap.json, entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ queryAPI.ts
