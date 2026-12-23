# 영역: ontology-packs

Bundled ontology packs: their content, the importer that plans them and the job that installs them. Selects the pack install and subclass ITs; every pack's plan is pinned by BundledOntologyPackImportTest.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:ontology
온톨로지 편집과 AI 제안 서비스. OntologyChangeApplicationService 변경 적용, 대량 CSV 계획·작업(OntologyBulk*), 편집 락, AI 관계·매핑 제안, 팩과 패턴 설치, 관계 타입 검증을 맡는다.
- 이 영역의 파일 2개 (폴더 전체 79개): OntologyPackInstallationService.java, OntologyPackInstaller.java
- 이어진 모듈: schema:type, schema:api/data, common/src/main/java/org/openmetadata/common/utils, service:
