# openmetadata-service/src/main/java/org/openmetadata/service/resources/context

(설명 없음)

## ContextMemoryMapper.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateContextMemoryTool.java; service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/context/ createContextMemory.json; schema:entity/context/ contextMemory.json

## ContextMemoryResource.java
- 이 파일을 씀 (1): service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (18): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextMemoryRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/context/ ContextMemoryMapper.java, ContextMemoryVisibility.java; service:search/ SearchListFilter.java, SearchSortFilter.java; service:security/ AuthRequest.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (7): schema:api/context/ createContextMemory.json; schema:api/data/ restoreEntity.json; schema:entity/context/ contextMemory.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ user.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ contextMemoryAPI.ts

## ContextMemoryVisibility.java
- 이 파일을 씀 (2): service:aicontext/ AIContextBuilder.java; service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json; schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json
