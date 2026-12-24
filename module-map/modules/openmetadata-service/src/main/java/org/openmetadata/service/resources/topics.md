# openmetadata-service/src/main/java/org/openmetadata/service/resources/topics

메시징 토픽(Topic)을 관리하는 REST API. TopicResource 가 목록, 조회, 일괄 생성, 오래된 항목 삭제, 설명 수정, 버전을 처리하고 TopicMapper 가 요청을 엔티티로 바꾼다.

## TopicMapper.java
- 이 파일을 씀 (1): service:resources/topics/ TopicResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createTopic.json; schema:entity/data/ topic.json

## TopicResource.java
- 이 파일을 씀 (1): service:jdbi3/ TopicRepository.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, TopicRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/topics/ TopicMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ FieldInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (10): schema:api/ voteRequest.json; schema:api/data/ createTopic.json, restoreEntity.json; schema:entity/data/ topic.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json, schema.json
- API (1): ui:rest/ topicsAPI.ts
