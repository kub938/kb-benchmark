# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/dataContracts

DataContractValidationApp. 기존 데이터 계약과 데이터 제품 계약을 주기적으로 검증하고 실패를 통계에 기록한다.

## DataContractValidationApp.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/ AbstractNativeApplication.java; service:apps/scheduler/ OmAppJobListener.java; service:jdbi3/ CollectionDAO.java, DataContractRepository.java, DataProductRepository.java, ListFilter.java, EntityRepository.java; service:search/ SearchRepository.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (10): schema:entity/applications/ appRunRecord.json; schema:entity/data/ dataContract.json; schema:entity/datacontract/ dataContractResult.json; schema:entity/domains/ dataProduct.json; schema:system/ entityError.json, eventPublisherJob.json, indexingError.json; schema:type/ entityReference.json, include.json, status.json
