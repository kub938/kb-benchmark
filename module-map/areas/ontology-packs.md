# 영역: ontology-packs

Bundled ontology packs: their content, the importer that plans them and the job that installs them. Selects the pack install and subclass ITs; every pack's plan is pinned by BundledOntologyPackImportTest.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:ontology
온톨로지 기능 서비스. 네이티브 온톨로지 CSV 와 RDF 읽기, 쓰기, 변경 집합 적용, 개념 바인딩, 릴리스, 대량 편집, 팩 설치, AI 제안 서비스와 관계 유형 검증을 담는다.
- 이 영역의 파일 7개 (폴더 전체 121개): OntologyPackInstallCancelledException.java, OntologyPackInstallJobHandler.java, OntologyPackInstallJobManager.java, OntologyPackInstallations.java, OntologyPackInstaller.java, OntologyPackSliceApplier.java, OntologyPackSlicePlan.java
- 이어진 모듈: schema:api/data, schema:type, service:jdbi3, service:resources/ontology

## service:rdf
RDF 그래프 서비스. 엔티티를 RDF 로 투영해 저장하고, SPARQL 실행과 SHACL 검증, 용어집과 온톨로지 가져오기, 내보내기, 릴리스 투영, 리니지 그래프 조회를 맡는다.
- 이 영역의 파일 1개 (폴더 전체 80개): NativeOntologyRdfImporter.java
- 이어진 모듈: service:ontology, schema:type, schema:api/data, schema:entity/data
