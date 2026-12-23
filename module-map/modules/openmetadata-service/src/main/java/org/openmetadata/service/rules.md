# openmetadata-service/src/main/java/org/openmetadata/service/rules

엔티티 규칙(RuleEngine)을 JsonLogic 으로 평가하는 모듈. LogicOps 가 사용자 정의 연산을 더하고 RuleEngine 이 생성·수정 시 시맨틱 규칙을 검사해 RuleValidationException 을 던진다.

## JsonLogicUtils.java
- 이 파일을 씀 (1): service:rules/ LogicOps.java
- 이 파일이 씀 (2): service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## LogicOps.java
- 설명: RuleEngine 이 쓰는 JsonLogic 사용자 정의 연산을 등록한다. validateDataProductDomainMatch 는 자산 도메인 ID 와 Data Product 도메인(CONTAINS 관계 조회) ID 가 Collections.disjoint 가 아닌지만 보고 도메인 계층은 보지 않는다. entityRulesSettings.json 의 Data Product Domain Validation 규칙이 이 연산을 쓴다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (2): service:resources/system/ SystemResource.java; service:rules/ RuleEngine.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ DomainRepository.java; service:rules/ JsonLogicUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:type/ entityReference.json, entityRelationship.json, include.json, tagLabel.json

## RuleEngine.java
- 설명: JsonLogic 규칙을 엔티티 맵에 적용한다. apply 는 규칙을 unescape 해 평가하고 예외가 나면 false 를 돌려준다. evaluate 계열은 플랫폼·데이터 계약 시맨틱 규칙을 검사해 RuleValidationException 을 던진다. CheckEntityAttributesImpl, TriggerEntityFilter, WorkflowTriggerFilters, MetadataCollectionService 가 apply 를 부른다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CreateEntityTool.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:apps/bundles/dataContracts/ ResultsContractFreshness.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CheckEntityAttributesImpl.java; service:governance/workflows/elements/triggers/ WorkflowTriggerFilters.java; service:governance/workflows/elements/triggers/impl/ TriggerEntityFilter.java; service:governance/workflows/metadata/ MetadataCollectionService.java; service:jdbi3/ DataContractRepository.java, DataProductRepository.java, DomainRepository.java, EntityRepository.java; service:mapper/ EntityMapper.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ DataContractRepository.java, EntityRepository.java; service:resources/settings/ SettingsCache.java; service:rules/ LogicOps.java, RuleValidationException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:configuration/ entityRulesSettings.json; schema:entity/data/ dataContract.json; schema:settings/ settings.json; schema:type/ basic.json, status.json

## RuleValidationException.java
- 이 파일을 씀 (2): service:exception/ CatalogGenericExceptionMapper.java; service:rules/ RuleEngine.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:type/ basic.json
