# openmetadata-service/src/main/java/org/openmetadata/service/csv

CSV 가져오기와 내보내기 비동기 작업. CsvAsyncJobManager 가 작업을 만들고 CsvImportExportJobHandler 가 실행하며 CsvExportPayload 와 CsvExportSpool 이 결과를 저장한다.

## BulkImportVersioning.java
- 이 파일을 씀 (2): service:csv/ CsvImportExportJobHandler.java; service:resources/ EntityResource.java
- 이 파일이 씀 (7): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java; service:security/policyevaluator/ DomainAccessFilter.java, SubjectContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:type/ csvImportResult.json, include.json

## CsvAsyncJob.java
- 이 파일을 씀 (9): service:csv/ CsvAsyncJobArgs.java, CsvAsyncJobManager.java, CsvImportExportJobHandler.java; service:resources/ EntityResource.java; service:resources/audit/ AuditLogResource.java; service:resources/csv/ CsvAsyncJobResource.java; service:resources/dqtests/ TestCaseResource.java; service:resources/lineage/ LineageResource.java; service:resources/search/ SearchResource.java
- 이 파일이 씀 (1): service:csv/ CsvAsyncJobLog.java

## CsvAsyncJobArgs.java
- 이 파일을 씀 (8): service:csv/ CsvAsyncJobManager.java, CsvImportExportJobHandler.java; service:jdbi3/ LineageRepository.java, TestCaseRepository.java; service:resources/audit/ AuditLogResource.java; service:resources/dqtests/ TestCaseResource.java; service:resources/lineage/ LineageResource.java; service:resources/search/ SearchResource.java
- 이 파일이 씀 (1): service:csv/ CsvAsyncJob.java
- 쓰는 스키마 (1): schema:api/lineage/ lineageDirection.json

## CsvAsyncJobLog.java
- 이 파일을 씀 (2): service:csv/ CsvAsyncJob.java, CsvAsyncJobManager.java

## CsvAsyncJobManager.java
- 이 파일을 씀 (10): service:/ OpenMetadataApplication.java; service:csv/ CsvImportExportJobHandler.java; service:jobs/ BackgroundJobCleanupScheduler.java; service:ontology/ OntologyBulkJobManager.java; service:resources/ EntityResource.java; service:resources/audit/ AuditLogResource.java; service:resources/csv/ CsvAsyncJobResource.java; service:resources/dqtests/ TestCaseResource.java; service:resources/lineage/ LineageResource.java; service:resources/search/ SearchResource.java
- 이 파일이 씀 (19): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:config/ BackgroundJobLimitsConfiguration.java; service:csv/ CsvAsyncJob.java, CsvAsyncJobArgs.java, CsvAsyncJobLog.java, CsvExportPayload.java, CsvExportSpool.java, CsvImportExportJobHandler.java, CsvJobCancelledException.java; service:jobs/ BackgroundJobLog.java, BackgroundJobTypes.java, GenericBackgroundWorker.java, JobDAO.java; service:security/ ImpersonationContext.java; service:util/ FullyQualifiedName.java, PostCommitActionQueue.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java
- 쓰는 스키마 (2): schema:jobs/ backgroundJob.json; schema:type/ csvImportResult.json

## CsvExportPayload.java
- 이 파일을 씀 (4): service:csv/ CsvAsyncJobManager.java, CsvImportExportJobHandler.java; service:resources/audit/ AuditLogResource.java; service:resources/csv/ CsvAsyncJobResource.java
- 이 파일이 씀 (1): service:csv/ CsvExportTooLargeException.java

## CsvExportSpool.java
- 이 파일을 씀 (3): service:csv/ CsvAsyncJobManager.java; service:resources/audit/ AuditLogResource.java; service:resources/csv/ CsvAsyncJobResource.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## CsvExportTooLargeException.java
- 이 파일을 씀 (1): service:csv/ CsvExportPayload.java

## CsvImportExportJobHandler.java
- 설명: CSV 가져오기·내보내기 백그라운드 작업 핸들러. 진행·완료·실패를 sendImportMessage/sendExportMessage 로 작업 생성자의 userId 에게 csvImportChannel/csvExportChannel 로 보낸다. 채널이 사용자 단위라 같은 사용자의 모든 작업 메시지가 한 채널에 섞이고 UI 는 jobId 로 구분한다.
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:csv/ CsvAsyncJobManager.java
- 이 파일이 씀 (27): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-service/src/main/java/org/openmetadata/csv/ CsvExportProgressCallback.java, CsvImportProgressCallback.java; service:/ Entity.java; service:audit/ AuditLogRepository.java; service:csv/ BulkImportVersioning.java, CsvAsyncJob.java, CsvAsyncJobArgs.java, CsvAsyncJobManager.java, CsvExportPayload.java, CsvJobCancelledException.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, LineageRepository.java, TestCaseRepository.java; service:jobs/ BackgroundJobException.java, JobHandler.java; service:search/ SearchRepository.java, SearchResultCsvExporter.java; service:security/ ImpersonationContext.java; service:security/policyevaluator/ SubjectContext.java; service:socket/ WebSocketManager.java; service:util/ CSVExportMessage.java, CSVImportMessage.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/teams/ user.json; schema:jobs/ backgroundJob.json; schema:search/ searchRequest.json; schema:type/ basic.json, csvImportResult.json, include.json

## CsvJobCancelledException.java
- 이 파일을 씀 (2): service:csv/ CsvAsyncJobManager.java, CsvImportExportJobHandler.java
