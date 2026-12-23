# 영역: drives-attachments

Drives, files, folders, spreadsheets, attachments.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:attachments
(설명 없음)
- 파일 8개
- 이어진 모듈: schema:attachments, service:jdbi3, service:resources/drive, service:config

## service:jdbi3
(설명 없음)
- 이 영역의 파일 7개 (폴더 전체 142개): ContextFileContentRepository.java, ContextFileRepository.java, DirectoryRepository.java, FileRepository.java, FolderRepository.java, SpreadsheetRepository.java, WorksheetRepository.java
- 이어진 모듈: schema:type, schema:entity/data, service:util, openmetadata-service/src/main/java/org/openmetadata/csv

## service:resources/attachments
(설명 없음)
- 파일 1개
- 이어진 모듈: service:security/policyevaluator, service:attachments, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

## service:resources/drive
(설명 없음)
- 파일 5개
- 이어진 모듈: service:jdbi3, schema:entity/data, schema:api/data, schema:type

## service:resources/drives
(설명 없음)
- 파일 8개
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, schema:entity/data
