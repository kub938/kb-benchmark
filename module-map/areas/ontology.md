# 영역: ontology

Ontology, relationship types.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, DataContractRepository 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡고 DataContractInheritedResultsCleanup 이 상속된 계약 결과를 정리한다.
- 이 영역의 파일 20개 (폴더 전체 224개): OntologyAxiomRepository.java, OntologyChangeSetRepository.java, OntologyConceptBindingDAO.java, OntologyConceptBindingStore.java, OntologyConceptRepository.java, OntologyDAO.java, OntologyDeclinedDefinitionDAO.java, OntologyEntityRepository.java, OntologyPropertyRepository.java, OntologyReferenceDAO.java, OntologyReferenceIndex.java, OntologyReleaseDAO.java, OntologyReleaseRepository.java, OntologyRepository.java, OntologyShapeRepository.java, OntologyStateDAO.java, OntologyWorkingModel.java, OntologyWorkingState.java, RelationshipTypeReferenceGuard.java, RelationshipTypeRepository.java
- 이어진 모듈: service:ontology, schema:type, service:resources/ontology, schema:entity/data

## service:migration/utils/v210
2.1.0 마이그레이션. Conversation V2 전환, 작업 필드 경로 변환, 웹훅 비밀값 암호화, 알림 목적지 id 부여, 사용자 첫 접속 플래그, 사용자 정의 속성 참조와 서비스 FQN 복구 등을 처리한다.
- 이 영역의 파일 1개 (폴더 전체 40개): OntologyRolesMigration.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(ConversationMigration.java, DeltaLakeRetirementMigration.java, OntologyMigration.java, ServiceLineagePipelineHopRepairMigration.java); 새 이름: connectPipelineServiceClient, convertOnce, convert, hasRelationshipTypes, repairUnresolvedInverses, dropDuplicateNames, isSystemDefined, resolveUnresolvedInverses, resolveInverse, pointAtResolvedType, addInverse, copyDirectionalConstraints 외 18개; 없어진 이름: upsert, upsertSql
- 이어진 모듈: service:jdbi3, schema:type, service:, service:exception

## service:ontology
온톨로지 서비스 계층. 변경 세트, 대량 작성, CSV 읽기와 쓰기, 팩 설치, 릴리스 캡처, 바인딩, SHACL 모양 검사, AI 제안, 데이터 그래프 페이지 조회를 맡는다.
- 파일 170개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(OntologyBulkJobManager.java, OntologyChangeApplicationService.java, OntologyCheckReconciler.java, OntologyPackInstallJobManager.java, OntologyReleaseActivation.java); 새 이름: Existing, loadExisting, recordClassFqn, filterClassesInOntology, fqnBelongsToOntology, isDecidingReviewer, requirePublisher, findReviewTask, defaultTaskLookup, isTaskDecidingReviewer, requireCurrentCandidate
- 이어진 모듈: schema:type, schema:entity/data, service:jdbi3, schema:api/data

## service:ontology/sql
온톨로지 바인딩용 SQL 생성 보조. TypedStatement 와 TypedValues 가 값과 SQL 문을 분리하고, SqlEngineFamily 가 DB 엔진별 이름과 인용 방식을 처리한다.
- 파일 9개
- 이어진 모듈: service:ontology, service:exception, schema:entity/data, schema:type

## service:resources/ontology
온톨로지 REST 리소스. Ontology, Concept, Property, Axiom, Shape, ChangeSet, Release, Pack, Pattern, RelationshipType 의 조회와 변경을 제공하고 권한을 확인한다.
- 파일 25개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(OntologyResource.java, RelationshipTypeResource.java, RelationshipTypeSeedLoader.java); 새 이름: createOrIndex; 없어진 이름: createWhenMissing
- 이어진 모듈: schema:api/data, service:ontology, service:jdbi3, schema:type
