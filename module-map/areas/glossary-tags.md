# 영역: glossary-tags

Glossaries, glossary terms, tags, classifications, recognizers.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 8개 (폴더 전체 187개): ClassificationRepository.java, ClassificationTagDAOs.java, CustomPropertyReferences.java, GlossaryRepository.java, GlossaryTermRepository.java, RecognizerFeedbackRepository.java, TagRepository.java, TermRelationMetadataCodec.java
- 이어진 모듈: schema:type, service:ontology, service:util, service:search

## service:resources/glossary
용어집 REST API. GlossaryResource 와 GlossaryTermResource 가 용어집과 용어의 목록·조회·생성·수정·투표를 처리하고 용어 검색과 관계 유형 사용 수를 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(GlossaryMapper.java, GlossaryResource.java, GlossaryTermMapper.java, GlossaryTermResource.java); 새 이름: exportOntology, queryOntology, ontologyExporter, ontologySparqlQueryService, getOntologySummary, getOntologyDataGraph, OntologyDataQuery, toRequest, authorizeOntologyView, updateTermRelation, removeTermRelationById, updateTermRelationById 외 3개
- 이어진 모듈: schema:type, schema:api/data, service:jdbi3, service:security

## service:resources/tags
분류(Classification)와 태그(Tag)를 관리하는 REST API. ClassificationResource, TagResource 가 CRUD 를 처리하고 TagLabelUtil 이 태그·용어 라벨을 채우며 파생 태그와 상호 배타 검사를 한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ClassificationResource.java, TagLabelUtil.java, TagResource.java); 새 이름: exportCsvAsync, exportCsv, importCsv, importCsvAsync, resolveTagSource, resolveTagSourcesByFqn, isExistingGlossaryTerm, getTagsForValidation, batchFetchDerivedTagsGracefully, ownTagsWith, isSystemGenerated, checkMutuallyExclusiveForUserAppliedTags 외 2개
- 이어진 모듈: service:jdbi3, schema:type, service:util, schema:entity/classification

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, ChildFieldResolver, 정리 작업(EntityRelationshipCleanup), CSV·삭제·이동 메시지, URL 검증과 설명 새니타이저를 둔다.
- 이 영역의 파일 4개 (폴더 전체 92개): GlossaryTermRelationSettingsUtil.java, MoveGlossaryTermMessage.java, MoveGlossaryTermResponse.java, TagUsageCleanup.java
- 이어진 모듈: service:jdbi3, service:apps/bundles/dataRetention, service:exception, service:migration/utils/v203
