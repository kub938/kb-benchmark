# 영역: ontology-packs

Bundled ontology packs: their content, the importer that plans them and the job that installs them. Selects the pack install and subclass ITs; every pack's plan is pinned by BundledOntologyPackImportTest.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:ontology
온톨로지 서비스. OntologyService 계열, 네이티브 온톨로지 CSV 읽기·쓰기, 대량 편집(OntologyBulk*), 릴리스, 팩, 패턴, AI 제안(OntologyAiService), 데이터 그래프 페이저를 맡는다.
- 이 영역의 파일 2개 (폴더 전체 108개): OntologyPackInstallations.java, OntologyPackInstaller.java
- 이어진 모듈: schema:type, schema:api/data, service:rdf, service:resources/ontology

## service:rdf
RDF 지식그래프. RdfRepository 와 RdfLiveWriteStore 가 엔티티를 그래프로 쓰고, 용어집·온톨로지 OWL/SKOS 내보내기·가져오기와 SPARQL 질의 서비스를 제공한다.
- 이 영역의 파일 1개 (폴더 전체 69개): NativeOntologyRdfImporter.java
- 이어진 모듈: service:ontology, schema:type, schema:api/data, schema:entity/data
