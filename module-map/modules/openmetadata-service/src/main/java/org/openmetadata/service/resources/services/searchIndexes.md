# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/searchIndexes

검색 인덱스 서비스(SearchService)를 관리하는 REST API. SearchServiceResource 가 목록, 버전, 팔로워, 연결 테스트 결과를 처리하고 SearchServiceMapper 가 요청을 엔티티로 바꾼다.

## SearchServiceMapper.java
- 이 파일을 씀 (1): service:resources/services/searchIndexes/ SearchServiceResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/services/ createSearchService.json; schema:entity/services/ searchService.json

## SearchServiceResource.java
- 이 파일을 씀 (1): service:jdbi3/ SearchServiceRepository.java
- 이 파일이 씀 (12): service:/ Entity.java; service:jdbi3/ SearchServiceRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/searchIndexes/ SearchServiceMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java, ResultList.java
- 쓰는 스키마 (9): schema:api/data/ restoreEntity.json; schema:api/services/ createSearchService.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ searchService.json, serviceType.json; schema:entity/services/connections/ testConnectionResult.json; schema:type/ changeEvent.json, entityHistory.json, include.json
