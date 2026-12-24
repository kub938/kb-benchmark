# openmetadata-service/src/main/java/org/openmetadata/service/resources/storages

스토리지 컨테이너(Container)를 관리하는 REST API. ContainerResource 가 목록, 조회, 일괄 생성, 오래된 항목 삭제, 패치, 팔로워를 처리하고 ContainerMapper 가 요청을 엔티티로 바꾼다.

## ContainerMapper.java
- 이 파일을 씀 (1): service:resources/storages/ ContainerResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createContainer.json; schema:entity/data/ container.json

## ContainerResource.java
- 이 파일을 씀 (1): service:jdbi3/ ContainerRepository.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ContainerRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/storages/ ContainerMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ FieldInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (11): schema:api/ voteRequest.json; schema:api/data/ createContainer.json, restoreEntity.json; schema:entity/data/ container.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ storageAPI.ts
