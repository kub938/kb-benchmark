# openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ontology

SDK 의 온톨로지 서비스 클라이언트 모음. 추론 규칙, 공리, 변경 세트, 편집 잠금, 일괄 작성, 패턴, 팩, AI 제안, 관계 유형 REST API 를 감싼다.

## InferenceRuleService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java
- 쓰는 스키마 (4): schema:api/configuration/rdf/ inferenceMaterializationResult.json, inferenceRule.json, inferenceRuleList.json, inferenceRuleStatus.json

## OntologyAiService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java
- 쓰는 스키마 (8): schema:api/data/ ontologyDomainDraftRequest.json, ontologyDomainDraftResult.json, ontologyMappingSuggestionList.json, ontologyMappingSuggestionRequest.json, ontologyNaturalLanguageQueryRequest.json, ontologyNaturalLanguageQueryResult.json, ontologyRelationshipSuggestionList.json, ontologyRelationshipSuggestionRequest.json

## OntologyAxiomService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (3): schema:api/data/ createOntologyAxiom.json, ontologyProfileReport.json; schema:entity/data/ ontologyAxiom.json

## OntologyBulkService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java
- 쓰는 스키마 (6): schema:api/data/ ontologyBulkJob.json, ontologyBulkJobList.json, ontologyBulkRequest.json, ontologyBulkResultArtifact.json, ontologyBulkSubmission.json, ontologyBulkTemplate.json

## OntologyChangeSetService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (5): schema:api/data/ applyOntologyChangeSet.json, createOntologyChangeSet.json, ontologyChangeSetCommand.json, updateOntologyChangeSet.json; schema:entity/data/ ontologyChangeSet.json

## OntologyEditLockService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java
- 쓰는 스키마 (2): schema:api/data/ acquireOntologyEditLock.json; schema:type/ ontologyEditLock.json

## OntologyImpactService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java
- 쓰는 스키마 (3): schema:api/data/ deleteOntologyResource.json, ontologyDeleteResult.json, ontologyImpactReport.json

## OntologyModelingService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java
- 쓰는 스키마 (2): schema:api/data/ ontologyIriPreview.json, ontologyIriPreviewRequest.json

## OntologyPackService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java
- 쓰는 스키마 (4): schema:api/data/ installOntologyPack.json, ontologyPackInstallResult.json, ontologyPackList.json, ontologyPackManifest.json

## OntologyPatternService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java
- 쓰는 스키마 (3): schema:api/data/ instantiateOntologyPattern.json, ontologyPatternInstantiationResult.json, ontologyPatternList.json

## OntologyReasoningService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java
- 쓰는 스키마 (2): schema:api/data/ ontologyInferenceExplanation.json, ontologyInferenceExplanationRequest.json

## OntologyStructureService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java
- 쓰는 스키마 (4): schema:api/data/ mergeOntologyStructure.json, ontologyStructuralDiff.json, ontologyStructuralDiffRequest.json, ontologyStructuralMergeResult.json

## OntologySubsetService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java
- 쓰는 스키마 (2): schema:api/data/ buildOntologySubset.json, ontologySubsetResult.json

## RelationshipTypeService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createRelationshipType.json; schema:entity/data/ relationshipType.json
