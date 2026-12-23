# 영역: ontology

Ontology, relationship types.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 4개 (폴더 전체 187개): OntologyAxiomRepository.java, OntologyChangeSetRepository.java, OntologyDAO.java, RelationshipTypeRepository.java
- 이어진 모듈: service:ontology, schema:type, service:resources/ontology, service:util

## service:ontology
온톨로지 편집과 AI 제안 서비스. OntologyChangeApplicationService 변경 적용, 대량 CSV 계획·작업(OntologyBulk*), 편집 락, AI 관계·매핑 제안, 팩과 패턴 설치, 관계 타입 검증을 맡는다.
- 파일 79개
- 이어진 모듈: schema:type, schema:entity/data, schema:api/data, service:jdbi3

## service:resources/ontology
온톨로지 REST API. 공리, 변경 세트, 편집 잠금, 일괄 작성, 영향 분석, 팩, 패턴, 구조 비교·병합, 부분집합, AI 제안, RelationshipTypeResource 를 노출한다.
- 파일 17개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(OntologyAiResource.java, OntologyChangeSetMapper.java, OntologyChangeSetResource.java, OntologyImpactResource.java); 새 이름: deriveTermsFromMemories, requireMemoryDerivation, eligibleMemories, authorizeDraftScope, enqueueDerivation, listMemoryProposals, hasOpenOrQueuedProposal, proposal, operationLabel, getMemoryDerivationJob, authorizeMemory, memoryDerivationService 외 3개
- 이어진 모듈: schema:api/data, service:jdbi3, service:security/policyevaluator, service:ontology
