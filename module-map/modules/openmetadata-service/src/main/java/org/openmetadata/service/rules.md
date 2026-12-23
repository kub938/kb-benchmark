# openmetadata-service/src/main/java/org/openmetadata/service/rules

엔티티 규칙(RuleEngine)을 JsonLogic 으로 평가하는 모듈. LogicOps 가 사용자 정의 연산을 더하고 RuleEngine 이 생성·수정 시 시맨틱 규칙을 검사해 RuleValidationException 을 던진다.

## JsonLogicUtils.java
- 이 파일을 씀 (1): service:rules/ LogicOps.java
- 이 파일이 씀 (2): service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## LogicOps.java
- 설명: JsonLogic 사용자 정의 연산 모음. validateDataProductDomainMatch 는 자산의 dataProducts 와 domains 를 받아 Data Product 의 CONTAINS 도메인과 ID 집합이 겹치는지 Collections.disjoint 로 판정한다. 계층은 보지 않는다. RuleEngine 이 등록해 쓰고 entityRulesSettings.json 의 Data Product Domain Validation 규칙이 호출한다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (2): service:resources/system/ SystemResource.java; service:rules/ RuleEngine.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ DomainRepository.java; service:rules/ JsonLogicUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:type/ entityReference.json, entityRelationship.json, include.json, tagLabel.json

## RuleEngine.java
- 설명: JsonLogic 싱글턴으로 entityRulesSettings 의 활성 규칙을 엔티티에 평가한다. evaluate, evaluateUpdate, shouldApplyRule, isOperationEnabled(연산 키로 규칙 활성 여부 확인), dependsOnInheritedDomains 가 있다. EntityMapper 와 EntityRepository 가 호출하고 LogicOps 의 연산을 쓴다.
- 이 파일을 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:apps/bundles/dataContracts/ ResultsContractFreshness.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CheckEntityAttributesImpl.java; service:governance/workflows/elements/triggers/ WorkflowTriggerFilters.java; service:governance/workflows/elements/triggers/impl/ TriggerEntityFilter.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ DataContractRepository.java, DataProductRepository.java, DomainRepository.java, EntityRepository.java; service:mapper/ EntityMapper.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ DataContractRepository.java, EntityRepository.java; service:resources/settings/ SettingsCache.java; service:rules/ LogicOps.java, RuleValidationException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:configuration/ entityRulesSettings.json; schema:entity/data/ dataContract.json; schema:settings/ settings.json; schema:type/ basic.json, status.json

## RuleValidationException.java
- 이 파일을 씀 (2): service:exception/ CatalogGenericExceptionMapper.java; service:rules/ RuleEngine.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:type/ basic.json
