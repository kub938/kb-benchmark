# openmetadata-service/src/main/java/org/openmetadata/service/resources/context

컨텍스트 메모리 REST API. ContextMemoryResource 가 메모리 목록과 검색 기반 조회를 처리하고, ContextMemoryVisibility 가 소유자·공유 대상 기준으로 공개 범위를 검사한다.

## ContextMemoryMapper.java
- 이 파일을 씀 (1): service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/context/ createContextMemory.json; schema:entity/context/ contextMemory.json

## ContextMemoryResource.java
- 이 파일을 씀 (1): service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (18): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextMemoryRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/context/ ContextMemoryMapper.java, ContextMemoryVisibility.java; service:search/ SearchListFilter.java, SearchSortFilter.java; service:security/ AuthRequest.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (7): schema:api/context/ createContextMemory.json; schema:api/data/ restoreEntity.json; schema:entity/context/ contextMemory.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ user.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ contextMemoryAPI.ts

## ContextMemoryVisibility.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CompanyContextTool.java; service:aicontext/ AIContextBuilder.java; service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json; schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json
