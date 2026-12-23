# 영역: ontology-packs

Bundled ontology packs: their content, the importer that plans them and the job that installs them. Selects the pack install and subclass ITs; every pack's plan is pinned by BundledOntologyPackImportTest.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:ontology
온톨로지 서비스 로직. 변경 세트 적용, 일괄 작성(CSV), 편집 잠금, 삭제 영향 분석(OntologyImpactService), 팩과 패턴, 구조 비교·병합, AI 제안, 관계 유형 검증을 처리한다.
- 이 영역의 파일 2개 (폴더 전체 72개): OntologyPackInstallationService.java, OntologyPackInstaller.java
- 이어진 모듈: schema:type, schema:api/data, common/src/main/java/org/openmetadata/common/utils, service:
