# openmetadata-service/src/main/java/org/openmetadata/service/resources/data

데이터 계약 REST API. DataContractResource 가 데이터 계약의 목록·조회·생성·YAML 생성·수정과 검색을 제공하고, DataContractMapper 가 생성 요청을 변환한다.

## DataContractMapper.java
- 이 파일을 씀 (1): service:resources/data/ DataContractResource.java
- 이 파일이 씀 (2): service:/ Entity.java; service:util/ EntityUtil.java
- 쓰는 스키마 (4): schema:api/data/ createDataContract.json; schema:entity/data/ dataContract.json; schema:type/ entityReference.json, include.json

## DataContractResource.java
- 이 파일을 씀 (1): service:jdbi3/ DataContractRepository.java
- 이 파일이 씀 (22): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ DataContractRepository.java, EntityTimeSeriesDAO.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/data/ DataContractMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ EntityUtil.java, ODCSConverter.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java
- 쓰는 스키마 (10): schema:api/data/ createDataContract.json, restoreEntity.json; schema:entity/data/ dataContract.json; schema:entity/datacontract/ contractValidation.json, dataContractResult.json; schema:entity/datacontract/odcs/ odcsDataContract.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ contractAPI.ts
