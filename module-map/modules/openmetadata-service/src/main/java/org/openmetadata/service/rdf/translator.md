# openmetadata-service/src/main/java/org/openmetadata/service/rdf/translator

엔티티를 RDF 로 바꾸는 번역기. JsonLdTranslator 가 엔티티를 JSON-LD 와 RDF 모델로 바꾸고, RdfPropertyMapper 가 컨텍스트 정의에 따라 태그, 인증, 참조 등 속성을 트리플로 만든다.

## JsonLdTranslator.java
- 이 파일을 씀 (1): service:rdf/ RdfRepository.java
- 이 파일이 씀 (3): service:rdf/ RdfUtils.java; service:rdf/translator/ RdfPropertyMapper.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## RdfPropertyMapper.java
- 이 파일을 씀 (3): service:rdf/ RdfIndexingFields.java; service:rdf/storage/ JenaFusekiStorage.java; service:rdf/translator/ JsonLdTranslator.java
- 이 파일이 씀 (4): service:/ Entity.java; service:rdf/ RdfUtils.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:entity/classification/ tag.json; schema:entity/data/ glossaryTerm.json; schema:type/ include.json
