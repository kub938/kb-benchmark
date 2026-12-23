# 영역: glossary-tags

Glossaries, glossary terms, tags, classifications, recognizers.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티 저장소 계층. EntityRepository 와 엔티티별 Repository, CollectionDAO 와 DAO 인터페이스가 DB 조회와 저장을 맡고, 태그 적용과 컬럼, 활동 스트림, 리니지, 컨텍스트 메모리를 처리한다.
- 이 영역의 파일 9개 (폴더 전체 211개): ClassificationRepository.java, ClassificationTagDAOs.java, CustomPropertyReferences.java, GlossaryRepository.java, GlossaryTermPendingLabels.java, GlossaryTermRepository.java, RecognizerFeedbackRepository.java, TagRepository.java, TermRelationMetadataCodec.java
- 이어진 모듈: schema:type, service:util, service:search, service:ontology

## service:resources/glossary
용어집 REST API. GlossaryResource 와 GlossaryTermResource 가 용어집과 용어의 목록·조회·생성·수정·투표를 처리하고 용어 검색과 관계 유형 사용 수를 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(GlossaryResource.java, GlossaryTermMapper.java, GlossaryTermResource.java); 새 이름: exportOntology, queryOntology, ontologyExporter, ontologySparqlQueryService, providerValue, getOntologySummary, getOntologyDataGraph, OntologyDataQuery, toRequest, authorizeOntologyView, listGlossaryTermPendingAssets, requireParent 외 8개
- 이어진 모듈: schema:type, schema:api/data, service:security, service:jdbi3

## service:resources/tags
분류(Classification)와 태그(Tag)를 관리하는 REST API. ClassificationResource, TagResource 가 CRUD 를 처리하고 TagLabelUtil 이 태그·용어 라벨을 채우며 파생 태그와 상호 배타 검사를 한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(ClassificationResource.java, TagLabelUtil.java, TagMapper.java, TagResource.java); 새 이름: exportCsvAsync, exportCsv, importCsv, importCsvAsync, resolveTagSource, resolveTagSourcesByFqn, isExistingGlossaryTerm, getTagsForValidation, batchFetchDerivedTagsGracefully, ownTagsWith, isSystemGenerated, checkMutuallyExclusiveForUserAppliedTags 외 5개
- 이어진 모듈: service:jdbi3, schema:type, service:util, schema:entity/classification

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 이 영역의 파일 4개 (폴더 전체 102개): GlossaryTermRelationSettingsUtil.java, MoveGlossaryTermMessage.java, MoveGlossaryTermResponse.java, TagUsageCleanup.java
- 이어진 모듈: service:jdbi3, service:apps/bundles/dataRetention, service:exception, service:migration/utils/v203
