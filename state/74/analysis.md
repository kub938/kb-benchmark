## 문제

`GET /v1/permissions/policies?ids=A,B` 로 여러 정책을 조회하면, 첫 정책(A)이 허용된 뒤 두 번째 이후 정책(B)은 거부(Deny) 규칙은 물론 허용 규칙도 평가하지 않는다. 그래서 A는 볼 수 있고 B는 조건부 거부 규칙 때문에 볼 수 없는 사용자가 `ids=A,B` 로 호출하면 200 이 나오고, `ids=B` 만 호출하면 403 이 나온다. 순서를 `B,A` 로 바꾸면 403 이다.

## 문제 원인

원인은 한 군데이고 단계로 이어진다.

1. `PermissionsResource.getPermissionForPolicies` 는 `OperationContext` 를 루프 밖에서 **한 번만** 만들고, `ids` 마다 같은 인스턴스를 `authorizer.authorize` 에 넘긴다 (`PermissionsResource.java:245-250`).
2. `OperationContext` 는 요청 연산 목록 `operations` 를 가변 `ArrayList` 로 들고 있고, `getOperations()` 가 그 리스트를 그대로 돌려준다 (`OperationContext.java:21-28`, `OperationContext.java:35-46`). 즉 `OperationContext` 는 **한 번의 평가 전용으로 소모되는 객체**다.
3. 허용 규칙이 맞으면 `CompiledRule.evaluateAllowRule` 이 `iterator.remove()` 로 그 연산을 리스트에서 지운다 (`CompiledRule.java:223-232`). 정책 A가 `VIEW_ALL` 을 허용하면 공유 `operations` 가 빈 리스트가 된다.
4. 다음 id(B)를 평가할 때 `PolicyEvaluator.evaluatePolicies` 의 루프 조건이 `policies.hasNext() && !operationContext.getOperations(resourceContext).isEmpty()` 이다 (`PolicyEvaluator.java:145`). 리스트가 이미 비어 있으니 **거부 평가 단계에서 규칙을 한 개도 보지 않는다**. 그래서 `evaluateDenyRule` 의 `PolicyDeniedException` 이 발생하지 않는다.
5. 이어지는 허용 평가도 같은 이유로 건너뛰고, 마지막 검사 `!operationContext.getOperations(resourceContext).isEmpty()` 가 false 라서 `AuthorizationException` 도 던지지 않는다 (`PolicyEvaluator.java:109-115`). B는 통과한다.

B 하나만 호출하면 `operations` 가 `[VIEW_ALL]` 로 시작하므로 정상적으로 거부 규칙이 평가되어 403 이 된다.

참고: 같은 코드베이스의 `DefaultAuthorizer.authorizeRequests` 는 `AuthRequest` 마다 별도 `OperationContext` 를 쓰고 ANY 에서도 첫 허용에서 멈추지 않는 등 이 문제를 이미 의식한 주석이 있다 (`DefaultAuthorizer.java:203-224`). `/policies` 엔드포인트만 그렇게 되어 있지 않다.

## 결과

볼 권한이 없는 정책(거부 규칙이 걸린 정책)의 권한 정보(`ResourcePermission` 목록)를, 볼 수 있는 정책 ID 를 앞에 붙이는 것만으로 읽을 수 있다. 권한 우회(정보 노출)다. 모두 볼 수 있는 경우의 200 동작은 영향이 없다.

## 모듈 관계

- PermissionsResource.getPermissionForPolicies → OperationContext: 루프 밖에서 한 번 생성해 모든 id 에 재사용 [이슈 지점]
- PermissionsResource.getPermissionForPolicies → Authorizer.authorize (DefaultAuthorizer): id 마다 호출, 같은 OperationContext 전달
- DefaultAuthorizer.authorizeSubject → PolicyEvaluator.hasPermission: 관리자가 아니면 거부 평가 후 허용 평가
- PolicyEvaluator.evaluatePolicies → CompiledRule.evaluateDenyRule / evaluateAllowRule: 규칙 평가. 루프 조건이 `operations` 비어 있는지에 의존 [이슈 지점]
- CompiledRule.evaluateAllowRule → OperationContext.operations: 허용된 연산을 `iterator.remove()` 로 삭제 (공유 상태 변경) [이슈 지점]
- PermissionsResource.getPermissionForPolicies → EntityUtil.populateEntityReferencesById: 인가 통과 후 정책 참조를 채움
- PermissionsResource.getPermissionForPolicies → PolicyEvaluator.listPermission(List<EntityReference>): 정책들의 규칙을 합쳐 ResourcePermission 목록 반환
- DefaultAuthorizer.authorizeRequests → PolicyEvaluator.hasPermission: AuthRequest 별 OperationContext 사용 (비교 대상, 같은 클래스 사용처)

