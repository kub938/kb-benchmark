# openmetadata-service/src/main/java/org/openmetadata/service/resources/events

이벤트와 알림 템플릿 REST API. EventResource 가 변경 이벤트를 조회하고 NotificationTemplateResource 가 템플릿의 목록·생성·수정과 미리보기 권한을 처리한다.

## ChangeEventVisibility.java
- 이 파일을 씀 (1): service:resources/events/ EventResource.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityDAO.java, EntityRepository.java; service:security/ Authorizer.java, DefaultAuthorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ ResourceContext.java, ResourceContextInterface.java, RowDecisionGate.java, SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/feed/ conversation.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEvent.json, changeEventType.json, entityReference.json, tagLabel.json

## EventResource.java
- 이 파일이 씀 (8): service:/ Entity.java; service:glossary/ GlossaryTermPropertyVisibility.java; service:jdbi3/ ChangeEventRepository.java; service:resources/ Collection.java; service:resources/events/ ChangeEventVisibility.java; service:security/ Authorizer.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## NotificationTemplateMapper.java
- 이 파일을 씀 (1): service:resources/events/ NotificationTemplateResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (3): schema:api/events/ createNotificationTemplate.json; schema:entity/events/ notificationTemplate.json; schema:type/ basic.json

## NotificationTemplateResource.java
- 이 파일을 씀 (1): service:jdbi3/ NotificationTemplateRepository.java
- 이 파일이 씀 (20): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:alerting/ TemplatePreview.java; service:jdbi3/ EventSubscriptionRepository.java, ListFilter.java, NotificationTemplateRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/events/ NotificationTemplateMapper.java; service:resources/events/subscription/ DestinationTestSecrets.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java; service:util/ JsonPatchUtils.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (14): schema:api/ handlebarsHelpers.json; schema:api/data/ restoreEntity.json; schema:api/events/ createNotificationTemplate.json, notificationTemplateRenderRequest.json, notificationTemplateRenderResponse.json, notificationTemplateSendRequest.json, notificationTemplateValidationRequest.json, notificationTemplateValidationResponse.json; schema:entity/events/ notificationTemplate.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ basic.json, changeSummaryMap.json, entityHistory.json, include.json
- API (1): ui:rest/ notificationtemplateAPI.ts
