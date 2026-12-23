# openmetadata-service/src/main/java/org/openmetadata/service/security/policyenforcement

정책 적용 범위 설정. PolicyEnforcement 가 rbacPreferences 설정을 읽어 검색, 지식 그래프, 목록 같은 노출 지점마다 역할과 정책을 적용할지 알려 준다.

## PolicyEnforcement.java
- 이 파일을 씀 (5): service:rdf/ KnowledgeGraphAccess.java; service:resources/rbac/ RbacPreferencesResource.java; service:resources/settings/ SettingsCache.java; service:search/ SearchUtils.java; service:security/listaccess/ ListAccess.java
- 이 파일이 씀 (1): service:resources/settings/ SettingsCache.java
- 쓰는 스키마 (2): schema:configuration/ rbacPreferences.json; schema:settings/ settings.json
