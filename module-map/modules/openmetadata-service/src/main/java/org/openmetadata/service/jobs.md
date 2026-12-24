# openmetadata-service/src/main/java/org/openmetadata/service/jobs

백그라운드 작업 큐. GenericBackgroundWorker 가 job 을 가져와 JobHandler 로 실행하고, JobDAO 가 background_jobs 를 다루며 BackgroundJobCleanupScheduler 가 오래된 작업을 정리한다.

## BackgroundJobCleanupScheduler.java
- 이 파일이 씀 (3): service:csv/ CsvAsyncJobManager.java; service:jobs/ GenericBackgroundWorker.java, JobDAO.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## BackgroundJobException.java
- 이 파일을 씀 (12): service:context/center/ ContextMemoryExtractionJobHandler.java, MemoryGlossaryDerivationJobHandler.java; service:csv/ CsvImportExportJobHandler.java; service:governance/workflows/inheritance/ InheritedChangeFanOut.java; service:jobs/ EnumCleanupHandler.java, GenericBackgroundWorker.java, JobDAO.java, JobHandler.java, JobHandlerRegistry.java; service:ontology/ OntologyBulkJobHandler.java, OntologyPackInstallJobHandler.java; service:search/ TestCaseResultScopeRefreshJob.java

## BackgroundJobLog.java
- 이 파일을 씀 (2): service:csv/ CsvAsyncJobManager.java; service:jobs/ JobDAO.java

## BackgroundJobTypes.java
- 이 파일을 씀 (9): service:context/center/ PageContextProcessingEngine.java; service:csv/ CsvAsyncJobManager.java; service:governance/workflows/inheritance/ InheritedChangeFanOut.java; service:jdbi3/ TypeRepository.java; service:jobs/ GenericBackgroundWorker.java, JobDAO.java; service:ontology/ OntologyBulkJobManager.java; service:search/ TestCaseResultScopeRefreshJob.java; service:tasks/ DerivedAssigneeRefreshJob.java

## EnumCleanupHandler.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:jdbi3/ TypeRepository.java
- 이 파일이 씀 (6): service:/ TypeRegistry.java; service:jdbi3/ CollectionDAO.java, CoreRelationshipDAOs.java; service:jobs/ BackgroundJobException.java, JobHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:jobs/ backgroundJob.json, enumCleanupArgs.json

## GenericBackgroundWorker.java
- 이 파일을 씀 (8): service:/ OpenMetadataApplication.java; service:context/center/ ContextFileProcessingService.java, MemoryGlossaryDerivationQueue.java; service:csv/ CsvAsyncJobManager.java; service:jobs/ BackgroundJobCleanupScheduler.java, JobDAO.java; service:ontology/ OntologyBulkJobManager.java, OntologyPackInstallJobManager.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jobs/ BackgroundJobException.java, BackgroundJobTypes.java, Interruptions.java, JobDAO.java, JobHandler.java, JobHandlerRegistry.java; service:socket/ WebSocketManager.java; service:util/ FullyQualifiedName.java, PerRequestContextCleaner.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/teams/ user.json; schema:jobs/ backgroundJob.json

## Interruptions.java
- 이 파일을 씀 (4): service:context/center/ ContextFileProcessingService.java, PageContextProcessingEngine.java; service:jobs/ GenericBackgroundWorker.java; service:search/ TestCaseResultScopeRefreshJob.java
- 이 파일이 씀 (1): service:events/consumer/ ServerStopping.java

## JobDAO.java
- 이 파일을 씀 (14): service:/ Entity.java, OpenMetadataApplication.java; service:context/center/ ContextFileProcessingService.java, MemoryGlossaryDerivationJobHandler.java, MemoryGlossaryDerivationQueue.java, PageContextProcessingEngine.java; service:csv/ CsvAsyncJobManager.java; service:jdbi3/ EntityRepository.java, TypeRepository.java; service:jobs/ BackgroundJobCleanupScheduler.java, GenericBackgroundWorker.java; service:ontology/ OntologyBulkJobManager.java, OntologyPackInstallJobManager.java; service:search/ TestCaseResultScopeRefreshJob.java
- 이 파일이 씀 (11): service:jdbi3/locator/ ConnectionAwareSqlQuery.java, ConnectionAwareSqlUpdate.java, ConnectionType.java; service:jobs/ BackgroundJobException.java, BackgroundJobLog.java, BackgroundJobTypes.java, GenericBackgroundWorker.java, JobHandler.java; service:util/ PostCommitActionQueue.java; service:util/jdbi/ BindJson.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:jobs/ backgroundJob.json

## JobHandler.java
- 이 파일을 씀 (12): service:context/center/ ContextMemoryExtractionJobHandler.java, MemoryGlossaryDerivationJobHandler.java; service:csv/ CsvImportExportJobHandler.java; service:governance/workflows/inheritance/ InheritedChangeFanOut.java; service:jobs/ EnumCleanupHandler.java, GenericBackgroundWorker.java, JobDAO.java, JobHandlerRegistry.java; service:ontology/ OntologyBulkJobHandler.java, OntologyPackInstallJobHandler.java; service:search/ TestCaseResultScopeRefreshJob.java; service:tasks/ DerivedAssigneeRefreshJob.java
- 이 파일이 씀 (1): service:jobs/ BackgroundJobException.java
- 쓰는 스키마 (1): schema:jobs/ backgroundJob.json

## JobHandlerRegistry.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:jobs/ GenericBackgroundWorker.java
- 이 파일이 씀 (2): service:jobs/ BackgroundJobException.java, JobHandler.java
- 쓰는 스키마 (1): schema:jobs/ backgroundJob.json
