# openmetadata-service/src/main/java/org/openmetadata/service/resources/knowledge

지식 페이지 REST API. KnowledgePageResource 가 페이지 목록과 검색 기반 조회, 계층 구조(listHierarchy) 조회, 생성·수정, 메모리 추출 요청(requestExtraction)을 처리하고 KnowledgePageMapper 가 변환한다.

## KnowledgePageMapper.java
- 이 파일을 씀 (1): service:resources/knowledge/ KnowledgePageResource.java
- 이 파일이 씀 (2): service:/ Entity.java; service:mapper/ EntityMapper.java
- 쓰는 스키마 (5): schema:api/data/ createPage.json; schema:entity/data/ page.json; schema:type/ entityReference.json, include.json, votes.json

## KnowledgePageResource.java
- 이 파일을 씀 (1): service:jdbi3/ KnowledgePageRepository.java
- 이 파일이 씀 (23): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ MemoryExtractionState.java, PageContextProcessingEngineHolder.java, PageContextProcessingEngine.java; service:jdbi3/ DaoListFilter.java, KnowledgePageRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/context/ MemoryExtractionAccess.java; service:resources/knowledge/ KnowledgePageMapper.java; service:search/ SearchListFilter.java, SearchSortFilter.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, SubjectContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (11): schema:api/ voteRequest.json; schema:api/data/ createPage.json, restoreEntity.json; schema:entity/data/ page.json, pageHierarchy.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ user.json; schema:type/ changeEvent.json, entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ knowledgeCenterAPI.ts
