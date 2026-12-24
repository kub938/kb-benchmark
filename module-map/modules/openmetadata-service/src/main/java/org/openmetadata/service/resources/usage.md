# openmetadata-service/src/main/java/org/openmetadata/service/resources/usage

엔티티 사용량(Usage)을 기록하고 조회하는 REST API. UsageResource 가 ID 나 이름 기준으로 사용 통계를 저장하며 교착 상태 재시도와 백분위 계산을 한다.

## UsageResource.java
- 이 파일이 씀 (7): service:/ Entity.java; service:jdbi3/ UsageRepository.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ RestUtil.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ dailyCount.json, entityUsage.json
