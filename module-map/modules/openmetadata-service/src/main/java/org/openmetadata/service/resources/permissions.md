# openmetadata-service/src/main/java/org/openmetadata/service/resources/permissions

PermissionsResource 가 사용자 권한 API 를 제공한다. 리소스별 권한 조회, 엔티티 유형 필드 권한, 정책 기준 권한과 권한 평가 디버그를 맡는다.

## PermissionsResource.java
- 설명: 사용자 권한 API. /policies 의 getPermissionForPolicies 가 OperationContext(POLICY, VIEW_ALL) 하나를 만들어 ids 루프에서 authorizer.authorize 에 재사용한 뒤 EntityUtil.populateEntityReferencesById 와 PolicyEvaluator.listPermission 으로 응답을 만든다. 첫 id 허용 후 연산 리스트가 비어 이후 id 의 거부 규칙이 평가되지 않는다.
- 이 파일이 씀 (14): service:/ Entity.java, ResourceRegistry.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, PermissionDebugInfo.java, PermissionDebugService.java, PermissionEvaluationDebugInfo.java, PolicyEvaluator.java, ResourceContext.java, ResourceContextInterface.java, TaskResourceContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:entity/policies/accessControl/ resourceDescriptor.json, resourcePermission.json; schema:entity/tasks/ task.json; schema:type/ entityReference.json, include.json
- API (1): ui:rest/ permissionAPI.ts
