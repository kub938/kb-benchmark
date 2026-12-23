# openmetadata-service/src/main/java/org/openmetadata/service/resources/types

엔티티 타입과 사용자 정의 속성(Type)을 관리하는 REST API. TypeResource 가 타입 목록, 조회, 생성, 설명 수정, 삭제를 처리하고 TypeMapper 가 요청을 엔티티로 바꾼다.

## TypeMapper.java
- 이 파일을 씀 (1): service:resources/types/ TypeResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/ createType.json; schema:entity/ type.json

## TypeResource.java
- 이 파일을 씀 (2): service:/ TypeRegistry.java; service:jdbi3/ TypeRepository.java
- 이 파일이 씀 (23): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:exception/ EntityNotFoundException.java; service:governance/ EntityLifecycle.java; service:governance/approval/ GovernanceApprovalRegistry.java; service:governance/workflows/ WorkflowTriggerFieldsRegistry.java; service:jdbi3/ EntityRepository.java, ListFilter.java, TypeRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/types/ TypeMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:seeding/ SeedDataGate.java; service:util/ EntityUtil.java, RestUtil.java, SchemaFieldExtractor.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (7): schema:api/ createType.json; schema:api/governance/ entityLifecycleStages.json; schema:entity/ type.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ customProperty.json, entityHistory.json, include.json
- API (1): ui:rest/ metadataTypeAPI.ts
