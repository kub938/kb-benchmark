# openmetadata-service/src/main/java/org/openmetadata/service/rules

엔티티 규칙(RuleEngine)을 JsonLogic 으로 평가하는 모듈. LogicOps 가 사용자 정의 연산을 더하고 RuleEngine 이 생성·수정 시 시맨틱 규칙을 검사해 RuleValidationException 을 던진다.

## JsonLogicUtils.java
- 이 파일을 씀 (1): service:rules/ LogicOps.java
- 이 파일이 씀 (2): service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## LogicOps.java
- 이 파일을 씀 (2): service:resources/system/ SystemResource.java; service:rules/ RuleEngine.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ DomainRepository.java; service:rules/ JsonLogicUtils.java, ParentMatcher.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:type/ entityReference.json, entityRelationship.json, include.json, tagLabel.json

## ParentMatcher.java
- 이 파일을 씀 (1): service:rules/ LogicOps.java
- 이 파일이 씀 (2): service:/ Entity.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## RuleEngine.java
- 이 파일을 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:apps/bundles/dataContracts/ ResultsContractFreshness.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CheckEntityAttributesImpl.java; service:governance/workflows/elements/triggers/ WorkflowTriggerFilters.java; service:governance/workflows/elements/triggers/impl/ TriggerEntityFilter.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ DataContractRepository.java, DataProductRepository.java, DomainRepository.java, EntityRepository.java; service:mapper/ EntityMapper.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ DataContractRepository.java, EntityRepository.java; service:resources/settings/ SettingsCache.java; service:rules/ LogicOps.java, RuleValidationException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:configuration/ entityRulesSettings.json; schema:entity/data/ dataContract.json; schema:settings/ settings.json; schema:type/ basic.json, status.json

## RuleValidationException.java
- 이 파일을 씀 (2): service:exception/ CatalogGenericExceptionMapper.java; service:rules/ RuleEngine.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:type/ basic.json
