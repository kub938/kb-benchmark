# openmetadata-service/src/main/java/org/openmetadata/service/resources/searchindex

(설명 없음)

## SearchIndexMapper.java
- 이 파일을 씀 (1): service:resources/searchindex/ SearchIndexResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createSearchIndex.json; schema:entity/data/ searchIndex.json

## SearchIndexResource.java
- 이 파일을 씀 (1): service:jdbi3/ SearchIndexRepository.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, SearchIndexRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/searchindex/ SearchIndexMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/ voteRequest.json; schema:api/data/ createSearchIndex.json, restoreEntity.json; schema:entity/data/ searchIndex.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (1): ui:rest/ SearchIndexAPI.ts
