# openmetadata-service/src/main/java/org/openmetadata/service/lineage

리니지 노드 ID 를 전체 엔티티 객체로 한꺼번에 채우는 LineageHydrator. 엔티티 유형별로 묶어 조회하고 hydrateAndAuthorize 에서 VIEW_BASIC 권한이 있는 것만 남긴다.

## LineageHydrator.java
- 이 파일을 씀 (1): service:resources/lineage/ LineageResource.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:security/ Authorizer.java; service:security/policyevaluator/ ResourceContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (6): schema:api/lineage/ hydrateLineageRequest.json, hydrateLineageResponse.json; schema:entity/policies/accessControl/ resourceDescriptor.json, resourcePermission.json; schema:type/ entityReference.json, include.json
