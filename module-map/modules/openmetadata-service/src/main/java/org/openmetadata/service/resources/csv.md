# openmetadata-service/src/main/java/org/openmetadata/service/resources/csv

CSV 가져오기·내보내기 비동기 작업 API. CsvAsyncJobResource 가 작업 목록, 상태, 결과 스트리밍, 취소를 맡고 CsvDocumentationResource 가 CSV 형식 문서를 제공한다.

## CsvAsyncJobResource.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:csv/ CsvAsyncJob.java, CsvAsyncJobManager.java, CsvExportPayload.java, CsvExportSpool.java; service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (1): schema:type/ csvImportResult.json
- API (1): ui:rest/ csvAPI.ts

## CsvDocumentationResource.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:security/ DefaultAuthorizer.java
- 쓰는 스키마 (1): schema:type/ csvDocumentation.json
- API (1): ui:rest/ csvAPI.ts
