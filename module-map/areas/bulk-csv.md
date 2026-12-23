# 영역: bulk-csv

CSV import/export and bulk asset operations.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-service/src/main/java/org/openmetadata/csv
CSV 가져오기와 내보내기 공통 기반. EntityCsv 가 엔티티별 import, export 를 처리하고 CsvUtil 이 필드 변환과 수식 무력화, CsvParseErrorMessage 가 파싱 오류 문구를 맡는다.
- 파일 5개
- 이어진 모듈: service:jdbi3, schema:type, service:security, service:security/policyevaluator

## service:csv
CSV 가져오기와 내보내기 비동기 작업. CsvAsyncJobManager 가 작업을 만들고 CsvImportExportJobHandler 가 실행하며 CsvExportPayload 와 CsvExportSpool 이 결과를 저장한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(BulkImportVersioning.java, CsvAsyncJobArgs.java, CsvAsyncJobManager.java, CsvImportExportJobHandler.java); 새 이름: TestCaseExportArgs, createTestCaseExportJob, getImportResult, importCsv, runTestCaseExport, exportProgressCallback, completeEntityExport
- 이어진 모듈: service:jdbi3, service:jobs, service:, service:resources/audit

## service:jobs
백그라운드 작업 큐. GenericBackgroundWorker 가 job 을 가져와 JobHandler 로 실행하고, JobDAO 가 background_jobs 를 다루며 BackgroundJobCleanupScheduler 가 오래된 작업을 정리한다.
- 파일 10개
- 이어진 모듈: service:context/center, service:, service:ontology, service:csv

## service:resources/csv
CSV 가져오기·내보내기 비동기 작업 API. CsvAsyncJobResource 가 작업 목록, 상태, 결과 스트리밍, 취소를 맡고 CsvDocumentationResource 가 CSV 형식 문서를 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CsvAsyncJobResource.java); 새 이름: getImportResult
- 이어진 모듈: service:csv, service:, service:security, schema:type

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 이 영역의 파일 6개 (폴더 전체 102개): BulkAssetsOperationMessage.java, BulkAssetsOperationResponse.java, CSVExportMessage.java, CSVExportResponse.java, CSVImportMessage.java, CSVImportResponse.java
- 이어진 모듈: service:resources, service:csv, service:resources/databases, service:resources/teams
