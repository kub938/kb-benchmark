# 영역: drives-attachments

Drives, files, folders, spreadsheets, attachments.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:attachments
이미지와 첨부 파일을 저장하는 AssetService 와 S3, Azure, 메모리, NoOp 구현체. AssetServiceFactory 가 고르고 ObjectDeleteQueueService 가 삭제를 큐로 처리한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AssetServiceFactory.java); 새 이름: shutdownHookTask, signalStopThenClose
- 이어진 모듈: schema:attachments, service:jdbi3, service:resources/drive, service:config

## service:jdbi3
엔티티 저장소 계층. EntityRepository 와 엔티티별 Repository, CollectionDAO 와 DAO 인터페이스가 DB 조회와 저장을 맡고, 태그 적용과 컬럼, 활동 스트림, 리니지, 컨텍스트 메모리를 처리한다.
- 이 영역의 파일 7개 (폴더 전체 211개): ContextFileContentRepository.java, ContextFileRepository.java, DirectoryRepository.java, FileRepository.java, FolderRepository.java, SpreadsheetRepository.java, WorksheetRepository.java
- 이어진 모듈: schema:type, schema:entity/data, service:util, openmetadata-service/src/main/java/org/openmetadata/csv

## service:resources/attachments
AttachmentResource 가 첨부 파일 업로드, 다운로드, 삭제와 FQN 별 목록 조회를 처리한다. 정렬과 페이지 나누기, 파일 크기 표시를 포함한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AttachmentResource.java); 새 이름: authorizeViewOfAttachedEntity
- 이어진 모듈: service:security/policyevaluator, service:attachments, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

## service:resources/drive
Context Center 파일과 폴더 REST API. ContextFileResource와 FolderResource가 업로드, 이동, 일괄 삭제·다운로드를 처리하고 ContextFileVisibility가 공유 설정에 따라 가시성을 제한한다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(ContextFileMapper.java, ContextFileResource.java, ContextFileUploadSupport.java, ContextFileVisibility.java, FolderResource.java); 새 이름: readableOnly, visibleCount, requestExtraction, retainReadableHistory, currentFiles, decodeMultipartFileName, isUtf8DecodingCandidate, decodeUtf8OrKeep, visibleTo, seesEveryFile, retainVisibleNow, viewFilteredReferenceFields 외 4개
- 이어진 모듈: service:jdbi3, schema:entity/data, service:util, schema:api/data

## service:resources/drives
드라이브 자산 REST API. DirectoryResource, FileResource, SpreadsheetResource, WorksheetResource 가 목록·조회·일괄 생성과 갱신·삭제·복원을 처리한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(DirectoryResource.java, FileResource.java, SpreadsheetResource.java, WorksheetResource.java); 새 이름: WorksheetColumnList, getColumnsByFQN
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, schema:entity/data
