# openmetadata-service/src/main/java/org/openmetadata/service/resources/docstore

문서 저장소 REST API. DocStoreResource 가 Document 엔티티의 목록·조회·생성·수정을 처리하고, 비공개 문서(requirePublicDocument)와 페르소나 레이아웃(getAssignedPersonaLayout)을 구분하며 이메일 템플릿 검증(validateEmailTemplate)과 관리자 확인(requireAdminForEmailTemplates)을 맡는다.

## DocStoreMapper.java
- 이 파일을 씀 (1): service:resources/docstore/ DocStoreResource.java
- 이 파일이 씀 (6): service:/ Entity.java; service:exception/ CustomExceptionMessage.java; service:jdbi3/ DocumentRepository.java; service:mapper/ EntityMapper.java; service:util/email/ DefaultTemplateProvider.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:api/docStore/ createDocument.json; schema:email/ emailTemplate.json, templateValidationReponse.json; schema:entity/docStore/ document.json

## DocStoreResource.java
- 이 파일을 씀 (1): service:jdbi3/ DocumentRepository.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:docstore/ PersonaLayoutDocument.java, PrivateDocumentType.java; service:jdbi3/ DocumentRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/docstore/ DocStoreMapper.java; service:security/ Authorizer.java; service:util/email/ DefaultTemplateProvider.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (7): schema:api/docStore/ createDocument.json; schema:email/ emailTemplate.json, templateValidationReponse.json; schema:entity/docStore/ document.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, include.json
