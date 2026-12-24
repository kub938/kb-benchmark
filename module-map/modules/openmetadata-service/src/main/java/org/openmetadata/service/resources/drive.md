# openmetadata-service/src/main/java/org/openmetadata/service/resources/drive

Context Center 파일과 폴더 REST API. ContextFileResource와 FolderResource가 업로드, 이동, 일괄 삭제·다운로드를 처리하고 ContextFileVisibility가 공유 설정에 따라 가시성을 제한한다.

## ContextFileMapper.java
- 이 파일을 씀 (1): service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (4): service:exception/ BadRequestException.java; service:jdbi3/ FolderRepository.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (3): schema:api/data/ createContextFile.json; schema:entity/data/ contextFile.json; schema:type/ votes.json

## ContextFileResource.java
- 이 파일을 씀 (3): service:jdbi3/ ContextFileRepository.java, FolderRepository.java; service:resources/drive/ FolderResource.java
- 이 파일이 씀 (35): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:attachments/ AssetService.java, AssetServiceFactory.java, AzureAssetService.java, S3AssetService.java; service:context/center/ ContextFilePassageService.java, ContextFileProcessingService.java, MemoryExtractionState.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ ContextFileRepository.java, EntityTimeSeriesDAO.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/context/ ContextMemoryResource.java, MemoryExtractionAccess.java; service:resources/drive/ ContextFileMapper.java, ContextFileUploadSupport.java, ContextFileVisibility.java; service:security/ AuthorizationException.java, Authorizer.java, DefaultAuthorizer.java, ImpersonationContext.java; service:security/listaccess/ CallerScope.java; service:security/policyevaluator/ OperationContext.java, ResourceContextInterface.java, RowDecisionGate.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (13): schema:api/data/ contextFilePassages.json, createContextFile.json, moveContextFileRequest.json, restoreEntity.json; schema:attachments/ asset.json; schema:entity/data/ contextFile.json, contextFileContent.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ basic.json, bulkOperationResult.json, entityReference.json, include.json, paging.json
- API (1): ui:rest/ assetAPI.ts

## ContextFileUploadSupport.java
- 이 파일을 씀 (2): service:resources/attachments/ AttachmentResource.java; service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (1): service:resources/feeds/ MessageParser.java
- 쓰는 스키마 (3): schema:attachments/ asset.json; schema:entity/data/ contextFile.json, contextFileContent.json

## ContextFileVisibility.java
- 이 파일을 씀 (9): service:aicontext/ AIContextBuilder.java; service:context/center/ ContextFilePassageService.java, FileContextProcessingEngine.java, MemorySourceDisclosure.java, SourceReaders.java; service:jdbi3/ ContextFileRepository.java; service:resources/context/ ContextMemoryAnchorAccess.java; service:resources/drive/ ContextFileResource.java, FolderResource.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:resources/context/ ContextMemoryVisibility.java; service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java; service:util/ JsonPatchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (2): schema:entity/context/ contextMemory.json; schema:entity/data/ contextFile.json

## FolderMapper.java
- 이 파일을 씀 (1): service:resources/drive/ FolderResource.java
- 이 파일이 씀 (3): service:jdbi3/ FolderRepository.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createFolder.json; schema:entity/data/ folder.json

## FolderResource.java
- 이 파일을 씀 (1): service:jdbi3/ FolderRepository.java
- 이 파일이 씀 (14): service:/ Entity.java; service:jdbi3/ ContextFileRepository.java, FolderRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/drive/ ContextFileResource.java, ContextFileVisibility.java, FolderMapper.java; service:security/ Authorizer.java, ViewOperations.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (6): schema:api/data/ createFolder.json, restoreEntity.json; schema:entity/data/ contextFile.json, folder.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ include.json
- API (1): ui:rest/ assetAPI.ts
