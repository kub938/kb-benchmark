# openmetadata-service/src/main/java/org/openmetadata/service/context/center

Context Center 지식 조각 추출. ContextFileProcessingService 가 업로드 파일 텍스트를 뽑고 ContextMemoryExtractor 와 ContextMemoryReconciler 가 LLM 으로 메모리를 만들어 정리한다.

## AiProvider.java
- 이 파일을 씀 (5): service:context/center/ AiProviderHolder.java, LlmAiProvider.java, ContextFileProcessingService.java, MemoryGlossaryDerivationQueue.java, PageContextProcessingEngineHolder.java
- 이 파일이 씀 (2): service:context/center/ DocumentMemoryExtractor.java, MemoryGlossaryDeriver.java

## AiProviderHolder.java
- 이 파일을 씀 (3): service:context/center/ ContextFileProcessingService.java, MemoryGlossaryDerivationQueue.java, PageContextProcessingEngineHolder.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:clients/llm/ LlmConfigHolder.java; service:context/center/ AiProvider.java, LlmAiProvider.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## ContextFileProcessingService.java
- 이 파일을 씀 (2): service:context/center/ ContextMemoryExtractionJobHandler.java; service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (22): service:/ Entity.java; service:attachments/ AssetService.java, AssetServiceFactory.java; service:context/center/ AiProviderHolder.java, ContextFileTextExtractor.java, ContextMemoryExtractionJobHandler.java, ContextMemoryReconciler.java, DocumentMemoryExtractor.java, FileContextProcessingEngine.java, SemanticMemoryDuplicateFinder.java, AiProvider.java; service:exception/ PreconditionFailedException.java; service:jdbi3/ ContextFileContentRepository.java, ContextFileRepository.java, ContextMemoryRepository.java, ListFilter.java, AssetRepository.java, EntityRepository.java; service:jobs/ JobDAO.java; service:llm/ LLMClientHolder.java; service:util/ RequestEntityCache.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:attachments/ asset.json; schema:entity/data/ contextFile.json, contextFileContent.json; schema:type/ include.json

## ContextFileTextExtractor.java
- 이 파일을 씀 (1): service:context/center/ ContextFileProcessingService.java
- 쓰는 스키마 (1): schema:entity/data/ contextFile.json

## ContextMemoryExtractionJobHandler.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:context/center/ ContextFileProcessingService.java, PageContextProcessingEngine.java
- 이 파일이 씀 (9): service:/ Entity.java; service:context/center/ ContextFileProcessingService.java, PageContextProcessingEngine.java, PageContextProcessingEngineHolder.java; service:jdbi3/ ContextFileRepository.java; service:jobs/ BackgroundJobException.java, JobHandler.java; service:util/ RequestEntityCache.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:jobs/ backgroundJob.json

## ContextMemoryExtractor.java
- 이 파일을 씀 (1): service:context/center/ LlmAiProvider.java
- 이 파일이 씀 (6): service:/ Entity.java; service:context/center/ DocumentMemoryExtractor.java, KnowledgePill.java; service:llm/ LLMCompletionClient.java, LLMCompletionException.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:type/ entityReference.json

## ContextMemoryReconciler.java
- 이 파일을 씀 (6): service:context/center/ ContextFileProcessingService.java, ContextProcessingEngine.java, FileContextProcessingEngine.java, PageContextProcessingEngine.java, PageContextProcessingEngineHolder.java, SemanticMemoryDuplicateFinder.java
- 이 파일이 씀 (5): service:/ Entity.java; service:context/center/ MemoryTextSimilarity.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:type/ entityReference.json

## ContextProcessingEngine.java
- 이 파일을 씀 (2): service:context/center/ FileContextProcessingEngine.java, PageContextProcessingEngine.java
- 이 파일이 씀 (3): service:context/center/ ContextMemoryReconciler.java, DocumentMemoryExtractor.java; service:llm/ LLMCompletionException.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json; schema:entity/data/ contextFile.json; schema:type/ entityReference.json

## DocumentMemoryExtractor.java
- 이 파일을 씀 (8): service:context/center/ AiProvider.java, ContextFileProcessingService.java, ContextMemoryExtractor.java, ContextProcessingEngine.java, FileContextProcessingEngine.java, LlmAiProvider.java, PageContextProcessingEngine.java, PageContextProcessingEngineHolder.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ entityReference.json

