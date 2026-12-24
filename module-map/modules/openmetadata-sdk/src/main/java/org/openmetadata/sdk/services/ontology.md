# openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ontology

Java SDK 의 온톨로지 서비스 클라이언트. OntologyService, OntologyChangeSetService, OntologyBulkService, OntologyPackService, OntologyAiService 등이 온톨로지 REST API 를 호출한다.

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

## OntologyConceptService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createOntologyConcept.json; schema:entity/data/ ontologyConcept.json

## OntologyDeclinedDefinitionService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java
- 쓰는 스키마 (4): schema:api/data/ declineOntologyDefinitions.json, matchOntologyDeclinedDefinitions.json; schema:type/ ontologyDeclinedDefinitionMatches.json, ontologyDeclinedDefinitionPage.json

## OntologyEditLockService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java
- 쓰는 스키마 (2): schema:api/data/ acquireOntologyEditLock.json; schema:type/ ontologyEditLock.json

## OntologyImpactService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java
- 쓰는 스키마 (3): schema:api/data/ deleteOntologyResource.json, ontologyDeleteResult.json, ontologyImpactReport.json

## OntologyPackService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java
- 쓰는 스키마 (4): schema:api/data/ installOntologyPack.json, ontologyPackInstallResult.json, ontologyPackList.json, ontologyPackManifest.json

## OntologyPatternService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java
- 쓰는 스키마 (3): schema:api/data/ instantiateOntologyPattern.json, ontologyPatternInstantiationResult.json, ontologyPatternList.json

## OntologyPropertyService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createOntologyProperty.json; schema:entity/data/ ontologyProperty.json

## OntologyReasoningService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java
- 쓰는 스키마 (2): schema:api/data/ ontologyInferenceExplanation.json, ontologyInferenceExplanationRequest.json

## OntologyReleaseService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java
- 쓰는 스키마 (3): schema:api/data/ ontologyReleaseDiff.json, ontologyReleaseStructureReport.json; schema:entity/data/ ontologyRelease.json

## OntologyService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (12): schema:api/data/ activateOntologyRelease.json, captureOntologyRelease.json, createOntology.json, nativeOntologyImportDetection.json, nativeOntologyImportPreview.json, nativeOntologyImportSummary.json, ontologyProfileReport.json, ontologyWorkingDiff.json, previewNativeOntologyImport.json; schema:entity/data/ ontology.json, ontologyRelease.json; schema:type/ ontologyState.json

## OntologyShapeService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (4): schema:api/data/ createOntologyShape.json, importOntologyShapes.json, ontologyShapeImportResult.json; schema:entity/data/ ontologyShape.json

## RelationshipTypeService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createRelationshipType.json; schema:entity/data/ relationshipType.json
