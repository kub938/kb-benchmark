# openmetadata-service/src/main/java/org/openmetadata/service/resources/data

데이터 계약 REST API. DataContractResource 가 계약 CRUD, 버전, YAML 생성, ODCS 가져오기와 내보내기를 제공하고 DataContractMapper 가 요청을 계약으로 바꾼다. ODCSTestCaseWriteGuard 가 가져오기 시 테스트 케이스 쓰기 권한을 검사한다.

## DataContractMapper.java
- 이 파일을 씀 (1): service:resources/data/ DataContractResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:exception/ BadRequestException.java; service:util/ EntityUtil.java
- 쓰는 스키마 (4): schema:api/data/ createDataContract.json; schema:entity/data/ dataContract.json; schema:type/ entityReference.json, include.json

## DataContractResource.java
- 이 파일을 씀 (1): service:jdbi3/ DataContractRepository.java
- 이 파일이 씀 (43): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java, TypeRegistry.java; service:apps/bundles/dataContracts/ SchemaContractTableValidator.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:datacontract/odcs/ ODCSExportContext.java, ODCSExportService.java, ODCSImportAnalyzer.java, ODCSImportIssues.java, ODCSImportService.java, ODCSNativeCustomProperties.java, ODCSQualityRuleExporter.java, ODCSQualityRuleImporter.java, ODCSRuleOutcome.java, ODCSTestCaseMaterializer.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ DataContractRepository.java, EntityRepository.java, EntityTimeSeriesDAO.java, ListFilter.java, TestCaseRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/data/ DataContractMapper.java, ODCSTestCaseWriteGuard.java; service:security/ AuthorizationException.java, Authorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java, ResourceContextInterface.java; service:util/ EntityUtil.java, ODCSConverter.java, RestUtil.java, ValidatorUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, RefreshFrequencyDeserializer.java, ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java
- 쓰는 스키마 (11): schema:api/data/ createDataContract.json, restoreEntity.json; schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/ contractValidation.json, dataContractResult.json; schema:entity/datacontract/odcs/ odcsDataContract.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ contractAPI.ts

## ODCSTestCaseWriteGuard.java
- 이 파일을 씀 (1): service:resources/data/ DataContractResource.java
- 이 파일이 씀 (13): service:/ Entity.java; service:datacontract/odcs/ ODCSTestCaseMaterializer.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ TestCaseRepository.java; service:limits/ Limits.java; service:resources/dqtests/ TestCaseWriteAuthRequests.java; service:resources/feeds/ MessageParser.java; service:security/ AuthRequest.java, AuthorizationException.java, AuthorizationLogic.java, Authorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java
- 쓰는 스키마 (4): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:tests/ testCase.json; schema:type/ entityReference.json, include.json
