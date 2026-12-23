# openmetadata-service/src/main/java/org/openmetadata/service/resources/tasks

작업(Task)을 관리하는 REST API. TaskResource 가 목록, 개수, 내게 할당·소유·생성한 작업, 데이터 접근 요청, 버전을 조회하고 생성, 수정, 해결을 처리한다.

## TaskResource.java
- 설명: 작업 REST API. list 가 mentionedUser 등 쿼리 파라미터를 ListFilter 에 담아 listInternal 로 조회하고, /count 의 buildCountFilter 는 view=mentioned 일 때 현재 사용자 FQN 을 mentionedUser 로 넘긴다. SQL 은 ListFilter 가 만든다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일이 씀 (29): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, ResourceRegistry.java; service:exception/ BadRequestException.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, ListFilter.java, TaskRepository.java, UserRepository.java, FeedDAOs.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/feeds/ MessageParser.java; service:security/ AuthRequest.java, AuthorizationException.java, AuthorizationLogic.java, Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java, TaskResourceContext.java; service:tasks/ TaskWorkflowLifecycleResolver.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (14): schema:api/tasks/ bulkTaskOperation.json, createTask.json, createTaskComment.json, resolveTask.json, taskCount.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/tasks/ task.json; schema:entity/teams/ user.json; schema:type/ bulkTaskOperationResult.json, changeEventType.json, dataAccessRequestPayload.json, entityHistory.json, entityReference.json, include.json
- API (2): ui:rest/ suggestionsAPI.ts, tasksAPI.ts
