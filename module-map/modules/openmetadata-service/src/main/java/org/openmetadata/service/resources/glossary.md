# openmetadata-service/src/main/java/org/openmetadata/service/resources/glossary

용어집 REST API. GlossaryResource 와 GlossaryTermResource 가 용어집과 용어의 목록·조회·생성·수정·투표를 처리하고 용어 검색과 관계 유형 사용 수를 제공한다.

## GlossaryMapper.java
- 이 파일을 씀 (2): service:resources/glossary/ GlossaryResource.java, GlossaryTermResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/data/ createGlossary.json; schema:entity/data/ glossary.json

## GlossaryResource.java
- 이 파일을 씀 (1): service:jdbi3/ GlossaryRepository.java
- 이 파일이 씀 (24): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfigHolder.java; service:glossary/ GlossaryTermPropertyPermissions.java; service:jdbi3/ GlossaryRepository.java, ListFilter.java; service:limits/ Limits.java; service:rdf/ GlossaryOntologyExporter.java, GlossaryRdfImporter.java, OntologySparqlQueryService.java, RdfSerializationFormat.java, SparqlQueryExecutionGuard.java; service:rdf/federation/ SparqlFederationGuard.java; service:resources/ Collection.java, EntityResource.java; service:resources/glossary/ GlossaryMapper.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, SubjectContext.java; service:util/ CSVExportResponse.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (13): schema:api/ voteRequest.json; schema:api/data/ createGlossary.json, glossaryTermPropertyImpact.json, ontologyImportResult.json, restoreEntity.json; schema:api/rdf/ sparqlQuery.json; schema:entity/data/ glossary.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEvent.json, csvImportResult.json, entityHistory.json, entityReference.json, include.json
- API (4): ui:rest/ csvAPI.ts, glossaryAPI.ts, importExportAPI.ts, rdfAPI.ts

## GlossaryTermMapper.java
- 이 파일을 씀 (1): service:resources/glossary/ GlossaryTermResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (4): schema:api/data/ createGlossaryTerm.json; schema:entity/data/ glossaryTerm.json; schema:type/ entityReference.json, termRelation.json

## GlossaryTermResource.java
- 이 파일을 씀 (1): service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (41): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java, ResourceRegistry.java; service:exception/ CatalogExceptionMessage.java, EntityNotFoundException.java; service:glossary/ GlossaryTermPropertyPermissions.java, GlossaryTermPropertyVisibility.java; service:governance/approval/ ApprovalGate.java; service:jdbi3/ EntityRepository.java, GlossaryRepository.java, GlossaryTermPendingLabels.java, GlossaryTermRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/glossary/ GlossaryMapper.java, GlossaryTermMapper.java; service:security/ AuthRequest.java, AuthorizationException.java, AuthorizationLogic.java, Authorizer.java, ChangeActor.java, DefaultAuthorizer.java, ImpersonationContext.java, PatchRequester.java, ViewPermissionFilter.java; service:security/listaccess/ CallerScope.java; service:security/policyevaluator/ CreateResourceContext.java, OperationContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java; service:seeding/ SeedDataGate.java; service:util/ AsyncService.java, EntityUtil.java, MoveGlossaryTermResponse.java, RestUtil.java, WebsocketNotificationHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (26): schema:api/ addGlossaryToAssetsRequest.json, validateGlossaryTagsRequest.json, voteRequest.json; schema:api/data/ createGlossaryTerm.json, glossaryTermMoveCheck.json, glossaryTermPropertyImpact.json, glossaryTermRelationGraph.json, loadGlossary.json, ontologyDataGraph.json, ontologySummary.json, restoreEntity.json, updateTermRelation.json; schema:api/tests/ moveGlossaryTermRequest.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ basic.json, bulkCreateResult.json, bulkOperationResult.json, changeEvent.json, csvImportResult.json, entityHistory.json, entityReference.json, include.json, relationshipTypeUsage.json, termRelation.json
- API (2): ui:rest/ glossaryAPI.ts, importExportAPI.ts
