# openmetadata-service/src/main/java/org/openmetadata/service/resources/attachments

AttachmentResource 가 첨부 파일 업로드, 다운로드, 삭제와 FQN 별 목록 조회를 처리한다. 정렬과 페이지 나누기, 파일 크기 표시를 포함한다.

## AttachmentResource.java
- 이 파일이 씀 (15): service:/ OpenMetadataApplicationConfig.java; service:attachments/ AssetService.java, AssetServiceFactory.java, NoOpAssetService.java; service:jdbi3/ AssetRepository.java, CollectionDAO.java; service:resources/ Collection.java; service:resources/drive/ ContextFileUploadSupport.java; service:resources/feeds/ MessageParser.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ AssetServiceException.java, AttachmentException.java
- 쓰는 스키마 (3): schema:api/attachments/ createAsset.json; schema:attachments/ asset.json; schema:entity/policies/accessControl/ resourceDescriptor.json
- API (1): ui:rest/ assetAPI.ts