## 동작 흐름

1. 사용자가 정책 A(볼 수 있음), B(조건부 Deny 규칙으로 볼 수 없음)를 `ids=A,B` 로 요청한다.
2. `getPermissionForPolicies` 가 `new OperationContext(Entity.POLICY, VIEW_ALL)` 를 한 번 만든다. `operations = [VIEW_ALL]`.
3. id=A: `authorizer.authorize` → `PolicyEvaluator.hasPermission`. 거부 평가에서 걸리는 규칙이 없고, 허용 평가에서 `evaluateAllowRule` 이 `VIEW_ALL` 을 리스트에서 제거한다. `operations = []`. A 통과.
4. id=B: 같은 `OperationContext` 로 `hasPermission` 이 호출된다. **[증상 발생]** `evaluatePolicies` 의 `!getOperations().isEmpty()` 가 false 라서 거부 규칙을 평가하지 않고, 허용 평가도 건너뛰며, 남은 연산이 없으니 `AuthorizationException` 도 없다. B 통과.
5. `populateEntityReferencesById` 로 A, B 참조를 만들고 `PolicyEvaluator.listPermission` 이 둘의 권한을 계산해 200 으로 반환한다.
6. 비교: `ids=B` 만 요청하면 3단계가 없으므로 `operations=[VIEW_ALL]` 에서 B의 거부 규칙이 평가되어 `PolicyDeniedException` → 403.

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/resources/permissions/PermissionsResource.java
- 종류: REST 리소스 (`/v1/permissions`)
- 역할: 사용자/리소스/정책 기준 권한 조회 API. `/policies` 는 지정한 정책들이 주는 권한을 보여 준다.
- 입력: `ids` 쿼리 파라미터(`List<UUID>`), `SecurityContext`
- 동작: 호출자가 각 정책에 `VIEW_ALL` 권한이 있는지 id 마다 `authorizer.authorize` 로 확인한 뒤 권한 목록을 만든다.
- 출력: `ResultList<ResourcePermission>`
- 이슈 관계: **고칠 곳.** `OperationContext` 하나를 모든 id 가 공유한다.

```java
245    OperationContext operationContext =
246        new OperationContext(Entity.POLICY, MetadataOperation.VIEW_ALL);
247    for (UUID id : ids) {
248      ResourceContext<?> resourceContext = new ResourceContext(Entity.POLICY, id, null);
249      authorizer.authorize(securityContext, operationContext, resourceContext);   // 문제: 소모된 operationContext 재사용
250    }
251    List<EntityReference> policies = EntityUtil.populateEntityReferencesById(ids, Entity.POLICY);
252    return new ResultList<>(PolicyEvaluator.listPermission(policies));
```

### openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/OperationContext.java
- 종류: 값 객체(인가 요청 컨텍스트)
- 역할: 리소스 유형과 요청한 `MetadataOperation` 목록을 담는다. 평가 중 허용된 연산이 목록에서 지워지는, 한 번만 쓰는 상태 객체다.
- 입력: 리소스 이름, 연산 varargs 또는 JsonPatch
- 동작: 생성자가 연산을 새 `ArrayList` 에 복사하고, `getOperations` 는 그 리스트를 그대로 반환(PATCH 이면 지연 계산).
- 출력: 가변 `List<MetadataOperation>`
- 이슈 관계: 소모성 상태의 보관처. 재사용 방지 또는 복제 지점의 후보.

```java
21  List<MetadataOperation> operations; // All requested operations
...
24  public OperationContext(@NonNull String resource, MetadataOperation... operations) {
25    this.resource = resource;
26    this.operations = new ArrayList<>();
27    this.operations.addAll(List.of(operations));
28  }
35  public List<MetadataOperation> getOperations(ResourceContextInterface resourceContext) {
37    if (operations != null) {
38      return operations;      // 내부 가변 리스트를 그대로 노출
```

### openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/CompiledRule.java
- 종류: 정책 규칙 평가기
- 역할: 규칙 하나(효과, 리소스, 연산, 조건)를 평가한다.
- 입력: `OperationContext`, `SubjectContext`, `ResourceContextInterface`, `PolicyContext`
- 동작: Deny 규칙은 연산이 맞고 조건이 맞으면 `PolicyDeniedException`. Allow 규칙은 맞는 연산을 `iterator.remove()` 로 지운다.
- 출력: 예외 또는 `OperationContext.operations` 변경
- 이슈 관계: 공유 상태를 변경하는 곳. 단건 인가에서는 의도된 동작이다.

