# 영역: glossary-tags

Glossaries, glossary terms, tags, classifications, recognizers.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:glossary
용어집 용어 속성 정의와 값 관리. GlossaryTermPropertyGuard, GlossaryTermPropertyRules 가 검증하고, Resolver, Visibility, CSV, History 클래스가 상속, 노출, 내보내기를 처리한다.
- 파일 25개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryTermPropertyChange.java); 새 이름: normalized
- 이어진 모듈: service:jdbi3, schema:type, schema:entity/data, common/src/main/java/org/openmetadata/common/utils

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, DataContractRepository 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡고 DataContractInheritedResultsCleanup 이 상속된 계약 결과를 정리한다.
- 이 영역의 파일 10개 (폴더 전체 224개): ClassificationRepository.java, ClassificationTagDAOs.java, CustomPropertyReferences.java, GlossaryRepository.java, GlossaryTermPendingLabels.java, GlossaryTermPropertyPurge.java, GlossaryTermRepository.java, RecognizerFeedbackRepository.java, TagRepository.java, TermRelationMetadataCodec.java
- 이어진 모듈: schema:type, service:glossary, service:util, service:search

## service:resources/glossary
용어집 REST API. GlossaryResource 와 GlossaryTermResource 가 용어집과 용어의 목록·조회·생성·수정·투표를 처리하고 용어 검색과 관계 유형 사용 수를 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(GlossaryMapper.java, GlossaryResource.java, GlossaryTermMapper.java, GlossaryTermResource.java); 새 이름: authorizeCreateOrUpdate, authorizeDefinitionsOfPut, getPropertyImpact, exportOntology, queryOntology, ontologyExporter, ontologySparqlQueryService, authorizeCreateOrUpdate, authorizePropertiesOfNewTerm, authorizePropertiesOfPut, retainViewableValues, viewableValues 외 27개
- 이어진 모듈: schema:type, schema:api/data, service:security, service:jdbi3

## service:resources/tags
분류(Classification)와 태그(Tag)를 관리하는 REST API. ClassificationResource, TagResource 가 CRUD 를 처리하고 TagLabelUtil 이 태그·용어 라벨을 채우며 파생 태그와 상호 배타 검사를 한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(ClassificationResource.java, TagLabelUtil.java, TagMapper.java, TagResource.java); 새 이름: exportCsvAsync, exportCsv, importCsv, importCsvAsync, resolveTagSource, resolveTagSourcesByFqn, isExistingGlossaryTerm, getTagsForValidation, batchFetchDerivedTagsGracefully, ownTagsWith, isSystemGenerated, checkMutuallyExclusiveForUserAppliedTags 외 5개
- 이어진 모듈: service:jdbi3, schema:type, service:util, schema:entity/classification

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 ODCSConverter, ODPSConverter 같은 데이터 계약 형식 변환기와 엔티티 관계 정리, 파티션 관리, CSV 메시지 모델이 있다.
- 이 영역의 파일 4개 (폴더 전체 104개): GlossaryTermRelationSettingsUtil.java, MoveGlossaryTermMessage.java, MoveGlossaryTermResponse.java, TagUsageCleanup.java
- 이어진 모듈: service:jdbi3, service:apps/bundles/dataRetention, service:exception, service:migration/utils/v203
