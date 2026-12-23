# 영역: ontology

Ontology, relationship types.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
jdbi3 저장소 계층. EntityRepository 와 테이블·대시보드·용어집·태그·KPI 등 엔티티별 Repository, CollectionDAO, ListFilter 가 DB 저장과 조회, 필드 채우기를 맡는다.
- 이 영역의 파일 17개 (폴더 전체 201개): OntologyAxiomRepository.java, OntologyChangeSetRepository.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java, OntologyConceptRepository.java, OntologyDAO.java, OntologyEntityRepository.java, OntologyPropertyRepository.java, OntologyReferenceDAO.java, OntologyReferenceIndex.java, OntologyReleaseDAO.java, OntologyReleaseRepository.java, OntologyRepository.java, OntologyStateDAO.java, OntologyWorkingModel.java, OntologyWorkingState.java, RelationshipTypeRepository.java
- 이어진 모듈: service:ontology, schema:type, service:resources/ontology, schema:entity/data

## service:ontology
온톨로지 서비스. OntologyService 계열, 네이티브 온톨로지 CSV 읽기·쓰기, 대량 편집(OntologyBulk*), 릴리스, 팩, 패턴, AI 제안(OntologyAiService), 데이터 그래프 페이저를 맡는다.
- 파일 108개
- 이어진 모듈: schema:type, schema:entity/data, service:jdbi3, schema:api/data

## service:resources/ontology
온톨로지 REST 리소스. OntologyResource, OntologyConceptResource, OntologyPropertyResource, OntologyAxiomResource, OntologyChangeSetResource, OntologyReleaseResource 와 Mapper 가 API 를 제공한다.
- 파일 22개
- 이어진 모듈: schema:api/data, service:ontology, service:jdbi3, schema:type
