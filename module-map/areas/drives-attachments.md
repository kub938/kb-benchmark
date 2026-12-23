# 영역: drives-attachments

Drives, files, folders, spreadsheets, attachments.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:attachments
이미지와 첨부 파일을 저장하는 AssetService 와 S3, Azure, 메모리, NoOp 구현체. AssetServiceFactory 가 고르고 ObjectDeleteQueueService 가 삭제를 큐로 처리한다.
- 파일 8개
- 이어진 모듈: schema:attachments, service:jdbi3, service:resources/drive, service:config

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 7개 (폴더 전체 142개): ContextFileContentRepository.java, ContextFileRepository.java, DirectoryRepository.java, FileRepository.java, FolderRepository.java, SpreadsheetRepository.java, WorksheetRepository.java
- 이어진 모듈: schema:type, schema:entity/data, service:util, openmetadata-service/src/main/java/org/openmetadata/csv

## service:resources/attachments
AttachmentResource 가 첨부 파일 업로드, 다운로드, 삭제와 FQN 별 목록 조회를 처리한다. 정렬과 페이지 나누기, 파일 크기 표시를 포함한다.
- 파일 1개
- 이어진 모듈: service:security/policyevaluator, service:attachments, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

## service:resources/drive
컨텍스트 파일과 폴더 REST API. ContextFileResource 가 파일 목록·조회·일괄 삭제·이동·다운로드를 맡고 ContextFileUploadSupport 가 업로드 크기와 파일 형식을 처리한다.
- 파일 5개
- 이어진 모듈: service:jdbi3, schema:entity/data, schema:api/data, schema:type

## service:resources/drives
드라이브 자산 REST API. DirectoryResource, FileResource, SpreadsheetResource, WorksheetResource 가 목록·조회·일괄 생성과 갱신·삭제·복원을 처리한다.
- 파일 8개
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, schema:entity/data
