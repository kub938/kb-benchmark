# 영역: ontology-packs

Bundled ontology packs: their content, the importer that plans them and the job that installs them. Selects the pack install and subclass ITs; every pack's plan is pinned by BundledOntologyPackImportTest.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:ontology
온톨로지 서비스 계층. 변경 세트, 대량 작성, CSV 읽기와 쓰기, 팩 설치, 릴리스 캡처, 바인딩, SHACL 모양 검사, AI 제안, 데이터 그래프 페이지 조회를 맡는다.
- 이 영역의 파일 7개 (폴더 전체 170개): OntologyPackInstallCancelledException.java, OntologyPackInstallJobHandler.java, OntologyPackInstallJobManager.java, OntologyPackInstallations.java, OntologyPackInstaller.java, OntologyPackSliceApplier.java, OntologyPackSlicePlan.java
- 이어진 모듈: schema:api/data, schema:type, service:jdbi3, service:resources/ontology

## service:rdf
RDF 와 온톨로지 변환 및 SPARQL 계층. GlossaryOntologyExporter, GlossaryOntologyModelBuilder, RelationshipTypeRdfWriter, OwlEntityDeclarations 가 용어집과 관계 타입을 OWL 로 내보내고, RdfRepository 와 RdfSparqlService 가 SPARQL 질의를 실행한다.
- 이 영역의 파일 1개 (폴더 전체 88개): NativeOntologyRdfImporter.java
- 이어진 모듈: service:ontology, schema:type, schema:api/data, schema:entity/data
