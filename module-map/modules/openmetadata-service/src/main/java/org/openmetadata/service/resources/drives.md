# openmetadata-service/src/main/java/org/openmetadata/service/resources/drives

드라이브 자산 REST API. DirectoryResource, FileResource, SpreadsheetResource, WorksheetResource 가 목록·조회·일괄 생성과 갱신·삭제·복원을 처리한다.

## DirectoryMapper.java
- 이 파일을 씀 (1): service:resources/drives/ DirectoryResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createDirectory.json; schema:entity/data/ directory.json

## DirectoryResource.java
- 이 파일을 씀 (1): service:jdbi3/ DirectoryRepository.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ DirectoryRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/drives/ DirectoryMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (11): schema:api/ voteRequest.json; schema:api/data/ createDirectory.json, restoreEntity.json; schema:entity/data/ directory.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, bulkOperationResult.json, changeEvent.json, csvImportResult.json, entityHistory.json, include.json

## FileMapper.java
- 이 파일을 씀 (1): service:resources/drives/ FileResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createFile.json; schema:entity/data/ file.json

## FileResource.java
- 이 파일을 씀 (1): service:jdbi3/ FileRepository.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ FileRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/drives/ FileMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (11): schema:api/ voteRequest.json; schema:api/data/ createFile.json, restoreEntity.json; schema:entity/data/ file.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, bulkOperationResult.json, changeEvent.json, entityHistory.json, include.json

## SpreadsheetMapper.java
- 이 파일을 씀 (1): service:resources/drives/ SpreadsheetResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createSpreadsheet.json; schema:entity/data/ spreadsheet.json

## SpreadsheetResource.java
- 이 파일을 씀 (1): service:jdbi3/ SpreadsheetRepository.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, SpreadsheetRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/drives/ SpreadsheetMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (10): schema:api/ voteRequest.json; schema:api/data/ createSpreadsheet.json, restoreEntity.json; schema:entity/data/ spreadsheet.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, bulkOperationResult.json, changeEvent.json, entityHistory.json, include.json

## WorksheetMapper.java
- 이 파일을 씀 (1): service:resources/drives/ WorksheetResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createWorksheet.json; schema:entity/data/ worksheet.json

## WorksheetResource.java
- 이 파일을 씀 (1): service:jdbi3/ WorksheetRepository.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, WorksheetRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/drives/ WorksheetMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ FieldInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (10): schema:api/ voteRequest.json; schema:api/data/ createWorksheet.json, restoreEntity.json; schema:entity/data/ worksheet.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, bulkOperationResult.json, changeEvent.json, entityHistory.json, include.json
