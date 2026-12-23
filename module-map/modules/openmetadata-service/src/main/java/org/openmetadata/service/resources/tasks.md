# openmetadata-service/src/main/java/org/openmetadata/service/resources/tasks

(설명 없음)

## TaskResource.java
- 이 파일이 씀 (26): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, ResourceRegistry.java; service:exception/ BadRequestException.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, ListFilter.java, TaskRepository.java, UserRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/feeds/ MessageParser.java; service:security/ AuthorizationException.java, Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java, TaskResourceContext.java; service:tasks/ TaskWorkflowLifecycleResolver.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (14): schema:api/tasks/ bulkTaskOperation.json, createTask.json, createTaskComment.json, resolveTask.json, taskCount.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/tasks/ task.json; schema:entity/teams/ user.json; schema:type/ bulkTaskOperationResult.json, changeEventType.json, dataAccessRequestPayload.json, entityHistory.json, entityReference.json, include.json
- API (2): ui:rest/ suggestionsAPI.ts, tasksAPI.ts
