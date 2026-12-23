# openmetadata-service/src/main/java/org/openmetadata/service/rdf/inference

RDF 추론 결과 설명. InferenceExplanationService 가 구체화된 진술의 근거를 질의하고, InferenceRuleRepository 가 규칙 상태를, InferenceRunLock 이 중복 실행을 막는다.

## InferenceDirtyMarker.java
- 이 파일을 씀 (2): service:rdf/inference/ InferenceRuleRepository.java; service:rdf/storage/ InferenceInvalidatingRdfStorage.java

## InferenceExplanationService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyReasoningResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/configuration/rdf/ inferenceRuleStatus.json; schema:api/data/ ontologyInferenceExplanation.json, ontologyInferenceExplanationRequest.json; schema:entity/data/ glossary.json; schema:type/ rdfStatement.json

## InferenceRuleRepository.java
- 이 파일을 씀 (2): service:rdf/ RdfRepository.java; service:resources/ontology/ OntologyReasoningResource.java
- 이 파일이 씀 (3): service:jdbi3/ RdfInfraDAOs.java; service:rdf/inference/ InferenceDirtyMarker.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/configuration/rdf/ inferenceRule.json, inferenceRuleStatus.json

## InferenceRunLock.java
- 이 파일을 씀 (1): service:rdf/maintenance/ RdfStorageMaintenanceService.java
- 이 파일이 씀 (3): service:apps/bundles/rdf/ RdfReindexRunLock.java; service:jdbi3/ RdfInfraDAOs.java; service:rdf/ RdfBackgroundScheduler.java