```java
223    Iterator<MetadataOperation> iterator =
224        operationContext.getOperations(resourceContext).listIterator();
225    while (iterator.hasNext()) {
226      MetadataOperation operation = iterator.next();
227      if (matchOperation(operation)
228          && matchExpression(policyContext, subjectContext, resourceContext)) {
229        LOG.debug("operation {} allowed", operation);
230        iterator.remove();        // 허용된 연산을 공유 리스트에서 삭제
```

### openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/PolicyEvaluator.java
- 종류: 정책 평가 엔진(정적 유틸)
- 역할: 주체의 정책을 Deny 먼저, Allow 다음 순서로 평가한다. `listPermission(List<EntityReference>)` 는 `/policies` 응답을 만든다.
- 입력: `SubjectContext`, `ResourceContextInterface`, `OperationContext`
- 동작: `evaluatePolicies` 가 남은 연산이 있는 동안만 정책을 순회하고, 마지막에 남은 연산이 있으면 `AuthorizationException`.
- 출력: 예외 없음 = 허용
- 이슈 관계: 남은 연산이 비어 있으면 Deny 평가까지 통째로 건너뛴다. 이슈의 증상이 나타나는 직접 지점.

```java
103    evaluateDenySubjectPolicies(subjectContext, resourceContext, operationContext);
105    if (!allowedWithoutRules) {
107      evaluateAllowSubjectPolicies(subjectContext, resourceContext, operationContext);
109      if (!operationContext.getOperations(resourceContext).isEmpty()) {   // 비어 있으면 예외 없음
...
145    while (policies.hasNext() && !operationContext.getOperations(resourceContext).isEmpty()) {
```

### openmetadata-service/src/main/java/org/openmetadata/service/security/DefaultAuthorizer.java
- 종류: 서비스(Authorizer 구현)
- 역할: 관리자 여부 확인 후 `PolicyEvaluator.hasPermission` 으로 인가한다.
- 입력/출력: `authorize(SecurityContext, OperationContext, ResourceContextInterface)`, 예외로 거부 표현
- 동작: `authorizeSubject` 가 `OperationContext` 를 그대로 `PolicyEvaluator` 에 전달한다. 복제하지 않는다.
- 이슈 관계: 고칠 수 있는 대안 위치(호출 쪽 말고 여기서 방어). `authorizeRequests` 는 `AuthRequest` 별 컨텍스트를 쓰는 대조 사례이다.

## 추가로 확인할 점

- 고치는 위치 선택(`PermissionsResource` 루프 안에서 id 마다 새 `OperationContext` 생성 vs `authorizeSubject` 에서 복제)은 코드만으로 정하지 않았다. 다른 호출자 중 `OperationContext` 를 루프에서 재사용하는 곳이 있는지는 `Grep` 으로 일부(TaskResource, TeamGrantAuthorizer, SearchResource)만 확인했고 문제 사례는 못 찾았다. 전체 호출처 점검은 하지 않았다.
- 이슈 본문의 "조건 있는 거부 규칙" 재현이 실제 통합 테스트에서 맞는지(`PermissionsResourceIT`)는 실행해 확인하지 않았다.
- `PolicyEvaluator.listPermission(List<EntityReference>)` 가 정책 참조의 삭제된 정책이나 잘못된 id 를 어떻게 처리하는지는 이번 이슈 범위 밖이라 읽지 않았다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/resources/permissions/PermissionsResource.java: `/v1/permissions/policies` 엔드포인트, 문제 루프
- openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/OperationContext.java: 가변 연산 리스트를 가진 요청 컨텍스트
- openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/PolicyEvaluator.java: Deny→Allow 평가 순서와 빈 연산 시 조기 종료
- openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/CompiledRule.java: 허용 시 연산 제거, 거부 시 예외
- openmetadata-service/src/main/java/org/openmetadata/service/security/DefaultAuthorizer.java: `authorize`/`authorizeSubject`, 대조되는 `authorizeRequests`
- openmetadata-service/src/test/java/org/openmetadata/service/security/policyevaluator/PolicyEvaluatorTest.java: 평가기 단위 테스트
- openmetadata-integration-tests/src/test/java/org/openmetadata/it/tests/PermissionsResourceIT.java: 권한 API 통합 테스트
