# openmetadata-service/src/main/java/org/openmetadata/service/resources/entityProfiles

엔티티 프로파일 데이터 REST API. EntityProfileResource 가 ID 나 이름으로 프로파일 데이터를 추가·조회·삭제하고 전체 목록을 반환한다.

## EntityProfileMapper.java
- 이 파일을 씀 (1): service:jdbi3/ EntityProfileRepository.java
- 이 파일이 씀 (1): service:mapper/ EntityTimeSeriesMapper.java
- 쓰는 스키마 (2): schema:api/data/ createEntityProfile.json; schema:type/ entityProfile.json

## EntityProfileResource.java
- 이 파일을 씀 (1): service:jdbi3/ EntityProfileRepository.java
- 이 파일이 씀 (13): service:/ Entity.java; service:jdbi3/ EntityProfileRepository.java, ListFilter.java; service:resources/ Collection.java, EntityTimeSeriesResource.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:api/data/ createEntityProfile.json; schema:entity/data/ table.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityProfile.json, include.json
