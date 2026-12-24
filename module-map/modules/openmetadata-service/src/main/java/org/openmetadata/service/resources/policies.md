# openmetadata-service/src/main/java/org/openmetadata/service/resources/policies

정책 REST API. PolicyResource 가 정책의 목록·조회·생성·수정과 정책 리소스 설명자, 조건 함수 목록(listPolicyFunctions)을 제공하고 기본 정책을 적재한다.

## PolicyMapper.java
- 이 파일을 씀 (1): service:resources/policies/ PolicyResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (3): schema:api/policies/ createPolicy.json; schema:entity/policies/ policy.json; schema:type/ entityReference.json

## PolicyResource.java
- 이 파일을 씀 (1): service:jdbi3/ PolicyRepository.java
- 이 파일이 씀 (17): service:/ Entity.java, FunctionList.java, OpenMetadataApplicationConfig.java, ResourceRegistry.java; service:jdbi3/ ListFilter.java, PolicyRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, CollectionRegistry.java, EntityResource.java; service:resources/policies/ PolicyMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ CompiledRule.java, OperationContext.java, RuleEvaluator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (8): schema:api/data/ restoreEntity.json; schema:api/policies/ createPolicy.json; schema:entity/policies/ policy.json; schema:entity/policies/accessControl/ resourceDescriptor.json, rule.json; schema:type/ entityHistory.json, function.json, include.json
- API (1): ui:rest/ rolesAPIV1.ts
