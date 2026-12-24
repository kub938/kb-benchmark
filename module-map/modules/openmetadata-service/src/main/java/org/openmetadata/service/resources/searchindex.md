# openmetadata-service/src/main/java/org/openmetadata/service/resources/searchindex

검색 인덱스 엔티티 REST API. SearchIndexResource 가 SearchIndex 의 목록·조회·일괄 생성과 갱신·오래된 항목 삭제·설명 수정을 처리하고 Mapper 가 변환한다.

## SearchIndexMapper.java
- 이 파일을 씀 (1): service:resources/searchindex/ SearchIndexResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createSearchIndex.json; schema:entity/data/ searchIndex.json

## SearchIndexResource.java
- 이 파일을 씀 (1): service:jdbi3/ SearchIndexRepository.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, SearchIndexRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/searchindex/ SearchIndexMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ FieldInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/ voteRequest.json; schema:api/data/ createSearchIndex.json, restoreEntity.json; schema:entity/data/ searchIndex.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (1): ui:rest/ SearchIndexAPI.ts
