# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/dataContracts

데이터 계약 검증 앱. DataContractValidationApp 이 계약을 주기적으로 검사하고, SchemaContractTableValidator 가 스키마 계약을 상속하는 테이블을 검증한다.

## DataContractValidationApp.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/ AbstractNativeApplication.java; service:apps/bundles/dataContracts/ ResultsContractFreshness.java, SchemaContractTableValidator.java; service:apps/scheduler/ OmAppJobListener.java; service:jdbi3/ CollectionDAO.java, DataContractInheritedResultsCleanup.java, DataContractRepository.java, DataProductRepository.java, ListFilter.java, TableRepository.java, CoreRelationshipDAOs.java, EntityRepository.java; service:search/ SearchRepository.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (10): schema:entity/applications/ appRunRecord.json; schema:entity/data/ dataContract.json; schema:entity/datacontract/ dataContractResult.json; schema:entity/domains/ dataProduct.json; schema:system/ entityError.json, eventPublisherJob.json, indexingError.json; schema:type/ entityReference.json, include.json, status.json

## ResultsContractFreshness.java
- 이 파일을 씀 (2): service:apps/bundles/dataContracts/ DataContractValidationApp.java, SchemaContractTableValidator.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ DataContractRepository.java; service:rules/ RuleEngine.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (6): schema:entity/data/ dataContract.json, databaseSchema.json, table.json; schema:entity/datacontract/ dataContractResult.json; schema:type/ basic.json, include.json

## SchemaContractTableValidator.java
- 이 파일을 씀 (2): service:apps/bundles/dataContracts/ DataContractValidationApp.java; service:resources/data/ DataContractResource.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/dataContracts/ ResultsContractFreshness.java; service:jdbi3/ CollectionDAO.java, DataContractRepository.java, ListFilter.java, TableRepository.java, CoreRelationshipDAOs.java, EntityRepository.java; service:util/ AsyncService.java, EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (6): schema:entity/data/ dataContract.json, table.json; schema:system/ entityError.json; schema:type/ entityRelationship.json, include.json, status.json
