# openmetadata-service/src/main/java/org/openmetadata/service/resources/context

Context Memory REST API. ContextMemoryResource와 ContextMemoryMapper, 가시성(ContextMemoryVisibility), 앵커 접근 권한, 근거 쿼리 가림 처리, 작성자 쓰기 권한 검사를 맡는다.

## ContextMemoryAnchorAccess.java
- 이 파일을 씀 (2): service:resources/context/ ContextMemoryVisibility.java, ContextMemoryWriteAccess.java
- 이 파일이 씀 (9): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:resources/drive/ ContextFileVisibility.java; service:security/ AuthorizationException.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:entity/data/ contextFile.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json

## ContextMemoryEvidenceAccess.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java; service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextFinderAccess.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json; schema:type/ entityHistory.json, entityReference.json

## ContextMemoryMapper.java
- 이 파일을 씀 (1): service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/context/ createContextMemory.json; schema:entity/context/ contextMemory.json

## ContextMemoryResource.java
- 이 파일을 씀 (1): service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (24): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ MemoryDerivations.java; service:context/outcome/ MemoryOutcomeWriter.java; service:exception/ EntityNotFoundException.java; service:governance/ EntityLifecycle.java; service:jdbi3/ ContextMemoryRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/context/ ContextMemoryEvidenceAccess.java, ContextMemoryMapper.java, ContextMemoryVisibility.java; service:search/ SearchListFilter.java, SearchSortFilter.java; service:security/ AuthRequest.java, AuthorizationException.java, AuthorizationLogic.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (9): schema:api/context/ createContextMemory.json; schema:api/data/ restoreEntity.json; schema:entity/context/ contextMemory.json, contextMemoryStatus.json, memoryDerivation.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ user.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ contextMemoryAPI.ts

## ContextMemoryVisibility.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CompanyContextTool.java; service:aicontext/ AIContextBuilder.java, ConceptContextCatalog.java; service:context/review/ MemoryConflictResolution.java; service:jdbi3/ ContextMemoryRepository.java; service:resources/context/ ContextMemoryResource.java, ContextMemoryWriteAccess.java; service:resources/drive/ ContextFileVisibility.java; service:search/security/ ContextMemorySearchVisibility.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ContextMemoryRepository.java; service:resources/context/ ContextMemoryAnchorAccess.java; service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json; schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## ContextMemoryWriteAccess.java
- 이 파일을 씀 (1): service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextMemoryRepository.java; service:resources/context/ ContextMemoryAnchorAccess.java, ContextMemoryVisibility.java; service:security/ AuthorizationException.java, SecurityUtil.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json; schema:type/ entityReference.json, include.json
