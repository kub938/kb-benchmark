# openmetadata-service/src/main/java/org/openmetadata/service/governance

엔티티 상태 수명주기 정책. EntityLifecycle 이 단계와 허용되는 전이를 정의하고 EntityStatusAdapter 가 생성된 enum 을 전송용 코드로 변환한다.

## EntityLifecycle.java
- 이 파일을 씀 (5): service:governance/approval/ ApprovalGate.java; service:jdbi3/ ContextMemoryRepository.java, EntityRepository.java; service:resources/context/ ContextMemoryResource.java; service:resources/types/ TypeResource.java
- 이 파일이 씀 (1): service:governance/ EntityStatusAdapter.java
- 쓰는 스키마 (1): schema:type/ status.json

## EntityStatusAdapter.java
- 이 파일을 씀 (7): service:governance/ EntityLifecycle.java; service:governance/approval/ ApprovalGate.java; service:governance/workflows/ LifecycleTransitionRuns.java; service:governance/workflows/elements/nodes/automatedTask/impl/ RollbackEntityImpl.java; service:governance/workflows/util/ ApprovedBaseline.java; service:jdbi3/ EntityRepository.java; service:util/ EntityFieldUtils.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
