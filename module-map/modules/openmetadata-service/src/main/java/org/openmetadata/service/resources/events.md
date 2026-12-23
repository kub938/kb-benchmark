# openmetadata-service/src/main/java/org/openmetadata/service/resources/events

(설명 없음)

## EventResource.java
- 이 파일이 씀 (6): service:/ Entity.java; service:jdbi3/ ChangeEventRepository.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## NotificationTemplateMapper.java
- 이 파일을 씀 (1): service:resources/events/ NotificationTemplateResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (3): schema:api/events/ createNotificationTemplate.json; schema:entity/events/ notificationTemplate.json; schema:type/ basic.json

## NotificationTemplateResource.java
- 이 파일을 씀 (1): service:jdbi3/ NotificationTemplateRepository.java
- 이 파일이 씀 (16): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ ListFilter.java, NotificationTemplateRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/events/ NotificationTemplateMapper.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (14): schema:api/ handlebarsHelpers.json; schema:api/data/ restoreEntity.json; schema:api/events/ createNotificationTemplate.json, notificationTemplateRenderRequest.json, notificationTemplateRenderResponse.json, notificationTemplateSendRequest.json, notificationTemplateValidationRequest.json, notificationTemplateValidationResponse.json; schema:entity/events/ notificationTemplate.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ basic.json, changeSummaryMap.json, entityHistory.json, include.json
- API (1): ui:rest/ notificationtemplateAPI.ts
