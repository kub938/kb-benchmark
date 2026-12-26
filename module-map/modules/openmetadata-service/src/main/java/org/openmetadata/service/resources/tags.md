# openmetadata-service/src/main/java/org/openmetadata/service/resources/tags

분류(Classification)와 태그(Tag)를 관리하는 REST API. ClassificationResource, TagResource 가 CRUD 를 처리하고 TagLabelUtil 이 태그·용어 라벨을 채우며 파생 태그와 상호 배타 검사를 한다.

## ClassificationMapper.java
- 이 파일을 씀 (2): service:resources/tags/ ClassificationResource.java, TagResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/classification/ createClassification.json; schema:entity/classification/ classification.json

## ClassificationResource.java
- 이 파일을 씀 (1): service:jdbi3/ ClassificationRepository.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ ClassificationRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/tags/ ClassificationMapper.java, TagResource.java; service:security/ Authorizer.java; service:util/ CSVExportResponse.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (7): schema:api/classification/ createClassification.json; schema:api/data/ restoreEntity.json; schema:entity/classification/ classification.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ csvImportResult.json, entityHistory.json, include.json
- API (1): ui:rest/ tagAPI.ts

## TagLabelUtil.java
- 설명: 태그·용어 라벨 유틸. mutuallyExclusive 가 부모 분류의 배타 여부를 판단하고, checkMutuallyExclusiveForUserAppliedTags 가 DERIVED 를 뺀 뒤 용어가 가진 태그를 풀어 checkMutuallyExclusive 로 검사해 충돌 시 IllegalArgumentException 을 던진다. EntityRepository.EntityUpdater.updateTags 가 호출한다.
- 이 파일을 씀 (28): openmetadata-service/src/main/java/org/openmetadata/csv/ CsvEntityDiff.java, CsvUtil.java, EntityCsv.java; service:/ Entity.java; service:governance/approval/ ApprovalGate.java; service:jdbi3/ APIEndpointRepository.java, ApprovedGlossaryTermGuard.java, AssetTagLabelService.java, ClassificationTagDAOs.java, ColumnRepository.java, ContainerRepository.java, DashboardDataModelRepository.java, EntityRepository.java, GlossaryTermPendingLabels.java, GlossaryTermRepository.java, MlModelRepository.java, PipelineRepository.java, SearchIndexRepository.java, TableRepository.java, TestCaseRepository.java, TopicRepository.java; service:resources/domains/ DataProductResource.java; service:resources/dqtests/ TestCaseWriteAuthRequests.java; service:resources/feeds/ SuggestionMapper.java; service:security/policyevaluator/ CreateResourceContext.java; service:tasks/ TaskWorkflowHandler.java; service:util/ EntityFieldUtils.java, LineageUtil.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ CatalogExceptionMessage.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java; service:resources/settings/ SettingsCache.java; service:util/ EntityUtil.java, FullyQualifiedName.java
- 쓰는 스키마 (7): schema:entity/classification/ classification.json, tag.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ include.json, status.json, tagLabel.json

## TagMapper.java
- 이 파일을 씀 (1): service:resources/tags/ TagResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/classification/ createTag.json; schema:entity/classification/ tag.json

## TagResource.java
- 이 파일을 씀 (2): service:jdbi3/ TagRepository.java; service:resources/tags/ ClassificationResource.java
- 이 파일이 씀 (23): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:aicontext/ AIContextFinderAccess.java; service:jdbi3/ ClassificationRepository.java, EntityRepository.java, ListFilter.java, RecognizerFeedbackRepository.java, TagRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/feeds/ MessageParser.java; service:resources/tags/ ClassificationMapper.java, TagMapper.java; service:security/ AuthorizationException.java, Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java; service:seeding/ SeedDataGate.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (13): schema:api/ addTagToAssetsRequest.json; schema:api/classification/ createTag.json, loadTags.json; schema:api/data/ restoreEntity.json; schema:entity/classification/ classification.json, tag.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ bulkOperationResult.json, changeEvent.json, entityHistory.json, include.json, recognizer.json, recognizerFeedback.json
- API (1): ui:rest/ tagAPI.ts
