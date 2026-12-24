# openmetadata-service/src/main/java/org/openmetadata/service/resources/apis

API 컬렉션(APICollectionResource)과 API 엔드포인트(APIEndpointResource)를 다루는 REST API. 목록·조회·일괄 생성과 갱신, 오래된 항목 삭제(deleteStale)를 제공한다.

## APICollectionMapper.java
- 이 파일을 씀 (1): service:resources/apis/ APICollectionResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createAPICollection.json; schema:entity/data/ apiCollection.json

## APICollectionResource.java
- 이 파일을 씀 (1): service:jdbi3/ APICollectionRepository.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ APICollectionRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/apis/ APICollectionMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/ voteRequest.json; schema:api/data/ createAPICollection.json, restoreEntity.json; schema:entity/data/ apiCollection.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (1): ui:rest/ apiCollectionsAPI.ts

## APIEndpointMapper.java
- 이 파일을 씀 (1): service:resources/apis/ APIEndpointResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createAPIEndpoint.json; schema:entity/data/ apiEndpoint.json

## APIEndpointResource.java
- 이 파일을 씀 (1): service:jdbi3/ APIEndpointRepository.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ APIEndpointRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/apis/ APIEndpointMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ FieldInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (8): schema:api/ voteRequest.json; schema:api/data/ createAPIEndpoint.json, restoreEntity.json; schema:entity/data/ apiEndpoint.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (1): ui:rest/ apiEndpointsAPI.ts
