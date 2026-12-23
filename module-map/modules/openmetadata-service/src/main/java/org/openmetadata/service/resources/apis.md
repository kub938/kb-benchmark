# openmetadata-service/src/main/java/org/openmetadata/service/resources/apis

(설명 없음)

## APICollectionMapper.java
- 이 파일을 씀 (1): service:resources/apis/ APICollectionResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createAPICollection.json; schema:entity/data/ apiCollection.json

## APICollectionResource.java
- 이 파일을 씀 (1): service:jdbi3/ APICollectionRepository.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ APICollectionRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/apis/ APICollectionMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/ voteRequest.json; schema:api/data/ createAPICollection.json, restoreEntity.json; schema:entity/data/ apiCollection.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (1): ui:rest/ apiCollectionsAPI.ts

## APIEndpointMapper.java
- 이 파일을 씀 (1): service:resources/apis/ APIEndpointResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createAPIEndpoint.json; schema:entity/data/ apiEndpoint.json

## APIEndpointResource.java
- 이 파일을 씀 (1): service:jdbi3/ APIEndpointRepository.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ APIEndpointRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/apis/ APIEndpointMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (8): schema:api/ voteRequest.json; schema:api/data/ createAPIEndpoint.json, restoreEntity.json; schema:entity/data/ apiEndpoint.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (1): ui:rest/ apiEndpointsAPI.ts
