# openmetadata-service/src/main/java/org/openmetadata/service/resources/databases

데이터베이스, 스키마, 테이블, 저장 프로시저 REST API. TableResource 가 테이블·컬럼·프로파일을 다루고, 호출자가 볼 수 있는 컬럼 필드를 걸러 내며(readableColumnFields), DatabaseUtil 이 컬럼 제약, 데이터 타입, 테이블 샤딩(validateTableSharding)을 검증한다.

## DatabaseMapper.java
- 이 파일을 씀 (2): service:openlineage/ OpenLineageEntityCreator.java; service:resources/databases/ DatabaseResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createDatabase.json; schema:entity/data/ database.json

## DatabaseResource.java
- 이 파일을 씀 (1): service:jdbi3/ DatabaseRepository.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ DatabaseRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/databases/ DatabaseMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; service:util/ CSVExportResponse.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (11): schema:api/ voteRequest.json; schema:api/data/ createDatabase.json, restoreEntity.json; schema:entity/data/ database.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, csvImportResult.json, entityHistory.json, include.json, regexMode.json
- API (1): ui:rest/ databaseAPI.ts

## DatabaseSchemaMapper.java
- 이 파일을 씀 (2): service:openlineage/ OpenLineageEntityCreator.java; service:resources/databases/ DatabaseSchemaResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createDatabaseSchema.json; schema:entity/data/ databaseSchema.json

## DatabaseSchemaResource.java
- 이 파일을 씀 (1): service:jdbi3/ DatabaseSchemaRepository.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ DatabaseSchemaRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/databases/ DatabaseSchemaMapper.java; service:search/ EntityRelationshipPermissionFilter.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/listaccess/ AccessScope.java; service:security/policyevaluator/ OperationContext.java, SubjectContext.java; service:util/ CSVExportResponse.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (12): schema:api/ voteRequest.json; schema:api/data/ createDatabaseSchema.json, restoreEntity.json; schema:api/entityRelationship/ searchSchemaEntityRelationshipResult.json; schema:entity/data/ databaseSchema.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, csvImportResult.json, entityHistory.json, include.json, regexMode.json
- API (1): ui:rest/ databaseAPI.ts

## DatabaseUtil.java
- 이 파일을 씀 (5): service:jdbi3/ DashboardDataModelRepository.java, TableRepository.java; service:openlineage/ OpenLineageEntityCreator.java; service:resources/databases/ TableMapper.java; service:resources/datamodels/ DashboardDataModelMapper.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## DatasourceConfig.java
- 이 파일을 씀 (24): service:/ OpenMetadataApplication.java; service:audit/ AuditLogRepository.java; service:jdbi3/ EntityDataDAOs.java, FqnKeyedRowCleanup.java, GlossaryTermRepository.java, LearningResourceRepository.java, ListFilter.java, TimeSeriesDAOs.java; service:migration/utils/ PiiRecognizerMigrationUtil.java; service:migration/utils/V117/ MigrationUtil.java; service:migration/utils/v110/ MigrationUtil.java; service:migration/utils/v1126/ MigrationUtil.java; service:migration/utils/v1130/ MigrationUtil.java; service:migration/utils/v1131/ MigrationUtil.java; service:migration/utils/v120/ MigrationUtil.java; service:migration/utils/v140/ MigrationUtil.java; service:migration/utils/v150/ MigrationUtil.java; service:migration/utils/v170/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v203/ MigrationUtil.java; service:migration/utils/v206/ MigrationUtil.java; service:security/listaccess/ SqlRowFilterRenderer.java; service:tasks/ TaskIdGenerator.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (1): service:jdbi3/locator/ ConnectionType.java

## StoredProcedureMapper.java
- 이 파일을 씀 (1): service:resources/databases/ StoredProcedureResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createStoredProcedure.json; schema:entity/data/ storedProcedure.json

## StoredProcedureResource.java
- 이 파일을 씀 (1): service:jdbi3/ StoredProcedureRepository.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ ListFilter.java, StoredProcedureRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/databases/ StoredProcedureMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (8): schema:api/ voteRequest.json; schema:api/data/ createStoredProcedure.json, restoreEntity.json; schema:entity/data/ storedProcedure.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (1): ui:rest/ storedProceduresAPI.ts

## TableMapper.java
- 이 파일을 씀 (2): service:openlineage/ OpenLineageEntityCreator.java; service:resources/databases/ TableResource.java
- 이 파일이 씀 (4): service:/ Entity.java; service:mapper/ EntityMapper.java; service:resources/databases/ DatabaseUtil.java; service:util/ EntityUtil.java
- 쓰는 스키마 (4): schema:api/data/ createTable.json; schema:api/tests/ createCustomMetric.json; schema:entity/data/ table.json; schema:tests/ customMetric.json

## TableResource.java
- 이 파일을 씀 (1): service:jdbi3/ TableRepository.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, TableRepository.java; service:limits/ Limits.java; service:monitoring/ LatencyPhase.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/databases/ TableMapper.java; service:search/ EntityRelationshipPermissionFilter.java, SearchUtils.java; service:security/ Authorizer.java, ColumnFieldAccess.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (20): schema:api/ voteRequest.json; schema:api/data/ createTable.json, createTableProfile.json, restoreEntity.json; schema:api/entityRelationship/ entityRelationshipDirection.json, searchEntityRelationshipRequest.json, searchEntityRelationshipResult.json; schema:api/tests/ createCustomMetric.json; schema:entity/data/ table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ customMetric.json; schema:type/ bulkDeleteStaleRequest.json, bulkOperationResult.json, changeEvent.json, changeSummaryMap.json, csvImportResult.json, entityHistory.json, include.json, pipelineObservability.json, regexMode.json
- API (2): ui:rest/ customMetricAPI.ts, tableAPI.ts
