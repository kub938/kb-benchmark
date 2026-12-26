# openmetadata-service/src/main/java/org/openmetadata/service/context/center

Context Center 의 파일과 문서에서 지식 조각(ContextMemory)을 추출하는 서비스. ContextMemoryExtractor, ContextMemoryReconciler, 중복 탐지와 출처 공개 범위 처리를 맡는다.

## AiProvider.java
- 이 파일을 씀 (7): service:context/center/ AiProviderHolder.java, LlmAiProvider.java, ContextFileProcessingService.java, MemoryGlossaryDerivationQueue.java, PageContextProcessingEngine.java, PageContextProcessingEngineHolder.java; service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (4): service:context/center/ DocumentMemoryExtractor.java, MemoryGlossaryDeriver.java; service:llm/ LLMClientHolder.java, LLMCompletionClient.java
- 쓰는 스키마 (1): schema:api/context/ extractionAvailability.json

## AiProviderHolder.java
- 이 파일을 씀 (7): service:context/center/ ContextFileProcessingService.java, ExtractionRequests.java, MemoryGlossaryDerivationQueue.java, PageContextProcessingEngine.java, PageContextProcessingEngineHolder.java; service:jdbi3/ KnowledgePageRepository.java; service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:clients/llm/ LlmConfigHolder.java; service:context/center/ AiProvider.java, LlmAiProvider.java
- 쓰는 스키마 (2): schema:api/context/ extractionAvailability.json; schema:configuration/ llmConfiguration.json

## ArchivedWithSources.java
- 이 파일을 씀 (3): service:context/center/ MemorySourceLifecycle.java; service:context/review/ MemoryConflictResolution.java; service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (2): service:jdbi3/ CollectionDAO.java, CoreRelationshipDAOs.java

## ContextFilePassageService.java
- 이 파일을 씀 (1): service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ ContextFileRepository.java; service:resources/drive/ ContextFileVisibility.java; service:search/ SearchRepository.java; service:search/vector/ VectorDocBuilder.java, VectorIndexService.java; service:search/vector/client/ EmbeddingUnavailableException.java; service:search/vector/utils/ TextChunkManager.java; service:security/ DefaultAuthorizer.java
- 쓰는 스키마 (2): schema:api/data/ contextFilePassages.json; schema:entity/data/ contextFile.json

## ContextFileProcessingService.java
- 설명: Context Center 파일의 텍스트 추출과 메모리 추출 job 을 다룬다. queueMemoryJob 이 JobDAO 에 admin 이름으로 job 을 넣고, runMemoryExtractionInternal 이 fileEngine().runExtraction 을 실행해 성공하면 markProcessed, 예외면 recordMemoryFailure 로 Failed 와 오류 메시지를 기록한 뒤 다시 던진다.
- 이 파일을 씀 (2): service:context/center/ ContextMemoryExtractionJobHandler.java; service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (28): service:/ Entity.java; service:context/center/ AiProviderHolder.java, ContextFileTextExtractor.java, ContextMemoryExtractionJobHandler.java, ContextMemoryReconciler.java, ContextProcessingEngine.java, DocumentMemoryExtractor.java, ExtractionRequests.java, FileContextProcessingEngine.java, MemoryExtractionState.java, SemanticMemoryDuplicateFinder.java, AiProvider.java; service:exception/ EntityNotFoundException.java, PreconditionFailedException.java; service:jdbi3/ ContextFileContentRepository.java, ContextFileRepository.java, ContextMemoryRepository.java, ListFilter.java, AssetRepository.java, EntityRepository.java; service:jobs/ GenericBackgroundWorker.java, Interruptions.java, JobDAO.java; service:search/vector/ VectorIndexService.java; service:util/ FreshReadScope.java, PostCommitActionQueue.java, RequestEntityCache.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/context/ extractionAvailability.json; schema:attachments/ asset.json; schema:entity/data/ contextFile.json, contextFileContent.json; schema:type/ include.json

## ContextFileTextExtractor.java
- 이 파일을 씀 (1): service:context/center/ ContextFileProcessingService.java
- 쓰는 스키마 (1): schema:entity/data/ contextFile.json

