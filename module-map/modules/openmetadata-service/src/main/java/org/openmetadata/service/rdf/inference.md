# openmetadata-service/src/main/java/org/openmetadata/service/rdf/inference

RDF 추론 규칙 처리. InferenceRuleRegistry, InferenceRuleRepository 가 규칙을 관리하고 InferenceMaterializer 가 Fuseki 안에서 구체화하며 InferenceExplanationService 가 근거를 설명한다.

## InferenceDirtyMarker.java
- 이 파일을 씀 (2): service:rdf/inference/ InferenceRuleRepository.java; service:rdf/storage/ InferenceInvalidatingRdfStorage.java

## InferenceExplanationService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyReasoningResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/configuration/rdf/ inferenceRuleStatus.json; schema:api/data/ ontologyInferenceExplanation.json, ontologyInferenceExplanationRequest.json; schema:entity/data/ glossary.json; schema:type/ rdfStatement.json

## InferenceMaterializationQueryBuilder.java
- 이 파일을 씀 (1): service:rdf/inference/ InferenceMaterializer.java
- 이 파일이 씀 (1): service:rdf/inference/ InferenceRuleValidator.java
- 쓰는 스키마 (2): schema:api/configuration/rdf/ inferenceRule.json, inferenceRuleStatus.json

## InferenceMaterializer.java
- 이 파일을 씀 (3): service:apps/bundles/rdf/ RdfInferenceApp.java; service:rdf/inference/ InferenceRuleService.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (4): service:monitoring/ OntologyMetrics.java; service:rdf/ RdfRepository.java; service:rdf/inference/ InferenceMaterializationQueryBuilder.java, InferenceRuleRepository.java
- 쓰는 스키마 (3): schema:api/configuration/ rdfConfiguration.json; schema:api/configuration/rdf/ inferenceMaterializationResult.json, inferenceRuleStatus.json

## InferenceRuleRegistry.java
- 이 파일이 씀 (2): service:rdf/inference/ InferenceRuleStarterPack.java, InferenceRuleValidator.java
- 쓰는 스키마 (1): schema:api/configuration/rdf/ inferenceRule.json

## InferenceRuleRepository.java
- 이 파일을 씀 (6): service:apps/bundles/rdf/ RdfInferenceApp.java; service:rdf/ RdfRepository.java; service:rdf/inference/ InferenceMaterializer.java, InferenceRuleService.java; service:resources/ontology/ OntologyReasoningResource.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (5): service:jdbi3/ RdfInfraDAOs.java; service:rdf/inference/ InferenceDirtyMarker.java, InferenceRuleStarterPack.java, InferenceRuleValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/configuration/rdf/ inferenceRule.json, inferenceRuleStatus.json

## InferenceRuleService.java
- 이 파일을 씀 (2): service:apps/bundles/rdf/ RdfInferenceApp.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (2): service:rdf/inference/ InferenceMaterializer.java, InferenceRuleRepository.java
- 쓰는 스키마 (3): schema:api/configuration/rdf/ inferenceMaterializationResult.json, inferenceRule.json, inferenceRuleStatus.json

## InferenceRuleStarterPack.java
- 이 파일을 씀 (2): service:rdf/inference/ InferenceRuleRegistry.java, InferenceRuleRepository.java
- 이 파일이 씀 (2): service:rdf/inference/ InferenceRuleValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:api/configuration/rdf/ inferenceRule.json

## InferenceRuleValidator.java
- 이 파일을 씀 (5): service:rdf/inference/ InferenceMaterializationQueryBuilder.java, InferenceRuleRegistry.java, InferenceRuleRepository.java, InferenceRuleStarterPack.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:api/configuration/rdf/ inferenceRule.json
