# 영역: knowledge-docstore

Knowledge pages, the document store, learning resources.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
(설명 없음)
- 이 영역의 파일 3개 (폴더 전체 142개): DocumentRepository.java, KnowledgePageRepository.java, LearningResourceRepository.java
- 이어진 모듈: schema:type, service:util, service:exception, schema:entity/data

## service:resources/docstore
(설명 없음)
- 파일 2개
- 이어진 모듈: service:jdbi3, schema:email, service:, service:resources

## service:resources/knowledge
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, schema:entity/data

## service:resources/learning
(설명 없음)
- 파일 1개
- 이어진 모듈: service:, service:jdbi3, service:resources, schema:type
