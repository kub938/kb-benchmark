# openmetadata-service/src/main/java/org/openmetadata/service/rdf/translator

엔티티를 RDF 트리플로 바꾸는 번역기. JsonLdTranslator 와 RdfPropertyMapper 가 속성을 매핑하고 품질, 테스트 결과, 사용량, 테이블 키, 개념 바인딩 매퍼가 추가 사실을 낸다.

## ConceptBindingLookup.java
- 이 파일을 씀 (4): service:rdf/ RdfRepository.java; service:rdf/translator/ DatabaseConceptBindingLookup.java, JsonLdTranslator.java, RdfConceptBindingMapper.java
- 이 파일이 씀 (2): service:/ Entity.java; service:rdf/translator/ DatabaseConceptBindingLookup.java

## DatabaseConceptBindingLookup.java
- 이 파일을 씀 (1): service:rdf/translator/ ConceptBindingLookup.java
- 이 파일이 씀 (5): service:jdbi3/ CollectionDAO.java, EntityDAO.java, OntologyConceptBindingDAO.java; service:ontology/ OntologyReleaseReader.java; service:rdf/translator/ ConceptBindingLookup.java
- 쓰는 스키마 (4): schema:entity/data/ ontologyConcept.json, ontologyProperty.json; schema:type/ ontologyConceptBindings.json, ontologyReleaseMember.json

## JsonLdTranslator.java
- 이 파일을 씀 (2): service:rdf/ RdfEntityDiffService.java, RdfRepository.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ RdfUtils.java; service:rdf/translator/ ConceptBindingLookup.java, LiveTagLookup.java, RdfConceptBindingMapper.java, RdfContextRegistry.java, RdfJsonNode.java, RdfPropertyMapper.java, ReferenceScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## LiveReferenceFilter.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (3): service:/ Entity.java; service:rdf/translator/ LiveTagLookup.java, ReferenceScope.java

## LiveTagLookup.java
- 이 파일을 씀 (6): service:rdf/ RdfEntityDiffService.java, RdfRepository.java; service:rdf/translator/ JsonLdTranslator.java, LiveReferenceFilter.java, RdfPropertyMapper.java, RdfTestResultMapper.java
- 이 파일이 씀 (2): service:/ Entity.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, include.json

## RdfActivityMapper.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/translator/ RdfJsonNode.java

## RdfConceptBindingMapper.java
- 이 파일을 씀 (2): service:rdf/ RdfOwnedResources.java; service:rdf/translator/ JsonLdTranslator.java
- 이 파일이 씀 (4): service:ontology/ OntologyBindingRules.java; service:rdf/ RdfUtils.java; service:rdf/translator/ ConceptBindingLookup.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ ontologyConceptBindings.json

## RdfContextRegistry.java
- 이 파일을 씀 (2): service:rdf/translator/ JsonLdTranslator.java, RdfPropertyMapper.java

## RdfJsonNode.java
- 이 파일을 씀 (7): service:rdf/translator/ JsonLdTranslator.java, RdfActivityMapper.java, RdfPropertyMapper.java, RdfQualityMapper.java, RdfTableKeyMapper.java, RdfTestResultMapper.java, RdfUsageMapper.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## RdfPropertyMapper.java
- 이 파일을 씀 (3): service:rdf/ RdfIndexingFields.java; service:rdf/storage/ RdfEntityScope.java; service:rdf/translator/ JsonLdTranslator.java
- 이 파일이 씀 (18): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:rdf/ RdfOwnedResources.java, RdfUtils.java; service:rdf/translator/ LiveReferenceFilter.java, LiveTagLookup.java, RdfActivityMapper.java, RdfContextRegistry.java, RdfJsonNode.java, RdfQualityMapper.java, RdfTableKeyMapper.java, RdfTestResultMapper.java, RdfUsageMapper.java, ReferenceScope.java; service:search/ SearchIndexUtils.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, ServiceEntityInterface.java
- 쓰는 스키마 (1): schema:entity/ai/ aiSkill.json

## RdfQualityMapper.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (1): service:rdf/translator/ RdfJsonNode.java

## RdfTableKeyMapper.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ RdfUtils.java; service:rdf/translator/ RdfJsonNode.java; service:util/ FullyQualifiedName.java

## RdfTestResultMapper.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (6): service:/ Entity.java; service:rdf/ RdfQualityEvidence.java, RdfUtils.java; service:rdf/translator/ LiveTagLookup.java, RdfJsonNode.java; service:resources/feeds/ MessageParser.java
- 쓰는 스키마 (1): schema:tests/ testCaseResolutionStatus.json

## RdfUsageMapper.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (1): service:rdf/translator/ RdfJsonNode.java

## ReferenceScope.java
- 이 파일을 씀 (5): service:rdf/ RdfEntityDiffService.java, RdfRepository.java; service:rdf/translator/ JsonLdTranslator.java, LiveReferenceFilter.java, RdfPropertyMapper.java
