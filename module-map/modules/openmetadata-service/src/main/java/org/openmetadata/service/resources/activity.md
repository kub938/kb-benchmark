# openmetadata-service/src/main/java/org/openmetadata/service/resources/activity

ActivityResource 가 활동 스트림 API 를 제공한다. 엔티티별·사용자별 활동 이벤트, 내 피드와 팔로우 피드, 활동 수, 반응(addReaction)을 다룬다.

## ActivityResource.java
- 설명: 활동 스트림 REST API. authorizeEntityLinkView 가 EntityLink.parse 와 validateEntityLink 로 대상 권한을 확인하되 EntityNotFoundException 은 삼켜 /about 이 빈 목록을 돌려주게 한다. 조회는 ActivityStreamRepository 에 맡긴다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일이 씀 (19): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ActivityStreamRepository.java, ConversationRepository.java; service:resources/ Collection.java; service:resources/feeds/ MessageParser.java; service:security/ AuthorizationException.java, Authorizer.java, DefaultAuthorizer.java, SecurityUtil.java, ViewPermissionFilter.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/feed/ createPost.json; schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversationReply.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ user.json; schema:type/ changeEventType.json, entityReference.json, include.json, reaction.json
- API (1): ui:rest/ activityAPI.ts