## ContextMemoryExtractionJobHandler.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:context/center/ ContextFileProcessingService.java, PageContextProcessingEngine.java
- 이 파일이 씀 (9): service:/ Entity.java; service:context/center/ ContextFileProcessingService.java, PageContextProcessingEngine.java, PageContextProcessingEngineHolder.java; service:jdbi3/ ContextFileRepository.java; service:jobs/ BackgroundJobException.java, JobHandler.java; service:util/ RequestEntityCache.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:jobs/ backgroundJob.json

## ContextMemoryExtractor.java
- 설명: 문서 텍스트를 청크로 나눠 LLM 으로 KnowledgePill 을 뽑고 dedupe 한 뒤 toMemory 로 ContextMemory 를 만든다. 메모리의 updatedBy 는 항상 Entity.ADMIN_USER_NAME 이고 owners 는 비워 둔다. ContextProcessingEngine 이 derive 로 호출하고 결과는 ContextMemoryReconciler 로 넘어간다.
- 이 파일을 씀 (2): service:context/center/ LlmAiProvider.java, MemoryCopy.java
- 이 파일이 씀 (7): service:/ Entity.java; service:context/center/ DocumentMemoryExtractor.java, KnowledgePill.java, MemoryTextSimilarity.java; service:llm/ LLMCompletionClient.java, LLMCompletionException.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:type/ entityReference.json

## ContextMemoryReconciler.java
- 설명: 추출된 메모리를 출처의 기존 메모리와 맞춰 생성·갱신·보관·링크 계획(ReconciliationPlan)을 세워 실행한다. planCreate 가 memoryRepository.create 로 새 메모리를 저장하고, 갱신과 삭제는 updateIfCurrent 를 admin 이름으로 부른다. ContextProcessingEngine 이 호출하고 SemanticMemoryDuplicateFinder 로 중복을 찾는다.
- 이 파일을 씀 (6): service:context/center/ ContextFileProcessingService.java, ContextProcessingEngine.java, FileContextProcessingEngine.java, PageContextProcessingEngine.java, PageContextProcessingEngineHolder.java, SemanticMemoryDuplicateFinder.java
- 이 파일이 씀 (8): service:/ Entity.java; service:context/center/ DuplicateMatch.java, MemoryReviewHolds.java, MemoryTextSimilarity.java; service:exception/ PreconditionFailedException.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:type/ entityReference.json

## ContextProcessingEngine.java
- 설명: 출처 하나의 메모리 추출 파이프라인 추상 클래스. runExtraction 이 해시가 같으면 건너뛰고 아니면 extractor.derive 후 reconciler.reconcile 로 저장하며 통계를 기록한다. lastEditorOf 는 출처의 updatedBy 가 없으면 admin 을 쓴다. FileContextProcessingEngine 과 PageContextProcessingEngine 이 상속한다. 예외는 그대로 전파한다.
- 이 파일을 씀 (4): service:context/center/ ContextFileProcessingService.java, ExtractionRequests.java, FileContextProcessingEngine.java, PageContextProcessingEngine.java
- 이 파일이 씀 (7): service:/ Entity.java; service:context/center/ ContextMemoryReconciler.java, DocumentMemoryExtractor.java; service:exception/ PreconditionFailedException.java; service:llm/ LLMCompletionException.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json; schema:entity/data/ contextFile.json; schema:type/ entityReference.json

## DocumentMemoryExtractor.java
- 이 파일을 씀 (8): service:context/center/ AiProvider.java, ContextFileProcessingService.java, ContextMemoryExtractor.java, ContextProcessingEngine.java, FileContextProcessingEngine.java, LlmAiProvider.java, PageContextProcessingEngine.java, PageContextProcessingEngineHolder.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ entityReference.json

## DuplicateMatch.java
- 이 파일을 씀 (2): service:context/center/ ContextMemoryReconciler.java, SemanticMemoryDuplicateFinder.java
- 쓰는 스키마 (1): schema:entity/context/ contextMemory.json

## ExtractionRequests.java
- 이 파일을 씀 (2): service:context/center/ ContextFileProcessingService.java, PageContextProcessingEngine.java
- 이 파일이 씀 (2): service:context/center/ AiProviderHolder.java, ContextProcessingEngine.java
- 쓰는 스키마 (1): schema:api/context/ extractionAvailability.json

