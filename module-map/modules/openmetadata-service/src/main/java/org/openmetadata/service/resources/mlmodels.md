# openmetadata-service/src/main/java/org/openmetadata/service/resources/mlmodels

ML 모델 REST API. MlModelResource 가 MlModel 의 목록·조회·일괄 생성과 갱신·오래된 항목 삭제·팔로워 추가를 처리하고 MlModelMapper 가 변환한다.

## MlModelMapper.java
- 이 파일을 씀 (1): service:resources/mlmodels/ MlModelResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/data/ createMlModel.json; schema:entity/data/ mlmodel.json

## MlModelResource.java
- 이 파일을 씀 (1): service:jdbi3/ MlModelRepository.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, MlModelRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityListSortParams.java, EntityResource.java; service:resources/mlmodels/ MlModelMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ FieldInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/ voteRequest.json; schema:api/data/ createMlModel.json, restoreEntity.json; schema:entity/data/ mlmodel.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkDeleteStaleRequest.json, changeEvent.json, entityHistory.json, include.json
- API (1): ui:rest/ mlModelAPI.ts
