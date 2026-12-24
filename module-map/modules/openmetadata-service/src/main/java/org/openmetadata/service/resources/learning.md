# openmetadata-service/src/main/java/org/openmetadata/service/resources/learning

LearningResourceResource 가 학습 리소스 REST API 를 제공한다. 학습 자료의 목록·조회·생성·수정·삭제·복원과 초기 데이터 적재(initialize)를 맡는다.

## LearningResourceResource.java
- 이 파일을 씀 (1): service:jdbi3/ LearningResourceRepository.java
- 이 파일이 씀 (8): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ LearningResourceRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:api/data/ restoreEntity.json; schema:api/learning/ createLearningResource.json; schema:entity/learning/ learningResource.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ learningResourceAPI.ts
