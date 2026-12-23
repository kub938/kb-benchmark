# openmetadata-service/src/main/java/org/openmetadata/service/resources/storages

(설명 없음)

## ContainerMapper.java
- 이 파일을 씀 (1): service:resources/storages/ ContainerResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createContainer.json; schema:entity/data/ container.json

## ContainerResource.java
- 이 파일을 씀 (1): service:jdbi3/ ContainerRepository.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ContainerRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/storages/ ContainerMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (11): schema:api/ voteRequest.json; schema:api/data/ createContainer.json, restoreEntity.json; schema:entity/data/ container.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ storageAPI.ts
