# openmetadata-service/src/main/java/org/openmetadata/service/resources/scim

ScimResource 가 SCIM 2.0 프로비저닝 API 를 제공한다. 사용자와 그룹의 목록·생성·수정·삭제·패치를 처리하고 ServiceProviderConfig 와 SCIM 활성 여부를 확인한다.

## ScimResource.java
- 이 파일이 씀 (8): service:exception/ CustomExceptionMessage.java; service:resources/settings/ SettingsCache.java; service:scim/ ScimProvisioningService.java; service:security/ Authorizer.java, IdentityEndpoint.java; service:security/policyevaluator/ OperationContext.java, ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (8): schema:api/scim/ scimGroup.json, scimPatchOp.json, scimUser.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:scim/ scimConfiguration.json; schema:settings/ settings.json; schema:type/ entityReference.json, tagLabel.json
