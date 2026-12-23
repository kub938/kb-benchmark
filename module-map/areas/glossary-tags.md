# 영역: glossary-tags

Glossaries, glossary terms, tags, classifications, recognizers.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
(설명 없음)
- 이 영역의 파일 5개 (폴더 전체 142개): ClassificationRepository.java, GlossaryRepository.java, GlossaryTermRepository.java, RecognizerFeedbackRepository.java, TagRepository.java
- 이어진 모듈: schema:type, service:util, service:search, service:exception

## service:resources/glossary
(설명 없음)
- 파일 4개
- 이어진 모듈: schema:type, service:jdbi3, service:util, schema:api/data

## service:resources/tags
(설명 없음)
- 파일 5개
- 이어진 모듈: service:jdbi3, schema:type, schema:entity/classification, service:

## service:util
(설명 없음)
- 이 영역의 파일 4개 (폴더 전체 85개): GlossaryTermRelationSettingsUtil.java, MoveGlossaryTermMessage.java, MoveGlossaryTermResponse.java, TagUsageCleanup.java
- 이어진 모듈: service:jdbi3, service:apps/bundles/dataRetention, service:exception, service:resources/glossary