## FileContextProcessingEngine.java
- 이 파일을 씀 (1): service:context/center/ ContextFileProcessingService.java
- 이 파일이 씀 (9): service:/ Entity.java; service:context/center/ ContextMemoryReconciler.java, ContextProcessingEngine.java, DocumentMemoryExtractor.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextFileRepository.java, EntityRepository.java; service:resources/drive/ ContextFileVisibility.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json; schema:entity/data/ contextFile.json, contextFileContent.json; schema:type/ include.json

## KnowledgePill.java
- 이 파일을 씀 (1): service:context/center/ ContextMemoryExtractor.java

## LlmAiProvider.java
- 이 파일을 씀 (1): service:context/center/ AiProviderHolder.java
- 이 파일이 씀 (4): service:context/center/ AiProvider.java, ContextMemoryExtractor.java, DocumentMemoryExtractor.java; service:llm/ LLMClientHolder.java

## MemoryCopy.java
- 이 파일을 씀 (1): service:context/center/ MemorySourceLifecycle.java
- 이 파일이 씀 (3): service:/ Entity.java; service:context/center/ ContextMemoryExtractor.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:type/ entityReference.json

## MemoryDerivations.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ContextMemoryRepository.java, CoreRelationshipDAOs.java, EntityRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/context/ contextMemory.json, memoryDerivation.json; schema:type/ entityReference.json, entityRelationship.json, include.json

## MemoryExtractionState.java
- 이 파일을 씀 (7): service:context/center/ ContextFileProcessingService.java, PageContextProcessingEngine.java; service:jdbi3/ ContextFileRepository.java, KnowledgePageRepository.java; service:resources/drive/ ContextFileResource.java; service:resources/knowledge/ KnowledgePageResource.java; service:search/indexes/ ContextFileIndex.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:context/center/ PageContextProcessingEngine.java
- 쓰는 스키마 (2): schema:entity/data/ contextFile.json, page.json

## MemoryGlossaryDerivationJobHandler.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:context/center/ MemoryGlossaryDerivationQueue.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ MemoryGlossaryDerivationQueue.java, MemoryGlossaryDeriver.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; service:jobs/ BackgroundJobException.java, JobDAO.java, JobHandler.java; service:util/ FreshReadScope.java, RequestEntityCache.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json; schema:jobs/ backgroundJob.json; schema:type/ entityReference.json, include.json

## MemoryGlossaryDerivationQueue.java
- 이 파일을 씀 (2): service:context/center/ MemoryGlossaryDerivationJobHandler.java; service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ AiProviderHolder.java, MemoryGlossaryDerivationJobHandler.java, MemoryGlossaryDeriver.java, AiProvider.java; service:jobs/ GenericBackgroundWorker.java, JobDAO.java; service:llm/ LLMClientHolder.java; service:util/ PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:type/ entityReference.json

## MemoryGlossaryDeriver.java
- 이 파일을 씀 (3): service:context/center/ AiProvider.java, MemoryGlossaryDerivationJobHandler.java, MemoryGlossaryDerivationQueue.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ entityReference.json

## MemoryLinkWrites.java
- 이 파일을 씀 (1): service:context/center/ MemorySourceLifecycle.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ MemoryRelinking.java; service:exception/ PreconditionFailedException.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/context/ contextMemory.json; schema:type/ entityReference.json, include.json

## MemoryRelinking.java
- 이 파일을 씀 (2): service:context/center/ MemoryLinkWrites.java; service:jdbi3/ ContextMemoryRepository.java
- 이 파일이 씀 (1): service:/ Entity.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:type/ entityReference.json

## MemoryReviewHolds.java
- 이 파일을 씀 (4): service:context/center/ ContextMemoryReconciler.java, MemorySourceLifecycle.java, SemanticMemoryDuplicateFinder.java; service:context/review/ ExtractedMemoryApprover.java
- 이 파일이 씀 (2): service:context/center/ MemoryTextSimilarity.java; service:resources/context/ ContextMemoryWriteAccess.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json, contextMemoryStatus.json

## MemorySourceDisclosure.java
- 이 파일을 씀 (5): service:context/center/ MemorySourceLifecycle.java, SemanticMemoryDuplicateFinder.java, SourceReaders.java; service:jdbi3/ ContextMemoryRepository.java; service:search/indexes/ ContextMemoryIndex.java
- 이 파일이 씀 (3): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:resources/drive/ ContextFileVisibility.java
- 쓰는 스키마 (3): schema:entity/data/ contextFile.json; schema:type/ entityReference.json, include.json

