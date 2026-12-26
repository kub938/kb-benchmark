# 영역: knowledge-docstore

Knowledge pages, the document store, learning resources.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:docstore
문서 저장소 보조 클래스. PersonaLayoutDocument 가 페르소나별 UI 레이아웃 문서 이름과 배정 대상을 다루고, PrivateDocumentType 이 비공개 문서 유형을 구분한다.
- 파일 2개
- 이어진 모듈: service:resources/docstore, schema:type, service:, service:exception

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, DataContractRepository 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡고 DataContractInheritedResultsCleanup 이 상속된 계약 결과를 정리한다.
- 이 영역의 파일 4개 (폴더 전체 224개): DocumentRepository.java, KnowledgeAssetDAOs.java, KnowledgePageRepository.java, LearningResourceRepository.java
- 이어진 모듈: schema:type, service:context/center, service:util, schema:entity/data

## service:resources/docstore
문서 저장소 REST API. DocStoreResource 가 Document 엔티티의 목록·조회·생성·수정을 처리하고 이메일 템플릿 검증(validateEmailTemplate)을 맡는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DocStoreMapper.java, DocStoreResource.java); 새 이름: getAssignedPersonaLayout, requirePublicDocument, storedEntityType, requireAdminForEmailTemplates
- 이어진 모듈: service:jdbi3, schema:email, service:, service:docstore

## service:resources/knowledge
지식 페이지 REST API. KnowledgePageResource 가 페이지 목록과 검색 기반 조회, 계층 구조(listHierarchy) 조회, 생성·수정을 처리하고 KnowledgePageMapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KnowledgePageResource.java); 새 이름: requestExtraction
- 이어진 모듈: schema:type, service:jdbi3, service:security, service:context/center

## service:resources/learning
LearningResourceResource 가 학습 리소스 REST API 를 제공한다. 학습 자료의 목록·조회·생성·수정·삭제·복원과 초기 데이터 적재(initialize)를 맡는다.
- 파일 1개
- 이어진 모듈: service:, service:jdbi3, service:resources, schema:type
