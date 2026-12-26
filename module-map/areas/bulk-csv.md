# 영역: bulk-csv

CSV import/export and bulk asset operations.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-service/src/main/java/org/openmetadata/csv
엔터티 CSV 가져오기와 내보내기 공통 코드. EntityCsv 가 행을 검증해 저장하고, CsvUtil 이 필드를 변환하며, CsvEntityDiff 가 변경 없는 행을 가려낸다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CsvEntityDiff.java, EntityCsv.java); 새 이름: normalizeCustomProperties, plainValue, isReferenceList, flushQueuedRowOf, writeAlone, afterWritingAlone
- 이어진 모듈: service:jdbi3, schema:type, service:security, service:util

## service:csv
CSV 가져오기와 내보내기 비동기 작업. CsvAsyncJobManager 가 작업을 만들고 CsvImportExportJobHandler 가 실행하며 CsvExportPayload 와 CsvExportSpool 이 결과를 저장한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(BulkImportVersioning.java, CsvAsyncJobArgs.java, CsvAsyncJobManager.java, CsvImportExportJobHandler.java); 새 이름: ColumnImpactExportArgs, TestCaseExportArgs, configureLimits, jobLimits, maxActiveJobsPerUser, createColumnImpactExportJob, createTestCaseExportJob, getImportResult, decodeImportResult, refusalMessage, importCsv, runTestCaseExport 외 5개
- 이어진 모듈: service:jobs, service:jdbi3, service:util, schema:type

## service:jobs
백그라운드 작업 큐. GenericBackgroundWorker 가 job 을 가져와 JobHandler 로 실행하고, JobDAO 가 background_jobs 를 다루며 BackgroundJobCleanupScheduler 가 오래된 작업을 정리한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(BackgroundJobCleanupScheduler.java, BackgroundJobTypes.java, GenericBackgroundWorker.java, JobDAO.java); 새 이름: notifyJobEnqueued, touchInFlightJobs, backOff, logSurvivedFailure, awaitJobOrTimeout, handOff, updateLimitedJobCapacity, enqueueCsvJob, enqueueCsvJobWithRunAt
- 이어진 모듈: service:context/center, service:ontology, service:, service:csv

## service:resources/csv
CSV 가져오기·내보내기 비동기 작업 API. CsvAsyncJobResource 가 작업 목록, 상태, 결과 스트리밍, 취소를 맡고 CsvDocumentationResource 가 CSV 형식 문서를 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CsvAsyncJobResource.java); 새 이름: getImportResult
- 이어진 모듈: service:csv, service:, service:security, schema:type

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 ODCSConverter, ODPSConverter 같은 데이터 계약 형식 변환기와 엔티티 관계 정리, 파티션 관리, CSV 메시지 모델이 있다.
- 이 영역의 파일 6개 (폴더 전체 104개): BulkAssetsOperationMessage.java, BulkAssetsOperationResponse.java, CSVExportMessage.java, CSVExportResponse.java, CSVImportMessage.java, CSVImportResponse.java
- 이어진 모듈: service:resources, service:csv, service:resources/databases, service:resources/teams