## MemorySourceLifecycle.java
- 이 파일을 씀 (4): service:context/center/ MemorySourceSharing.java; service:jdbi3/ ContextFileRepository.java, ContextMemoryRepository.java, KnowledgePageRepository.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ ArchivedWithSources.java, MemoryCopy.java, MemoryLinkWrites.java, MemoryReviewHolds.java, MemorySourceDisclosure.java, SourceReaders.java; service:jdbi3/ CollectionDAO.java, ContextMemoryRepository.java, EntityRepository.java; service:resources/context/ ContextMemoryWriteAccess.java; service:util/ FreshReadScope.java, PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/data/ contextFile.json; schema:type/ entityReference.json, entityRelationship.json, include.json

## MemorySourceSharing.java
- 이 파일을 씀 (1): service:jdbi3/ ContextFileRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:context/center/ MemorySourceLifecycle.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java
- 쓰는 스키마 (4): schema:entity/data/ contextFile.json; schema:type/ entityReference.json, entityRelationship.json, include.json

## MemoryTextSimilarity.java
- 이 파일을 씀 (3): service:context/center/ ContextMemoryExtractor.java, ContextMemoryReconciler.java, MemoryReviewHolds.java

## PageContextProcessingEngine.java
- 설명: Knowledge Center 문서(Page, ARTICLE)용 추출 엔진. schedule/submit 이 정지 시간(quiet period) 뒤 실행되는 job 을 JobDAO 로 큐잉하고, requestExtraction 이 Failed 이거나 한 번도 추출되지 않은 문서를 Queued 로 표시한다. 실제 추출은 ContextProcessingEngine 을 상속해 공유한다.
- 이 파일을 씀 (5): service:context/center/ ContextMemoryExtractionJobHandler.java, MemoryExtractionState.java, PageContextProcessingEngineHolder.java; service:jdbi3/ KnowledgePageRepository.java; service:resources/knowledge/ KnowledgePageResource.java
- 이 파일이 씀 (16): service:/ Entity.java; service:context/center/ AiProviderHolder.java, ContextMemoryExtractionJobHandler.java, ContextMemoryReconciler.java, ContextProcessingEngine.java, DocumentMemoryExtractor.java, ExtractionRequests.java, MemoryExtractionState.java, AiProvider.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ KnowledgePageRepository.java, EntityRepository.java; service:jobs/ BackgroundJobTypes.java, Interruptions.java, JobDAO.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/context/ extractionAvailability.json; schema:entity/context/ contextMemory.json; schema:entity/data/ contextFile.json, page.json; schema:type/ include.json

## PageContextProcessingEngineHolder.java
- 이 파일을 씀 (3): service:context/center/ ContextMemoryExtractionJobHandler.java; service:jdbi3/ KnowledgePageRepository.java; service:resources/knowledge/ KnowledgePageResource.java
- 이 파일이 씀 (8): service:/ Entity.java; service:context/center/ AiProviderHolder.java, ContextMemoryReconciler.java, DocumentMemoryExtractor.java, PageContextProcessingEngine.java, AiProvider.java; service:jdbi3/ ContextMemoryRepository.java, KnowledgePageRepository.java

## SemanticMemoryDuplicateFinder.java
- 이 파일을 씀 (2): service:context/center/ ContextFileProcessingService.java; service:resources/context/ ContextMemoryResource.java
- 이 파일이 씀 (18): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ ContextMemoryReconciler.java, DuplicateMatch.java, MemoryReviewHolds.java, MemorySourceDisclosure.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; service:llm/ LLMCompletionClient.java; service:search/ SearchClient.java, SearchRepository.java, SearchResultListMapper.java; service:search/indexes/ ContextMemoryIndex.java; service:search/vector/ VectorIndexService.java; service:search/vector/utils/ DTOs.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/context/ contextMemory.json, contextMemoryStatus.json; schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## SourceReaders.java
- 이 파일을 씀 (1): service:context/center/ MemorySourceLifecycle.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/center/ MemorySourceDisclosure.java; service:resources/drive/ ContextFileVisibility.java
- 쓰는 스키마 (4): schema:entity/context/ contextMemory.json; schema:entity/data/ contextFile.json; schema:type/ entityReference.json, include.json
