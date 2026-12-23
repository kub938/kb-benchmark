# 영역: bulk-csv

CSV import/export and bulk asset operations.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-service/src/main/java/org/openmetadata/csv
(설명 없음)
- 파일 4개
- 이어진 모듈: service:jdbi3, schema:type, service:util, schema:entity/data

## service:csv
(설명 없음)
- 파일 10개
- 이어진 모듈: service:jobs, service:resources/audit, schema:type, service:

## service:jobs
(설명 없음)
- 파일 8개
- 이어진 모듈: service:, schema:jobs, service:csv, service:jdbi3

## service:resources/csv
(설명 없음)
- 파일 2개
- 이어진 모듈: service:csv, service:, service:security, ui:rest

## service:util
(설명 없음)
- 이 영역의 파일 6개 (폴더 전체 85개): BulkAssetsOperationMessage.java, BulkAssetsOperationResponse.java, CSVExportMessage.java, CSVExportResponse.java, CSVImportMessage.java, CSVImportResponse.java
- 이어진 모듈: service:resources, service:csv, service:resources/databases, service:resources/teams
