# 영역: drives-attachments

Drives, files, folders, spreadsheets, attachments.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:attachments
이미지와 첨부 파일을 저장하는 AssetService 와 S3, Azure, 메모리, NoOp 구현체. AssetServiceFactory 가 고르고 ObjectDeleteQueueService 가 삭제를 큐로 처리한다.
- 파일 8개
- 이어진 모듈: schema:attachments, service:jdbi3, service:resources/drive, service:config

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 7개 (폴더 전체 175개): ContextFileContentRepository.java, ContextFileRepository.java, DirectoryRepository.java, FileRepository.java, FolderRepository.java, SpreadsheetRepository.java, WorksheetRepository.java
- 이어진 모듈: schema:type, schema:entity/data, service:util, openmetadata-service/src/main/java/org/openmetadata/csv

## service:resources/attachments
AttachmentResource 가 첨부 파일 업로드, 다운로드, 삭제와 FQN 별 목록 조회를 처리한다. 정렬과 페이지 나누기, 파일 크기 표시를 포함한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AttachmentResource.java); 새 이름: authorizeViewOfAttachedEntity
- 이어진 모듈: service:security/policyevaluator, service:attachments, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

## service:resources/drive
컨텍스트 파일과 폴더 REST API. ContextFileResource 가 파일 목록·조회·일괄 삭제·이동·다운로드를 맡고 ContextFileUploadSupport 가 업로드 크기와 파일 형식을 처리한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextFileResource.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, schema:entity/data, schema:api/data, schema:type

## service:resources/drives
드라이브 자산 REST API. DirectoryResource, FileResource, SpreadsheetResource, WorksheetResource 가 목록·조회·일괄 생성과 갱신·삭제·복원을 처리한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(DirectoryResource.java, FileResource.java, SpreadsheetResource.java, WorksheetResource.java); 이름은 그대로
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, schema:entity/data
