# openmetadata-service/src/main/java/org/openmetadata/service/context/center

Context Center 의 파일·페이지 처리. 텍스트를 추출하고 LLM 으로 지식 필(ContextMemory)을 만들며 ContextMemoryReconciler 가 중복과 변경을 정리한다.

## AiProvider.java
- 이 파일을 씀 (4): service:context/center/ AiProviderHolder.java, LlmAiProvider.java, ContextFileProcessingService.java, PageContextProcessingEngineHolder.java
- 이 파일이 씀 (1): service:context/center/ DocumentMemoryExtractor.java

## AiProviderHolder.java
- 이 파일을 씀 (2): service:context/center/ ContextFileProcessingService.java, PageContextProcessingEngineHolder.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:clients/llm/ LlmConfigHolder.java; service:context/center/ AiProvider.java, LlmAiProvider.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## ContextFileProcessingService.java
- 이 파일을 씀 (1): service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (19): service:/ Entity.java; service:attachments/ AssetService.java, AssetServiceFactory.java; service:context/center/ AiProviderHolder.java, ContextFileTextExtractor.java, ContextMemoryReconciler.java, DocumentMemoryExtractor.java, FileContextProcessingEngine.java, AiProvider.java; service:exception/ PreconditionFailedException.java; service:jdbi3/ ContextFileContentRepository.java, ContextFileRepository.java, ContextMemoryRepository.java, ListFilter.java, AssetRepository.java, EntityRepository.java; service:llm/ LLMClientHolder.java; service:util/ RequestEntityCache.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:attachments/ asset.json; schema:entity/data/ contextFile.json, contextFileContent.json; schema:type/ include.json

## ContextFileTextExtractor.java
- 이 파일을 씀 (1): service:context/center/ ContextFileProcessingService.java
- 쓰는 스키마 (1): schema:entity/data/ contextFile.json

## ContextMemoryExtractor.java
- 이 파일을 씀 (1): service:context/center/ LlmAiProvider.java
- 이 파일이 씀 (6): service:/ Entity.java; service:context/center/ DocumentMemoryExtractor.java, KnowledgePill.java; service:llm/ LLMCompletionClient.java, LLMCompletionException.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ entityReference.json

## ContextMemoryReconciler.java
- 이 파일을 씀 (5): service:context/center/ ContextFileProcessingService.java, ContextProcessingEngine.java, FileContextProcessingEngine.java, PageContextProcessingEngine.java, PageContextProcessingEngineHolder.java
- 이 파일이 씀 (7): service:/ Entity.java; service:context/center/ MemoryDuplicateProbe.java, MemoryTextSimilarity.java, SearchMemoryDuplicateProbe.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ entityReference.json

## ContextProcessingEngine.java
- 이 파일을 씀 (2): service:context/center/ FileContextProcessingEngine.java, PageContextProcessingEngine.java
- 이 파일이 씀 (2): service:context/center/ ContextMemoryReconciler.java, DocumentMemoryExtractor.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json; schema:entity/data/ contextFile.json; schema:type/ entityReference.json

## DocumentMemoryExtractor.java
- 이 파일을 씀 (8): service:context/center/ AiProvider.java, ContextFileProcessingService.java, ContextMemoryExtractor.java, ContextProcessingEngine.java, FileContextProcessingEngine.java, LlmAiProvider.java, PageContextProcessingEngine.java, PageContextProcessingEngineHolder.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ entityReference.json

## FileContextProcessingEngine.java
- 이 파일을 씀 (1): service:context/center/ ContextFileProcessingService.java
- 이 파일이 씀 (8): service:/ Entity.java; service:context/center/ ContextMemoryReconciler.java, ContextProcessingEngine.java, DocumentMemoryExtractor.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextFileRepository.java, EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json; schema:entity/data/ contextFile.json, contextFileContent.json; schema:type/ include.json

## KnowledgePill.java
- 이 파일을 씀 (1): service:context/center/ ContextMemoryExtractor.java

## LlmAiProvider.java
- 이 파일을 씀 (1): service:context/center/ AiProviderHolder.java
- 이 파일이 씀 (4): service:context/center/ AiProvider.java, ContextMemoryExtractor.java, DocumentMemoryExtractor.java; service:llm/ LLMClientHolder.java

## MemoryDuplicateProbe.java
- 이 파일을 씀 (2): service:context/center/ ContextMemoryReconciler.java, SearchMemoryDuplicateProbe.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## MemoryTextSimilarity.java
- 이 파일을 씀 (1): service:context/center/ ContextMemoryReconciler.java

## PageContextProcessingEngine.java
- 이 파일을 씀 (2): service:context/center/ PageContextProcessingEngineHolder.java; service:jdbi3/ KnowledgePageRepository.java
- 이 파일이 씀 (8): service:/ Entity.java; service:context/center/ ContextMemoryReconciler.java, ContextProcessingEngine.java, DocumentMemoryExtractor.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ KnowledgePageRepository.java, EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json; schema:entity/data/ contextFile.json, page.json; schema:type/ include.json

## PageContextProcessingEngineHolder.java
- 이 파일을 씀 (1): service:jdbi3/ KnowledgePageRepository.java
- 이 파일이 씀 (8): service:/ Entity.java; service:context/center/ AiProviderHolder.java, ContextMemoryReconciler.java, DocumentMemoryExtractor.java, PageContextProcessingEngine.java, AiProvider.java; service:jdbi3/ ContextMemoryRepository.java, KnowledgePageRepository.java

## SearchMemoryDuplicateProbe.java
- 이 파일을 씀 (1): service:context/center/ ContextMemoryReconciler.java
- 이 파일이 씀 (4): service:/ Entity.java; service:context/center/ MemoryDuplicateProbe.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:search/ searchRequest.json
