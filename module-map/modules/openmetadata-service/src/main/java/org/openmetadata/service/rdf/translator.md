# openmetadata-service/src/main/java/org/openmetadata/service/rdf/translator

엔티티를 RDF 로 변환하는 번역기. JsonLdTranslator 와 RdfPropertyMapper 가 JSON-LD 컨텍스트로 속성을 트리플로 만들고 품질·사용량·파이프라인 실행 매퍼가 보조한다.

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
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:rdf/ RdfUtils.java; service:rdf/translator/ RdfActivityMapper.java, RdfContextRegistry.java, RdfJsonNode.java, RdfQualityMapper.java, RdfUsageMapper.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ include.json

## RdfQualityMapper.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/translator/ RdfJsonNode.java

## RdfUsageMapper.java
- 이 파일을 씀 (1): service:rdf/translator/ RdfPropertyMapper.java
- 이 파일이 씀 (1): service:rdf/translator/ RdfJsonNode.java
