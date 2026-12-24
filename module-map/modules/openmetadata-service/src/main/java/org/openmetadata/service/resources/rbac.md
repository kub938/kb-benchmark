# openmetadata-service/src/main/java/org/openmetadata/service/resources/rbac

RBAC 설정 REST API. RbacPreferencesResource 가 검색, 지식 그래프, 목록에서 역할과 정책을 적용할지 정하는 rbacPreferences 설정을 읽고 저장한다.

## RbacPreferencesResource.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyenforcement/ PolicyEnforcement.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:api/configuration/ rbacPreferencesUpdate.json; schema:configuration/ rbacPreferences.json; schema:settings/ settings.json
- API (1): ui:rest/ rbacPreferencesAPI.ts
