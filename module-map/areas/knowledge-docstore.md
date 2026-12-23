# 영역: knowledge-docstore

Knowledge pages, the document store, learning resources.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 3개 (폴더 전체 142개): DocumentRepository.java, KnowledgePageRepository.java, LearningResourceRepository.java
- 이어진 모듈: schema:type, service:util, service:exception, schema:entity/data

## service:resources/docstore
문서 저장소 REST API. DocStoreResource 가 Document 엔티티의 목록·조회·생성·수정을 처리하고 이메일 템플릿 검증(validateEmailTemplate)을 맡는다.
- 파일 2개
- 이어진 모듈: service:jdbi3, schema:email, service:, service:resources

## service:resources/knowledge
지식 페이지 REST API. KnowledgePageResource 가 페이지 목록과 검색 기반 조회, 계층 구조(listHierarchy) 조회, 생성·수정을 처리하고 KnowledgePageMapper 가 변환한다.
- 파일 2개
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, schema:entity/data

## service:resources/learning
LearningResourceResource 가 학습 리소스 REST API 를 제공한다. 학습 자료의 목록·조회·생성·수정·삭제·복원과 초기 데이터 적재(initialize)를 맡는다.
- 파일 1개
- 이어진 모듈: service:, service:jdbi3, service:resources, schema:type
