# 영역: bulk-csv

CSV import/export and bulk asset operations.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-service/src/main/java/org/openmetadata/csv
엔티티 CSV 내보내기·가져오기 모듈. EntityCsv 가 importCsv, exportCsv 를 맡고, CsvUtil 이 필드 변환을 돕고, 진행 상황 콜백 인터페이스를 둔다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CsvUtil.java, EntityCsv.java); 새 이름: stagedForApproval, isGated, admission, recordPendingApproval, countPendingApproval, pendingApprovalDetail, markPendingApproval, wouldBeHeld
- 이어진 모듈: service:jdbi3, schema:type, service:util, service:governance/approval

## service:csv
CSV 가져오기와 내보내기 비동기 작업. CsvAsyncJobManager 가 작업을 만들고 CsvImportExportJobHandler 가 실행하며 CsvExportPayload 와 CsvExportSpool 이 결과를 저장한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(BulkImportVersioning.java, CsvAsyncJobArgs.java, CsvAsyncJobManager.java, CsvImportExportJobHandler.java); 새 이름: TestCaseExportArgs, createTestCaseExportJob, getImportResult, runTestCaseExport, exportProgressCallback, completeEntityExport
- 이어진 모듈: service:, service:jdbi3, service:jobs, service:resources/audit

## service:jobs
백그라운드 작업 실행기. GenericBackgroundWorker 가 background_jobs 를 가져와 JobHandler 로 실행하고 BackgroundJobCleanupScheduler 가 오래된 작업을 정리한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(BackgroundJobCleanupScheduler.java, GenericBackgroundWorker.java, JobDAO.java); 새 이름: requeueStaleMemoryJobs, isMemoryJob, enqueuePageMemoryJob, enqueueFileMemoryJob, countInFlightMemoryGlossaryJobs, enqueueMemoryGlossaryDerivationJob, enqueueMemoryGlossaryDerivationBatch; 없어진 이름: runCleanupSafely
- 이어진 모듈: service:, service:context/center, schema:jobs, service:csv

## service:resources/csv
CSV 가져오기·내보내기 비동기 작업 API. CsvAsyncJobResource 가 작업 목록, 상태, 결과 스트리밍, 취소를 맡고 CsvDocumentationResource 가 CSV 형식 문서를 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CsvAsyncJobResource.java); 새 이름: getImportResult
- 이어진 모듈: service:csv, service:, service:security, schema:type

## service:util
서버 공용 유틸. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, DescriptionSanitizer, ChildFieldResolver, FlowableCleanup, OutboundUrlPolicy, ODCSConverter 등이 있다.
- 이 영역의 파일 6개 (폴더 전체 93개): BulkAssetsOperationMessage.java, BulkAssetsOperationResponse.java, CSVExportMessage.java, CSVExportResponse.java, CSVImportMessage.java, CSVImportResponse.java
- 이어진 모듈: service:resources, service:csv, service:resources/databases, service:resources/teams
