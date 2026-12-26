# openmetadata-service/src/main/java/org/openmetadata/service/resources/dqtests

데이터 품질 REST 리소스. TestCaseResource, TestSuiteResource, TestDefinitionResource, TestCaseResultResource, TestCaseResolutionStatusResource, DataQualityDimensionResource 와 각 Mapper, TestCaseRowAuthorization 이 있다.

## DataQualityDimensionMapper.java
- 이 파일을 씀 (1): service:resources/dqtests/ DataQualityDimensionResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/tests/ createDataQualityDimension.json; schema:tests/ dataQualityDimension.json

## DataQualityDimensionResource.java
- 이 파일을 씀 (1): service:jdbi3/ DataQualityDimensionRepository.java
- 이 파일이 씀 (10): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ DataQualityDimensionRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/dqtests/ DataQualityDimensionMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:api/data/ restoreEntity.json; schema:api/tests/ createDataQualityDimension.json; schema:tests/ dataQualityDimension.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ dataQualityDimensionAPI.ts

## IncidentListCursor.java
- 이 파일을 씀 (1): service:resources/dqtests/ TestCaseResolutionStatusResource.java
- 이 파일이 씀 (3): service:resources/dqtests/ TestCaseRowAuthorization.java; service:util/ ListCursors.java, RestUtil.java

## TestCaseDimensionResultResource.java
- 이 파일을 씀 (1): service:jdbi3/ TestCaseDimensionResultRepository.java
- 이 파일이 씀 (12): service:/ Entity.java; service:jdbi3/ TestCaseDimensionResultRepository.java; service:resources/ Collection.java, EntityTimeSeriesResource.java; service:resources/feeds/ MessageParser.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContextInterface.java, TestCaseResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (4): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ basic.json, testCase.json; schema:type/ include.json

## TestCaseMapper.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateTestCaseTool.java; service:datacontract/odcs/ ODCSTestCaseMaterializer.java; service:resources/dqtests/ TestCaseResource.java; service:tasks/ TestCaseSuggestion.java
- 이 파일이 씀 (4): service:/ Entity.java; service:mapper/ EntityMapper.java; service:resources/feeds/ MessageParser.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/tests/ createTestCase.json; schema:tests/ testCase.json

## TestCaseResolutionStatusMapper.java
- 이 파일을 씀 (2): service:jdbi3/ TestCaseResolutionStatusRepository.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:mapper/ EntityTimeSeriesMapper.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:api/tests/ createTestCaseResolutionStatus.json; schema:entity/teams/ user.json; schema:tests/ assigned.json, testCase.json, testCaseResolutionStatus.json; schema:type/ entityReference.json, include.json

## TestCaseResolutionStatusResource.java
- 이 파일을 씀 (1): service:jdbi3/ TestCaseResolutionStatusRepository.java
- 이 파일이 씀 (32): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ ListFilter.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java; service:resources/ Collection.java, EntityTimeSeriesResource.java; service:resources/dqtests/ IncidentListCursor.java, TestCaseResolutionStatusMapper.java, TestCaseRowAuthorization.java; service:resources/feeds/ MessageParser.java; service:search/ SearchListFilter.java, SearchSortFilter.java; service:security/ AuthRequest.java, AuthorizationException.java, AuthorizationLogic.java, Authorizer.java, DefaultAuthorizer.java, PagePermissionsResolver.java; service:security/policyevaluator/ OperationContext.java, ResourceContextInterface.java, SubjectContext.java, TestCaseResourceContext.java; service:util/ EntityUtil.java, FullyQualifiedName.java, RestUtil.java; service:util/jdbi/ JdbiUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (9): schema:api/tests/ createTestCaseResolutionStatus.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ testCase.json, testCaseIncidentGroup.json, testCaseResolutionStatus.json; schema:type/ basic.json, bulkOperationResult.json, entityReference.json, include.json
- API (1): ui:rest/ incidentManagerAPI.ts

## TestCaseResource.java
- 설명: 테스트 케이스 REST 리소스. entityLink 파라미터가 있으면 getResourceContext 가 링크를 파싱해 entityFQN 필터를 걸고 TABLE VIEW_TESTS 권한 확인용 TestCaseResourceContext 를 만든다. UI 의 testAPI 가 호출한다.
- 이 파일을 씀 (1): service:jdbi3/ TestCaseRepository.java
- 이 파일이 씀 (37): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:csv/ CsvAsyncJob.java, CsvAsyncJobArgs.java, CsvAsyncJobManager.java; service:jdbi3/ EntityRepository.java, ListFilter.java, TestCaseRepository.java, Filter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/dqtests/ TestCaseMapper.java, TestCaseResultMapper.java, TestCaseWriteAuthRequests.java; service:resources/feeds/ MessageParser.java; service:search/ SearchListFilter.java, SearchSortFilter.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java, ImpersonationContext.java, ViewPermissionFilter.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java, ResourceContextInterface.java, TestCaseResourceContext.java; service:util/ CSVExportResponse.java, EntityETag.java, EntityUtil.java, JsonPatchUtils.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (19): schema:api/data/ restoreEntity.json; schema:api/tests/ bundleSuiteBulkAddRequest.json, bundleSuiteBulkAddRequestBulkAll.json, bundleSuiteBulkAddRequestBulkByIds.json, bundleSuiteBulkRemoveRequest.json, createLogicalTestCases.json, createTestCase.json; schema:entity/data/ table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ user.json; schema:tests/ basic.json, testCase.json, testSuite.json; schema:type/ bulkCreateResult.json, changeEventType.json, csvImportResult.json, entityHistory.json, entityRelationship.json, include.json
- API (2): ui:rest/ importExportAPI.ts, testAPI.ts

