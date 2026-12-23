# 영역: ontology

Ontology, relationship types.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 4개 (폴더 전체 175개): OntologyAxiomRepository.java, OntologyChangeSetRepository.java, OntologyDAO.java, RelationshipTypeRepository.java
- 이어진 모듈: service:ontology, schema:type, service:resources/ontology, service:util

## service:ontology
온톨로지 서비스 로직. 변경 세트 적용, 일괄 작성(CSV), 편집 잠금, 삭제 영향 분석(OntologyImpactService), 팩과 패턴, 구조 비교·병합, AI 제안, 관계 유형 검증을 처리한다.
- 파일 72개
- 이어진 모듈: schema:type, schema:api/data, schema:entity/data, service:jdbi3

## service:resources/ontology
온톨로지 REST API. 공리, 변경 세트, 편집 잠금, 일괄 작성, 영향 분석, 팩, 패턴, 구조 비교·병합, 부분집합, AI 제안, RelationshipTypeResource 를 노출한다.
- 파일 17개
- 이어진 모듈: schema:api/data, service:jdbi3, service:security/policyevaluator, service:ontology
