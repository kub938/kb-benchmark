# 영역: ontology

Ontology, relationship types.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티 저장소 계층. EntityRepository 와 엔티티별 Repository, CollectionDAO 와 DAO 인터페이스가 DB 조회와 저장을 맡고, 태그 적용과 컬럼, 활동 스트림, 리니지, 컨텍스트 메모리를 처리한다.
- 이 영역의 파일 18개 (폴더 전체 211개): OntologyAxiomRepository.java, OntologyChangeSetRepository.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java, OntologyConceptRepository.java, OntologyDAO.java, OntologyEntityRepository.java, OntologyPropertyRepository.java, OntologyReferenceDAO.java, OntologyReferenceIndex.java, OntologyReleaseDAO.java, OntologyReleaseRepository.java, OntologyRepository.java, OntologyStateDAO.java, OntologyWorkingModel.java, OntologyWorkingState.java, RelationshipTypeReferenceGuard.java, RelationshipTypeRepository.java
- 이어진 모듈: service:ontology, schema:type, service:resources/ontology, schema:entity/data

## service:migration/utils/v210
2.1.0 마이그레이션. Conversation V2 전환, 작업 필드 경로 변환, 웹훅 비밀값 암호화, 알림 목적지 id 부여, 사용자 첫 접속 플래그, 사용자 정의 속성 참조와 서비스 FQN 복구 등을 처리한다.
- 이 영역의 파일 1개 (폴더 전체 40개): OntologyRolesMigration.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceLineagePipelineHopRepairMigration.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, schema:type, service:, service:exception

## service:ontology
온톨로지 기능 서비스. 네이티브 온톨로지 CSV 와 RDF 읽기, 쓰기, 변경 집합 적용, 개념 바인딩, 릴리스, 대량 편집, 팩 설치, AI 제안 서비스와 관계 유형 검증을 담는다.
- 파일 121개
- 이어진 모듈: schema:type, schema:entity/data, service:jdbi3, schema:api/data

## service:resources/ontology
온톨로지 REST 리소스. OntologyResource, OntologyConceptResource, OntologyPropertyResource, OntologyAxiomResource, OntologyChangeSetResource, OntologyReleaseResource 와 Mapper 가 API 를 제공한다.
- 파일 22개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 15개 바뀜(OntologyAiResource.java, OntologyAxiomResource.java, OntologyBulkResource.java, OntologyChangeSetResource.java, OntologyConceptResource.java, OntologyEditLockResource.java 외 9개); 새 이름: authorizeListedScopes, glossaryScopeChecks, readableChangeSet, requestedOntologyId, authorizeScopeRead, authorizeGlossaryScope, plannedGlossary, authorizeGlossary, ontologyIdOf, getConceptsBoundToAsset, getDeleteImpact, ontologyIdOf 외 22개
- 이어진 모듈: schema:api/data, service:ontology, service:jdbi3, schema:type
