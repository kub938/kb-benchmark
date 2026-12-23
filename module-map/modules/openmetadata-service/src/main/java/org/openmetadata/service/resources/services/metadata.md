# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/metadata

메타데이터 서비스 REST API. MetadataServiceResource 가 서비스의 목록·조회·생성·수정·팔로워와 기본 서비스 등록(registerMetadataServices)을 처리한다.

## MetadataServiceMapper.java
- 이 파일을 씀 (1): service:resources/services/metadata/ MetadataServiceResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/services/ createMetadataService.json; schema:entity/services/ metadataService.json

## MetadataServiceResource.java
- 이 파일을 씀 (1): service:jdbi3/ MetadataServiceRepository.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ MetadataServiceRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/metadata/ MetadataServiceMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; service:util/ OpenMetadataConnectionBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (11): schema:api/data/ restoreEntity.json; schema:api/services/ createMetadataService.json; schema:configuration/ elasticSearchConfiguration.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ metadataService.json, serviceType.json; schema:entity/services/connections/ testConnectionResult.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:type/ changeEvent.json, entityHistory.json, include.json
