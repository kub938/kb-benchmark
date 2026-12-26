# openmetadata-service/src/main/java/org/openmetadata/service/resources/context

Context Center 메모리 REST 와 접근 제어. ContextMemoryResource 가 메모리 목록과 CRUD 를 제공하고, 가시성, 쓰기 권한, 앵커 자산과 근거 Query 열람 권한에 따라 내용을 가린다.

## ContextMemoryAnchorAccess.java
- 이 파일을 씀 (3): service:resources/context/ ContextMemoryDocumentAccess.java, ContextMemoryVisibility.java, ContextMemoryWriteAccess.java
- 이 파일이 씀 (9): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:resources/drive/ ContextFileVisibility.java; service:security/ AuthorizationException.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:entity/data/ contextFile.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json

## ContextMemoryDocumentAccess.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CompanyContextTool.java; service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:resources/context/ ContextMemoryAnchorAccess.java, ContextMemoryVisibility.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json; schema:type/ entityHistory.json, entityReference.json

## ContextMemoryEvidenceAccess.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java; service:resources/context/ ContextMemoryResource.java; service:search/security/ ContextMemorySearchEvidence.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextFinderAccess.java; service:jdbi3/ EntityDAO.java; service:resources/context/ ContextMemoryVisibility.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json; schema:type/ entityHistory.json, entityReference.json

## ContextMemoryMapper.java
- 이 파일을 씀 (1): service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/context/ createContextMemory.json; schema:entity/context/ contextMemory.json

## ContextMemoryResource.java
- 이 파일을 씀 (2): service:jdbi3/ ContextMemoryRepository.java; service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (30): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ AiProviderHolder.java, MemoryDerivations.java, SemanticMemoryDuplicateFinder.java, AiProvider.java; service:context/outcome/ MemoryOutcomeWriter.java; service:context/review/ ExtractedMemoryApprover.java; service:exception/ EntityNotFoundException.java; service:governance/ EntityLifecycle.java; service:jdbi3/ ContextMemoryRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/context/ ContextMemoryDocumentAccess.java, ContextMemoryEvidenceAccess.java, ContextMemoryMapper.java, ContextMemoryVisibility.java; service:search/ SearchListFilter.java, SearchSortFilter.java; service:security/ AuthRequest.java, AuthorizationException.java, AuthorizationLogic.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (15): schema:api/context/ approveExtractedMemories.json, createContextMemory.json, extractedMemoryApproval.json, extractionAvailability.json; schema:api/data/ restoreEntity.json; schema:entity/context/ contextMemory.json, contextMemoryStatus.json, memoryDerivation.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ user.json; schema:type/ changeEventType.json, entityHistory.json, entityReference.json, include.json, paging.json
- API (1): ui:rest/ contextMemoryAPI.ts

## ContextMemoryVisibility.java
- 이 파일을 씀 (15): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CompanyContextTool.java; service:aicontext/ AIContextBuilder.java, ConceptContextCatalog.java; service:context/review/ ExtractedMemoryApprover.java, MemoryConflictResolution.java; service:jdbi3/ ContextMemoryRepository.java; service:resources/context/ ContextMemoryDocumentAccess.java, ContextMemoryEvidenceAccess.java, ContextMemoryResource.java, ContextMemoryWriteAccess.java; service:resources/drive/ ContextFileVisibility.java; service:search/security/ ContextMemorySearchVisibility.java; service:search/vector/ VectorMemoryAdmission.java, VectorSearchMemoryAccess.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextMemoryRepository.java; service:resources/context/ ContextMemoryAnchorAccess.java, ContextMemoryWriteAccess.java; service:search/security/ ContextMemorySearchVisibility.java; service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (5): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## ContextMemoryWriteAccess.java
- 설명: 메모리 작성 권한 검사 유틸. isPrivilegedWriter 는 이름이 admin 이면 사용자 조회 없이 true 이고 아니면 isAdminOrBot(SubjectContext, 사용자 없음 예외는 삼킴)로 판단한다. requireOwnedByWriter, requireOwnersUnchanged, requireViewableReferences, requireSourceTypeAllowed 가 ContextMemoryRepository 에서 호출된다.
- 이 파일을 씀 (5): service:context/center/ MemoryReviewHolds.java, MemorySourceLifecycle.java; service:context/review/ ExtractedMemoryApprover.java; service:jdbi3/ ContextMemoryRepository.java; service:resources/context/ ContextMemoryVisibility.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextMemoryRepository.java; service:resources/context/ ContextMemoryAnchorAccess.java, ContextMemoryVisibility.java; service:security/ AuthorizationException.java, SecurityUtil.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json; schema:type/ entityReference.json, include.json

## MemoryExtractionAccess.java
- 이 파일을 씀 (2): service:resources/drive/ ContextFileResource.java; service:resources/knowledge/ KnowledgePageResource.java
- 이 파일이 씀 (3): service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