## FileContextProcessingEngine.java
- 이 파일을 씀 (1): service:context/center/ ContextFileProcessingService.java
- 이 파일이 씀 (9): service:/ Entity.java; service:context/center/ ContextMemoryReconciler.java, ContextProcessingEngine.java, DocumentMemoryExtractor.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextFileRepository.java, EntityRepository.java; service:resources/drive/ ContextFileVisibility.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json; schema:entity/data/ contextFile.json, contextFileContent.json; schema:type/ include.json

## KnowledgePill.java
- 이 파일을 씀 (1): service:context/center/ ContextMemoryExtractor.java

## LlmAiProvider.java
- 이 파일을 씀 (1): service:context/center/ AiProviderHolder.java
- 이 파일이 씀 (4): service:context/center/ AiProvider.java, ContextMemoryExtractor.java, DocumentMemoryExtractor.java; service:llm/ LLMClientHolder.java

## MemoryDerivations.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ContextMemoryRepository.java, CoreRelationshipDAOs.java, EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/context/ contextMemory.json, memoryDerivation.json; schema:type/ entityReference.json, entityRelationship.json, include.json

## MemoryGlossaryDerivationJobHandler.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:context/center/ MemoryGlossaryDerivationQueue.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ MemoryGlossaryDerivationQueue.java, MemoryGlossaryDeriver.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; service:jobs/ BackgroundJobException.java, JobDAO.java, JobHandler.java; service:util/ FreshReadScope.java, RequestEntityCache.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json; schema:jobs/ backgroundJob.json; schema:type/ entityReference.json, include.json

## MemoryGlossaryDerivationQueue.java
- 이 파일을 씀 (2): service:context/center/ MemoryGlossaryDerivationJobHandler.java; service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ AiProviderHolder.java, MemoryGlossaryDerivationJobHandler.java, MemoryGlossaryDeriver.java, AiProvider.java; service:jobs/ JobDAO.java; service:llm/ LLMClientHolder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:type/ entityReference.json

## MemoryGlossaryDeriver.java
- 이 파일을 씀 (3): service:context/center/ AiProvider.java, MemoryGlossaryDerivationJobHandler.java, MemoryGlossaryDerivationQueue.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ entityReference.json

## MemoryTextSimilarity.java
- 이 파일을 씀 (1): service:context/center/ ContextMemoryReconciler.java

## PageContextProcessingEngine.java
- 이 파일을 씀 (3): service:context/center/ ContextMemoryExtractionJobHandler.java, PageContextProcessingEngineHolder.java; service:jdbi3/ KnowledgePageRepository.java
- 이 파일이 씀 (10): service:/ Entity.java; service:context/center/ ContextMemoryExtractionJobHandler.java, ContextMemoryReconciler.java, ContextProcessingEngine.java, DocumentMemoryExtractor.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ KnowledgePageRepository.java, EntityRepository.java; service:jobs/ JobDAO.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/context/ contextMemory.json; schema:entity/data/ contextFile.json, page.json; schema:jobs/ backgroundJob.json; schema:type/ include.json

## PageContextProcessingEngineHolder.java
- 이 파일을 씀 (2): service:context/center/ ContextMemoryExtractionJobHandler.java; service:jdbi3/ KnowledgePageRepository.java
- 이 파일이 씀 (8): service:/ Entity.java; service:context/center/ AiProviderHolder.java, ContextMemoryReconciler.java, DocumentMemoryExtractor.java, PageContextProcessingEngine.java, AiProvider.java; service:jdbi3/ ContextMemoryRepository.java, KnowledgePageRepository.java

## SemanticMemoryDuplicateFinder.java
- 이 파일을 씀 (1): service:context/center/ ContextFileProcessingService.java
- 이 파일이 씀 (12): service:/ Entity.java; service:context/center/ ContextMemoryReconciler.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; service:llm/ LLMCompletionClient.java; service:search/ SearchRepository.java, SearchResultListMapper.java; service:search/vector/ VectorIndexService.java; service:search/vector/utils/ DTOs.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/teams/ user.json; schema:search/ searchRequest.json; schema:type/ include.json
