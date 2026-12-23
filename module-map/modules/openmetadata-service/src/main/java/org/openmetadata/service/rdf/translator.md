# openmetadata-service/src/main/java/org/openmetadata/service/rdf/translator

엔티티를 RDF 트리플로 바꾸는 번역기. JsonLdTranslator, RdfPropertyMapper가 속성을 매핑하고 RdfActivityMapper(PROV 실행), RdfQualityMapper(품질 측정), RdfUsageMapper를 쓴다.

## JsonLdTranslator.java
- 이 파일을 씀 (2): service:rdf/ RdfEntityDiffService.java, RdfRepository.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ RdfUtils.java; service:rdf/translator/ RdfContextRegistry.java, RdfJsonNode.java, RdfPropertyMapper.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## RdfActivityMapper.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/translator/ RdfJsonNode.java

## RdfContextRegistry.java
- 이 파일을 씀 (2): service:rdf/translator/ JsonLdTranslator.java, RdfPropertyMapper.java

## RdfJsonNode.java
- 이 파일을 씀 (5): service:rdf/translator/ JsonLdTranslator.java, RdfActivityMapper.java, RdfPropertyMapper.java, RdfQualityMapper.java, RdfUsageMapper.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## RdfPropertyMapper.java
- 이 파일을 씀 (3): service:rdf/ RdfIndexingFields.java; service:rdf/storage/ JenaFusekiStorage.java; service:rdf/translator/ JsonLdTranslator.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:rdf/ RdfUtils.java; service:rdf/translator/ RdfActivityMapper.java, RdfContextRegistry.java, RdfJsonNode.java, RdfQualityMapper.java, RdfRealizationMapper.java, RdfUsageMapper.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ include.json

## RdfQualityMapper.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/translator/ RdfJsonNode.java

## RdfRealizationMapper.java
- 이 파일을 씀 (2): service:rdf/ GlossaryOntologyModelBuilder.java; service:rdf/translator/ RdfPropertyMapper.java
- 쓰는 스키마 (1): schema:type/ assetRealization.json

## RdfUsageMapper.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (1): service:rdf/translator/ RdfJsonNode.java
