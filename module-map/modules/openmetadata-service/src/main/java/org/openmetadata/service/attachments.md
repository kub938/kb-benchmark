# openmetadata-service/src/main/java/org/openmetadata/service/attachments

이미지와 첨부 파일을 저장하는 AssetService 와 S3, Azure, 메모리, NoOp 구현체. AssetServiceFactory 가 고르고 ObjectDeleteQueueService 가 삭제를 큐로 처리한다.

## AssetService.java
- 이 파일을 씀 (11): service:attachments/ AssetServiceFactory.java, AzureAssetService.java, InMemoryAssetService.java, NoOpAssetService.java, QueuedDeleteAssetService.java, S3AssetService.java; service:context/center/ ContextFileProcessingService.java; service:jdbi3/ ContextFileRepository.java, SystemRepository.java; service:resources/attachments/ AttachmentResource.java; service:resources/drive/ ContextFileResource.java
- 쓰는 스키마 (1): schema:attachments/ asset.json

## AssetServiceFactory.java
- 이 파일을 씀 (5): service:context/center/ ContextFileProcessingService.java; service:jdbi3/ ContextFileRepository.java, SystemRepository.java; service:resources/attachments/ AttachmentResource.java; service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (9): service:/ OpenMetadataApplicationConfig.java; service:attachments/ AssetService.java, AzureAssetService.java, InMemoryAssetService.java, NoOpAssetService.java, ObjectDeleteQueueService.java, QueuedDeleteAssetService.java, S3AssetService.java; service:config/ ObjectStorageConfiguration.java

## AzureAssetService.java
- 이 파일을 씀 (2): service:attachments/ AssetServiceFactory.java; service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (4): service:attachments/ AssetService.java; service:config/ AzureConfiguration.java; service:util/ AsyncService.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ AssetServiceException.java
- 쓰는 스키마 (1): schema:attachments/ asset.json

## InMemoryAssetService.java
- 이 파일을 씀 (1): service:attachments/ AssetServiceFactory.java
- 이 파일이 씀 (2): service:attachments/ AssetService.java; service:util/ AsyncService.java
- 쓰는 스키마 (1): schema:attachments/ asset.json

## NoOpAssetService.java
- 이 파일을 씀 (2): service:attachments/ AssetServiceFactory.java; service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (1): service:attachments/ AssetService.java
- 쓰는 스키마 (1): schema:attachments/ asset.json

## ObjectDeleteQueueService.java
- 이 파일을 씀 (2): service:attachments/ AssetServiceFactory.java, QueuedDeleteAssetService.java

## QueuedDeleteAssetService.java
- 이 파일을 씀 (1): service:attachments/ AssetServiceFactory.java
- 이 파일이 씀 (2): service:attachments/ AssetService.java, ObjectDeleteQueueService.java
- 쓰는 스키마 (1): schema:attachments/ asset.json

## S3AssetService.java
- 이 파일을 씀 (2): service:attachments/ AssetServiceFactory.java; service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:attachments/ AssetService.java; service:config/ S3Configuration.java; service:util/ AsyncService.java
- 쓰는 스키마 (1): schema:attachments/ asset.json