## TestCaseResultMapper.java
- 이 파일을 씀 (2): service:resources/dqtests/ TestCaseResource.java, TestCaseResultResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityTimeSeriesMapper.java; service:util/ RestUtil.java
- 쓰는 스키마 (4): schema:api/tests/ createTestCaseResult.json; schema:tests/ basic.json, testCase.json; schema:type/ include.json

## TestCaseResultResource.java
- 설명: 테스트 케이스 결과 REST 리소스. addTestCaseResult 가 테이블 EDIT_TESTS 또는 테스트 케이스 EDIT_ALL 권한을 확인하고 TestCaseResultRepository.addTestCaseResult 에 위임한다.
- 이 파일을 씀 (1): service:jdbi3/ TestCaseResultRepository.java
- 이 파일이 씀 (22): service:/ Entity.java; service:jdbi3/ TestCaseResultRepository.java; service:resources/ Collection.java, EntityTimeSeriesResource.java; service:resources/dqtests/ TestCaseResultMapper.java, TestCaseRowAuthorization.java; service:resources/feeds/ MessageParser.java; service:search/ EntityBuilderConstant.java, SearchListFilter.java, SearchSortFilter.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java, DefaultAuthorizer.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java, TestCaseResourceContext.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:api/tests/ createTestCaseResult.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ basic.json, testCase.json; schema:type/ include.json

## TestCaseRowAuthorization.java
- 이 파일을 씀 (3): service:resources/dqtests/ IncidentListCursor.java, TestCaseResolutionStatusResource.java, TestCaseResultResource.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:resources/feeds/ MessageParser.java; service:security/ AuthRequest.java, Authorizer.java, DefaultAuthorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ ResourceContextInterface.java, RowDecisionGate.java, SubjectContext.java, TestCaseResourceContext.java; service:util/jdbi/ JdbiUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ testCase.json; schema:type/ include.json

## TestCaseWriteAuthRequests.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateTestCaseTool.java; service:jdbi3/ TestCaseRepository.java; service:resources/data/ ODCSTestCaseWriteGuard.java; service:resources/dqtests/ TestCaseResource.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, TestCaseRepository.java; service:resources/feeds/ MessageParser.java; service:resources/tags/ TagLabelUtil.java; service:security/ AuthRequest.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java, ResourceContextInterface.java, TestCaseResourceContext.java; service:util/ EntityUtil.java, JsonPatchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ testCase.json; schema:type/ entityReference.json, include.json, tagLabel.json

## TestDefinitionMapper.java
- 이 파일을 씀 (1): service:resources/dqtests/ TestDefinitionResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/tests/ createTestDefinition.json; schema:tests/ testDefinition.json

## TestDefinitionResource.java
- 이 파일을 씀 (1): service:jdbi3/ TestDefinitionRepository.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ ListFilter.java, TestDefinitionRepository.java, TimeSeriesDAOs.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/dqtests/ TestDefinitionMapper.java; service:security/ Authorizer.java; service:seeding/ SeedDataGate.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (6): schema:api/data/ restoreEntity.json; schema:api/tests/ createTestDefinition.json; schema:entity/data/ table.json; schema:tests/ testDefinition.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ testAPI.ts

## TestSuiteMapper.java
- 이 파일을 씀 (3): service:jdbi3/ DataContractRepository.java, TestCaseRepository.java; service:resources/dqtests/ TestSuiteResource.java
- 이 파일이 씀 (2): service:/ Entity.java; service:mapper/ EntityMapper.java
- 쓰는 스키마 (4): schema:api/tests/ createTestSuite.json; schema:entity/data/ table.json; schema:tests/ testSuite.json; schema:type/ entityReference.json

## TestSuiteResource.java
- 설명: 테스트 스위트 REST API. PUT 은 논리, /executable, /basic 세 갈래로 나뉘며 TestSuiteMapper 로 CreateTestSuite 를 TestSuite 로 바꾼 뒤 EntityRepository.createOrUpdate 를 부른다. 논리 스위트 PUT 은 basicEntityReference 를 null, basic 을 false 로 둔다.
- 이 파일을 씀 (1): service:jdbi3/ TestSuiteRepository.java
- 이 파일이 씀 (23): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, TestSuiteRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/dqtests/ TestSuiteMapper.java; service:search/ SearchListFilter.java, SearchSortFilter.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java; service:util/ EntityUtil.java, FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (11): schema:api/data/ restoreEntity.json; schema:api/tests/ createTestSuite.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ basic.json, dataQualityReport.json, dataQualityReportBatchRequest.json, dataQualityReportBatchResponse.json, testSuite.json; schema:type/ entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ testAPI.ts
