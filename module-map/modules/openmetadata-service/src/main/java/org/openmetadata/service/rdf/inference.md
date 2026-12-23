# openmetadata-service/src/main/java/org/openmetadata/service/rdf/inference

RDF 추론 규칙 관리와 구체화. InferenceRuleService, InferenceRuleValidator로 CONSTRUCT 규칙을 검증하고 InferenceMaterializer가 Fuseki에서 실행하며 InferenceRunLock으로 중복 실행을 막는다.

## FixedPointRuleCheck.java
- 이 파일을 씀 (1): service:rdf/inference/ InferenceRuleValidator.java

## InferenceDirtyMarker.java
- 이 파일을 씀 (2): service:rdf/inference/ InferenceRuleRepository.java; service:rdf/storage/ InferenceInvalidatingRdfStorage.java

## InferenceExplanationService.java
- 이 파일을 씀 (1): service:resources/ontology/ OntologyReasoningResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/configuration/rdf/ inferenceRuleStatus.json; schema:api/data/ ontologyInferenceExplanation.json, ontologyInferenceExplanationRequest.json; schema:entity/data/ glossary.json; schema:type/ rdfStatement.json

## InferenceGraphStore.java
- 이 파일을 씀 (2): service:rdf/inference/ InferenceMaterializer.java, InferenceRuleService.java
- 이 파일이 씀 (1): service:rdf/ RdfRepository.java

## InferenceMaterializationQueryBuilder.java
- 이 파일을 씀 (1): service:rdf/inference/ InferenceMaterializer.java
- 이 파일이 씀 (1): service:rdf/inference/ InferenceRuleValidator.java
- 쓰는 스키마 (2): schema:api/configuration/rdf/ inferenceRule.json, inferenceRuleStatus.json

## InferenceMaterializer.java
- 이 파일을 씀 (1): service:rdf/inference/ InferenceRuleService.java
- 이 파일이 씀 (8): service:monitoring/ OntologyMetrics.java; service:rdf/inference/ InferenceGraphStore.java, InferenceMaterializationQueryBuilder.java, InferenceRuleRepository.java, InferenceRunInProgressException.java, InferenceRunLock.java, InferenceRunSupersededException.java; service:rdf/storage/ RdfWriteOutcomeUnknownException.java
- 쓰는 스키마 (2): schema:api/configuration/rdf/ inferenceMaterializationResult.json, inferenceRuleStatus.json

## InferenceRuleRegistry.java
- 이 파일이 씀 (2): service:rdf/inference/ InferenceRuleStarterPack.java, InferenceRuleValidator.java
- 쓰는 스키마 (1): schema:api/configuration/rdf/ inferenceRule.json

## InferenceRuleRepository.java
- 이 파일을 씀 (4): service:rdf/ RdfRepository.java; service:rdf/inference/ InferenceMaterializer.java, InferenceRuleService.java; service:resources/ontology/ OntologyReasoningResource.java
- 이 파일이 씀 (5): service:jdbi3/ RdfInfraDAOs.java; service:rdf/inference/ InferenceDirtyMarker.java, InferenceRuleStarterPack.java, InferenceRuleValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:api/configuration/rdf/ inferenceRule.json, inferenceRuleStatus.json

## InferenceRuleService.java
- 이 파일을 씀 (2): service:apps/bundles/rdf/ RdfInferenceApp.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (6): service:jdbi3/ RdfInfraDAOs.java; service:rdf/ RdfRepository.java; service:rdf/inference/ InferenceGraphStore.java, InferenceMaterializer.java, InferenceRuleRepository.java, InferenceRunLock.java
- 쓰는 스키마 (3): schema:api/configuration/rdf/ inferenceMaterializationResult.json, inferenceRule.json, inferenceRuleStatus.json

## InferenceRuleStarterPack.java
- 이 파일을 씀 (2): service:rdf/inference/ InferenceRuleRegistry.java, InferenceRuleRepository.java
- 이 파일이 씀 (2): service:rdf/inference/ InferenceRuleValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:api/configuration/rdf/ inferenceRule.json

## InferenceRuleValidator.java
- 이 파일을 씀 (5): service:rdf/inference/ InferenceMaterializationQueryBuilder.java, InferenceRuleRegistry.java, InferenceRuleRepository.java, InferenceRuleStarterPack.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:rdf/inference/ FixedPointRuleCheck.java
- 쓰는 스키마 (1): schema:api/configuration/rdf/ inferenceRule.json

## InferenceRunInProgressException.java
- 이 파일을 씀 (2): service:apps/bundles/rdf/ RdfInferenceApp.java; service:rdf/inference/ InferenceMaterializer.java

## InferenceRunLock.java
- 이 파일을 씀 (3): service:rdf/inference/ InferenceMaterializer.java, InferenceRuleService.java; service:rdf/maintenance/ RdfStorageMaintenanceService.java
- 이 파일이 씀 (4): service:apps/bundles/rdf/ RdfReindexRunLock.java; service:apps/bundles/searchIndex/distributed/ ServerIdentityResolver.java; service:jdbi3/ RdfInfraDAOs.java; service:rdf/ RdfBackgroundScheduler.java

## InferenceRunSupersededException.java
- 이 파일을 씀 (2): service:apps/bundles/rdf/ RdfInferenceApp.java; service:rdf/inference/ InferenceMaterializer.java
