# openmetadata-service/src/main/java/org/openmetadata/service/rdf/translator

엔티티 JSON 을 RDF 로 바꾸는 번역기. JsonLdTranslator, RdfPropertyMapper, RdfQualityMapper, RdfUsageMapper, LiveReferenceFilter 가 삭제된 참조를 빼고 트리플을 만든다.

## JsonLdTranslator.java
- 이 파일을 씀 (2): service:rdf/ RdfEntityDiffService.java, RdfRepository.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/ RdfUtils.java; service:rdf/translator/ LiveTagLookup.java, RdfContextRegistry.java, RdfJsonNode.java, RdfPropertyMapper.java, ReferenceScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## LiveReferenceFilter.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (3): service:/ Entity.java; service:rdf/translator/ LiveTagLookup.java, ReferenceScope.java

## LiveTagLookup.java
- 이 파일을 씀 (5): service:rdf/ RdfEntityDiffService.java, RdfRepository.java; service:rdf/translator/ JsonLdTranslator.java, LiveReferenceFilter.java, RdfPropertyMapper.java
- 이 파일이 씀 (2): service:/ Entity.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, include.json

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
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:rdf/ RdfUtils.java; service:rdf/translator/ LiveReferenceFilter.java, LiveTagLookup.java, RdfActivityMapper.java, RdfContextRegistry.java, RdfJsonNode.java, RdfQualityMapper.java, RdfUsageMapper.java, ReferenceScope.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## RdfQualityMapper.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/translator/ RdfJsonNode.java

## RdfUsageMapper.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (1): service:rdf/translator/ RdfJsonNode.java

## ReferenceScope.java
- 이 파일을 씀 (5): service:rdf/ RdfEntityDiffService.java, RdfRepository.java; service:rdf/translator/ JsonLdTranslator.java, LiveReferenceFilter.java, RdfPropertyMapper.java
