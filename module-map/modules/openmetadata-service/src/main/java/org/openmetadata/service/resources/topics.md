# openmetadata-service/src/main/java/org/openmetadata/service/resources/topics

(설명 없음)

## TopicMapper.java
- 이 파일을 씀 (1): service:resources/topics/ TopicResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createTopic.json; schema:entity/data/ topic.json

## TopicResource.java
- 이 파일을 씀 (1): service:jdbi3/ TopicRepository.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, TopicRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/topics/ TopicMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/ voteRequest.json; schema:api/data/ createTopic.json, restoreEntity.json; schema:entity/data/ topic.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (1): ui:rest/ topicsAPI.ts
