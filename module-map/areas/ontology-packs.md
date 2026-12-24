# 영역: ontology-packs

Bundled ontology packs: their content, the importer that plans them and the job that installs them. Selects the pack install and subclass ITs; every pack's plan is pinned by BundledOntologyPackImportTest.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:ontology
온톨로지 서비스 계층. 변경 세트, 대량 작성, CSV 읽기와 쓰기, 팩 설치, 릴리스 캡처, 바인딩, SHACL 모양 검사, AI 제안, 데이터 그래프 페이지 조회를 맡는다.
- 이 영역의 파일 7개 (폴더 전체 170개): OntologyPackInstallCancelledException.java, OntologyPackInstallJobHandler.java, OntologyPackInstallJobManager.java, OntologyPackInstallations.java, OntologyPackInstaller.java, OntologyPackSliceApplier.java, OntologyPackSlicePlan.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(OntologyBulkJobManager.java, OntologyChangeApplicationService.java, OntologyCheckReconciler.java, OntologyPackInstallJobManager.java, OntologyReleaseActivation.java); 새 이름: Existing, loadExisting, recordClassFqn, filterClassesInOntology, fqnBelongsToOntology, isDecidingReviewer, requirePublisher, findReviewTask, defaultTaskLookup, isTaskDecidingReviewer, requireCurrentCandidate
- 이어진 모듈: schema:api/data, schema:type, service:jdbi3, service:resources/ontology

## service:rdf
RDF 와 온톨로지 변환 및 SPARQL 계층. 용어집과 릴리스를 OWL, SKOS, SHACL 로 내보내거나 가져오고, RdfRepository 와 SparqlService 가 Fuseki 질의를 실행한다.
- 이 영역의 파일 1개 (폴더 전체 87개): NativeOntologyRdfImporter.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 8개 바뀜(KnowledgeGraphAccess.java, RdfIndexingFields.java, RdfOwnedResources.java, RdfProjectionLoaders.java, RdfRepository.java, RdfSourceNormalizer.java 외 2개); 새 이름: PolicyFilterState, checkPolicyFilter, policyFilterValidation, enablementWarnings, policyFilterWarning, missingFilter, lifeCycleParts, refreshPolicyAstSupport, keepFirstValueFor, blankSignature, signatureValue, digest 외 7개
- 이어진 모듈: service:ontology, schema:type, schema:api/data, schema:entity/data
