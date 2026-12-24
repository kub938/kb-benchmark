# openmetadata-service/src/main/java/org/openmetadata/csv

엔터티 CSV 가져오기와 내보내기 공통 코드. EntityCsv 가 행을 검증해 저장하고, CsvUtil 이 필드를 변환하며, CsvEntityDiff 가 변경 없는 행을 가려낸다.

## CsvBatchBoundary.java
- 이 파일을 씀 (1): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java
- 이 파일이 씀 (1): openmetadata-service/src/main/java/org/openmetadata/csv/ CsvRecordOrderer.java

## CsvEntityDiff.java
- 이 파일을 씀 (5): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:jdbi3/ DatabaseServiceRepository.java, EntityRepository.java, TableRepository.java, UserRepository.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:resources/tags/ TagLabelUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ tagLabel.json

## CsvExportProgressCallback.java
- 이 파일을 씀 (20): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:csv/ CsvImportExportJobHandler.java; service:jdbi3/ ClassificationRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, DirectoryRepository.java, DriveServiceRepository.java, EntityRepository.java, FileRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, MetricRepository.java, SecurityServiceRepository.java, SpreadsheetRepository.java, TableRepository.java, TeamRepository.java, TestCaseRepository.java, UserRepository.java, WorksheetRepository.java

## CsvImportProgressCallback.java
- 이 파일을 씀 (17): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:csv/ CsvImportExportJobHandler.java; service:jdbi3/ ClassificationRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, DriveServiceRepository.java, EntityRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, MetricRepository.java, SecurityServiceRepository.java, TableRepository.java, TeamRepository.java, TestCaseRepository.java, UserRepository.java; service:resources/ EntityResource.java

## CsvParseErrorMessage.java
- 이 파일을 씀 (1): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java

## CsvRecordOrderer.java
- 이 파일을 씀 (2): openmetadata-service/src/main/java/org/openmetadata/csv/ CsvBatchBoundary.java, EntityCsv.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:/ Entity.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (1): schema:type/ csvFile.json

## CsvSearchBatch.java
- 이 파일을 씀 (2): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:jdbi3/ TestCaseRepository.java
- 이 파일이 씀 (3): service:search/ SearchIndexRetryQueue.java, SearchRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## CsvUtil.java
- 이 파일을 씀 (18): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:jdbi3/ ClassificationRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, DirectoryRepository.java, DriveServiceRepository.java, FileRepository.java, GlossaryRepository.java, LineageRepository.java, MetricRepository.java, SecurityServiceRepository.java, SpreadsheetRepository.java, TableRepository.java, TeamRepository.java, TestCaseRepository.java, UserRepository.java, WorksheetRepository.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:resources/tags/ TagLabelUtil.java
- 쓰는 스키마 (3): schema:type/ csvFile.json, entityReference.json, tagLabel.json

## EntityCsv.java
- 이 파일을 씀 (21): openmetadata-service/src/main/java/org/openmetadata/csv/ CsvRecordOrderer.java; service:jdbi3/ ClassificationRepository.java, DatabaseRepository.java, DatabaseSchemaRepository.java, DatabaseServiceRepository.java, DirectoryRepository.java, DriveServiceRepository.java, EntityRepository.java, FileRepository.java, GlossaryRepository.java, LineageRepository.java, MetricRepository.java, SecurityServiceRepository.java, SpreadsheetRepository.java, TableRepository.java, TeamRepository.java, TestCaseRepository.java, UserRepository.java, WorksheetRepository.java, GlossaryTermRepository.java; service:resources/csv/ CsvDocumentationResource.java
- 이 파일이 씀 (42): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-service/src/main/java/org/openmetadata/csv/ CsvBatchBoundary.java, CsvEntityDiff.java, CsvExportProgressCallback.java, CsvImportProgressCallback.java, CsvParseErrorMessage.java, CsvRecordOrderer.java, CsvSearchBatch.java, CsvUtil.java; service:/ Entity.java, TypeRegistry.java; service:events/ ChangeEventHandler.java, ChangeEvents.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:governance/approval/ ApprovalGate.java, ChangeRequestService.java, GovernanceApprovalRegistry.java, StagedChange.java; service:jdbi3/ EntityRepository.java, TableRepository.java; service:resources/tags/ TagLabelUtil.java; service:rules/ RuleEngine.java; service:security/ AuthRequest.java, AuthorizationException.java, Authorizer.java, ChangeActor.java, ImpersonationContext.java, PolicyDeniedException.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java; service:util/ AsyncService.java, EntityUtil.java, FullyQualifiedName.java, RestUtil.java, ValidatorUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (20): schema:api/data/ createStoredProcedure.json; schema:entity/data/ database.json, databaseSchema.json, storedProcedure.json, table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ team.json, user.json; schema:type/ assetCertification.json, basic.json, changeEvent.json, changeEventType.json, csvDocumentation.json, csvErrorType.json, csvFile.json, csvImportResult.json, entityReference.json, include.json, tagLabel.json; schema:type/customProperties/ tableConfig.json
