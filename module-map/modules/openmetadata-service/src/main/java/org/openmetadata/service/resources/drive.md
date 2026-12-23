# openmetadata-service/src/main/java/org/openmetadata/service/resources/drive

컨텍스트 파일과 폴더 REST API. ContextFileResource 가 파일 목록·조회·일괄 삭제·이동·다운로드를 맡고 ContextFileUploadSupport 가 업로드 크기와 파일 형식을 처리한다.

## ContextFileMapper.java
- 이 파일을 씀 (1): service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (3): service:jdbi3/ FolderRepository.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (3): schema:api/data/ createContextFile.json; schema:entity/data/ contextFile.json; schema:type/ votes.json

## ContextFileResource.java
- 이 파일을 씀 (2): service:jdbi3/ ContextFileRepository.java, FolderRepository.java
- 이 파일이 씀 (25): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:attachments/ AssetService.java, AssetServiceFactory.java, AzureAssetService.java, S3AssetService.java; service:context/center/ ContextFileProcessingService.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ ContextFileRepository.java, EntityTimeSeriesDAO.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/drive/ ContextFileMapper.java, ContextFileUploadSupport.java; service:security/ AuthorizationException.java, Authorizer.java, ImpersonationContext.java; service:security/policyevaluator/ OperationContext.java, ResourceContextInterface.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (11): schema:api/data/ createContextFile.json, moveContextFileRequest.json, restoreEntity.json; schema:attachments/ asset.json; schema:entity/data/ contextFile.json, contextFileContent.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ basic.json, bulkOperationResult.json, entityReference.json, include.json
- API (1): ui:rest/ assetAPI.ts

## ContextFileUploadSupport.java
- 이 파일을 씀 (2): service:resources/attachments/ AttachmentResource.java; service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (1): service:resources/feeds/ MessageParser.java
- 쓰는 스키마 (3): schema:attachments/ asset.json; schema:entity/data/ contextFile.json, contextFileContent.json

## FolderMapper.java
- 이 파일을 씀 (1): service:resources/drive/ FolderResource.java
- 이 파일이 씀 (3): service:jdbi3/ FolderRepository.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createFolder.json; schema:entity/data/ folder.json

## FolderResource.java
- 이 파일을 씀 (1): service:jdbi3/ FolderRepository.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ FolderRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/drive/ FolderMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (6): schema:api/data/ createFolder.json, restoreEntity.json; schema:entity/data/ contextFile.json, folder.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ include.json
- API (1): ui:rest/ assetAPI.ts
