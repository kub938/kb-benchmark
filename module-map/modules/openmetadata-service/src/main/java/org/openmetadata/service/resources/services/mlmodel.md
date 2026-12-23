# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/mlmodel

ML 모델 서비스(MlModelService)를 조회·생성·수정·삭제하는 REST API. MlModelServiceResource 가 연결 테스트 결과와 팔로워를 다루고 MlModelServiceMapper 가 요청을 엔티티로 바꾼다.

## MlModelServiceMapper.java
- 이 파일을 씀 (1): service:resources/services/mlmodel/ MlModelServiceResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/services/ createMlModelService.json; schema:entity/services/ mlmodelService.json

## MlModelServiceResource.java
- 이 파일을 씀 (1): service:jdbi3/ MlModelServiceRepository.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ MlModelServiceRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/mlmodel/ MlModelServiceMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (9): schema:api/data/ restoreEntity.json; schema:api/services/ createMlModelService.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ mlmodelService.json, serviceType.json; schema:entity/services/connections/ testConnectionResult.json; schema:type/ changeEvent.json, entityHistory.json, include.json
