## 문제

권한 디버거(`GET /api/v1/permissions/debug/evaluate`)가 실제 접근 결과와 다르게 `allowed: true`, `finalDecision: ALLOWED` 를 돌려준다. 사용자가 속하지 않은 팀이 소유한 자산에 그 팀의 정책이 `ViewBasic` 을 거부하는 규칙을 갖고 있고, 사용자는 다른 역할로 `ViewAll` 을 허용받은 경우에 생긴다. 평가 단계 목록에도 소유 팀의 거부 규칙이 나오지 않는다.

## 문제 원인

원인은 한 곳이다. 실제 접근 검사와 디버거가 "어떤 정책을 평가 대상으로 삼는가" 를 다르게 정한다.

1. 실제 접근 검사는 `PolicyEvaluator.hasPermission` 이 `subjectContext.getPolicies(resourceContext.getOwners())` 로 정책 목록을 받는다 (`PolicyEvaluator.java:123-134`). 자산 소유자가 사용자가 속하지 않은 팀이면 `SubjectContext.getPolicies` 가 그 팀의 정책을 가져와 `denyRulesOnly` 로 거부 규칙만 남겨 목록에 더한다 (`SubjectContext.java:293-304`, `309-320`). 그래서 소유 팀의 거부 규칙이 적용된다.
2. 디버거 `PermissionDebugService.evaluatePoliciesWithTracking` 은 `subjectContext.getPolicies(null)` 을 호출한다 (`PermissionDebugService.java:421`). `resourceOwners` 가 비어 있으면 `getPolicies` 는 사용자 본인의 캐시된 정책(역할 + 소속 팀 계층)만 돌려준다 (`SubjectContext.java:283-285`). 소유 팀 정책이 목록에 들어오지 않으니 그 팀의 거부 규칙은 평가 단계로도 기록되지 않고 `hasDenyMatch` 도 켜지지 않는다.
3. 그 결과 `ViewAll` 허용 규칙만 매칭되어 `hasAllowMatch` 가 true 가 되고 `finalDecision` 이 `ALLOWED`, 이유는 "Allowed by matching ALLOW rule(s)" 가 된다 (`PermissionDebugService.java:456-461`, `400-402`).

디버거는 `resourceContext` 를 이미 만들어 두었다 (`PermissionDebugService.java:352-356`). `ResourceContext.getOwners()` 가 부모 소유자까지 합쳐 주지만 (`ResourceContext.java:164-186`) 디버거는 그 값을 `getPolicies` 에 넘기지 않는다.

소유 팀의 허용 규칙은 `denyRulesOnly` 가 이미 걸러 낸다. `getPolicies` 에 소유자를 넘기면 이 규칙이 그대로 적용되어, 이슈가 요구한 "소유 팀 허용 규칙은 비소속 사용자에게 적용되지 않음" 도 같이 맞는다 (코드 주석 `SubjectContext.java:296-298`). 소유자가 없거나 `resourceId` 를 주지 않으면 `getOwners()` 가 null 을 돌려주어 지금과 같은 `getPolicies(null)` 경로가 된다.

## 결과

관리자가 "왜 접근이 막혔는가" 를 확인하려고 디버거를 쓰면 반대 결론(허용)과 소유 팀의 거부 규칙이 빠진 단계 목록을 받는다. 그래서 실제 거부 원인(소유 팀 정책)을 찾지 못하고 엉뚱한 곳을 조사하게 된다. 실제 접근 제어 자체는 올바르게 동작하고, 틀리는 것은 디버그 출력뿐이다.

## 모듈 관계

- PermissionsResource.debugPermissionEvaluation → PermissionDebugService.debugPermissionEvaluation: `/debug/evaluate` 요청을 위임 (`PermissionsResource.java:365`)
- PermissionDebugService.debugPermissionEvaluation → ResourceContext: 요청한 리소스를 조회해 `resourceContext` 생성 (`PermissionDebugService.java:329-356`)
- PermissionDebugService.evaluatePoliciesWithTracking → SubjectContext.getPolicies: `getPolicies(null)` 호출, 소유자를 넘기지 않음 [이슈 지점]
- SubjectContext.getPolicies → SubjectCache.getPolicies: 사용자 본인 정책(역할 + 팀 계층) 조회
- SubjectContext.getPolicies → SubjectCache.getTeamPoliciesForResource: 소유 팀 정책 조회, `denyRulesOnly` 로 거부 규칙만 추가 (소유자를 넘겼을 때만 실행)
- PermissionDebugService.createEvaluationStep → CompiledRule.matchResource / operationMatches / parseExpression: 규칙 매칭 판단 (실제 검사와 같은 로직 사용)
- PolicyEvaluator.hasPermission → SubjectContext.getPolicies: `resourceContext.getOwners()` 를 넘김 (정상 동작하는 기준 경로)
- ResourceContext.getOwners → SubjectContext.getPolicies: 자산과 부모(용어집, 분류, 도메인)의 소유자를 합쳐 전달 (실제 검사 경로)

## 동작 흐름

1. 관리자가 `GET /api/v1/permissions/debug/evaluate?user=alice&resource=table&resourceId=<ID>&operation=ViewBasic` 호출. 본인이 아닌 사용자를 조회하므로 `authorizeAdmin` 을 통과한다 (`PermissionsResource.java:360-363`).
2. `PermissionDebugService.debugPermissionEvaluation` 이 `alice` 와 테이블을 읽고 `SubjectContext`, `ResourceContext`, `OperationContext` 를 만든다 (`PermissionDebugService.java:320-356`).
3. `evaluatePoliciesWithTracking` 이 `subjectContext.getPolicies(null)` 로 정책을 받는다. `alice` 의 역할 정책만 들어 있고 소유 팀 `governance` 의 정책은 없다. [증상 발생]
4. 각 규칙을 `createEvaluationStep` 으로 평가해 단계 목록에 넣는다. `ViewAll` 허용 규칙이 매칭되어 `hasAllowMatch = true` 가 된다. `governance` 의 거부 규칙은 단계로 기록되지 않는다. [증상 발생]
5. `hasDenyMatch` 가 false 이므로 `hasAllowMatch` 인 true 를 돌려주고, `allowed: true`, `finalDecision: ALLOWED`, "Allowed by matching ALLOW rule(s)" 가 응답된다. [증상 발생]
6. 비교: 같은 요청이 실제 접근 검사(`PolicyEvaluator.hasPermission`)로 가면 `getPolicies(resourceContext.getOwners())` 가 `governance` 의 거부 규칙을 더하고, 그 규칙이 `ViewBasic` 을 거부해 `AuthorizationException` 이 난다.

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/PermissionDebugService.java

- 종류: 서비스
- 역할: 사용자의 권한 구성과 특정 작업에 대한 평가 과정을 단계별로 보여 주는 디버그 서비스
- 입력: `userName`, `resourceType`, `resourceIdOrFqn`(선택), `MetadataOperation`
- 동작: 사용자와 리소스를 조회하고 컨텍스트를 만든 뒤 `evaluatePoliciesWithTracking` 으로 정책을 모아 규칙마다 단계를 만든다. 거부가 하나라도 매칭되면 거부, 아니면 허용 매칭 여부로 결정한다. 요약에 이유 문구를 붙인다.
- 출력: `PermissionEvaluationDebugInfo` (`allowed`, `finalDecision`, `evaluationSteps`, `summary`)
- 이슈 관계: 고칠 곳. 정책 목록을 만들 때 리소스 소유자를 넘기지 않는다.

```java
352    ResourceContext resourceContext =
353        resource != null
354            ? new ResourceContext(resourceType, resource, Entity.getEntityRepository(resourceType))
355            : new ResourceContext(resourceType);
...
421    Iterator<SubjectContext.PolicyContext> policyIterator = subjectContext.getPolicies(null);   // 문제: 소유자 null
...
456    // Deny takes precedence
457    if (hasDenyMatch) {
458      return false;
459    }
461    return hasAllowMatch;
```

`evaluatePoliciesWithTracking` 는 `resourceContext` 를 파라미터로 이미 받는다 (`PermissionDebugService.java:410-416`). 소유자는 `resourceContext.getOwners()` 로 얻을 수 있다.

### openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/SubjectContext.java

- 종류: 보안 컨텍스트(주체)
- 역할: 사용자가 적용받는 정책을 모아 주고, 리소스 소유 팀의 거부 규칙을 더한다.
- 입력: `resourceOwners` (null 이면 소유 팀 정책 없음)
- 동작: 캐시된 사용자 정책을 가져오고, 소유자 중 팀이 있으면 `SubjectCache.getTeamPoliciesForResource` 로 그 팀 정책을 읽어 `denyRulesOnly` 로 거부 규칙만 더한다. 사용자가 이미 속한 팀은 `teamsVisited` 로 중복을 막는다.
- 출력: `Iterator<PolicyContext>`
- 이슈 관계: 이 메서드는 맞게 동작한다. 디버거가 소유자를 넘기지 않아 이 분기를 타지 못한다. 고쳐도 이 파일은 바꿀 필요가 없을 가능성이 높다. 실제 검사와 같은 허용/거부 필터를 그대로 쓰므로 소유 팀 허용 규칙 제외 요구도 이 메서드가 맡는다.

```java
278  public Iterator<PolicyContext> getPolicies(List<EntityReference> resourceOwners) {
280    List<PolicyContext> cachedPolicies = SubjectCache.getPolicies(user.getName());
283    if (nullOrEmpty(resourceOwners)) {
284      return cachedPolicies.iterator();                 // null 이면 여기서 끝
285    }
293    for (EntityReference owner : resourceOwners) {
294      if (owner.getType().equals(Entity.TEAM)) {
299        for (PolicyContext ownerPolicy :
300            SubjectCache.getTeamPoliciesForResource(owner.getId(), teamsVisited)) {
301          allPolicies.add(denyRulesOnly(ownerPolicy));   // 거부 규칙만 추가
```

### openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/PolicyEvaluator.java

- 종류: 정책 평가기 (실제 접근 검사)
- 역할: 실제 요청의 허용/거부를 결정한다. 디버거가 맞춰야 하는 기준 동작.
- 동작: deny 규칙을 먼저, 그다음 allow 규칙을 평가한다. 두 단계 모두 `getPolicies(resourceContext.getOwners())` 를 쓴다 (`PolicyEvaluator.java:119-135`).
- 이슈 관계: 기준 경로. 수정 대상이 아니다.

### openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/ResourceContext.java

- 종류: 리소스 컨텍스트
- 역할: 리소스 엔티티를 지연 조회하고 소유자를 돌려준다.
- 동작: `getOwners()` 는 엔티티를 resolve 한 뒤 엔티티 소유자와 용어집·분류·데이터 프로덕트의 부모 소유자를 합친다. 엔티티가 없으면 null 이다 (`ResourceContext.java:164-186`).
- 이슈 관계: 디버거가 이 값을 `getPolicies` 에 넘기면 된다. 엔티티가 없을 때 null 이므로 "자산을 지정하지 않은 확인은 지금과 같음" 이 유지된다. 디버거가 만드는 `ResourceContext(resourceType)` 는 엔티티가 없어 null 이다 (`ResourceContext.java:62`, 이 생성자의 동작은 읽어서 확인하지 않음, 추정).

### openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/SubjectCache.java

- 종류: 캐시
- 역할: 사용자 정책과 소유 팀 정책을 로드·캐시한다.
- 동작: `getPolicies(userName)` 는 사용자 정책(`SubjectCache.java:237`), `getVisitedTeams` 는 사용자 정책을 만들 때 방문한 팀 (`:268`), `getTeamPoliciesForResource` 는 소유 팀 정책 (`:520`).
- 이슈 관계: 전제가 되는 곳. 수정은 필요 없다.

### openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/CompiledRule.java

- 종류: 컴파일된 규칙
- 역할: 규칙의 작업, 리소스, 조건 매칭을 맡는다. 디버거의 `matchOperation` 은 `CompiledRule.operationMatches` 에 위임한다 (`PermissionDebugService.java:573-575`).
- 이슈 관계: 전제가 되는 곳. 수정 필요 없음.

### openmetadata-service/src/main/java/org/openmetadata/service/resources/permissions/PermissionsResource.java

- 종류: REST 리소스
- 역할: `/debug/evaluate` 엔드포인트. 본인 외 사용자는 관리자만 조회할 수 있다.
- 이슈 관계: 응답 스키마와 호출 경로만 해당하며 수정 필요 없음 (`PermissionsResource.java:317-366`).

### openmetadata-service/src/test/java/org/openmetadata/service/security/policyevaluator/PermissionDebugServiceTest.java

- 종류: 단위 테스트
- 역할: 디버거 평가를 mock 으로 검증한다. `SubjectCache.getPolicies("alice")` 를 mock 하는 테스트가 있다 (`PermissionDebugServiceTest.java:456-521`).
- 이슈 관계: 소유 팀 거부 규칙 케이스, 소유 팀 허용 규칙 제외 케이스를 추가해야 한다. 소유자를 넘기도록 바뀌면 `SubjectCache.getVisitedTeams`, `getTeamPoliciesForResource` 도 mock 해야 할 수 있다 (추정).

## 추가로 확인할 점

- 디버거에서 소유 팀 거부 규칙의 단계 `source` 가 `TEAM_POLICY` 로 표시되는지: `createEvaluationStep` 은 `entityType == team` 이면 `TEAM_POLICY`/`TEAM_ROLE` 을 쓴다 (`PermissionDebugService.java:503-513`). `denyRulesOnly` 가 `entityType` 을 그대로 유지하므로 맞게 표시될 것으로 보이지만 실행해 확인하지는 않았다 (추정).
- `ResourceContext(String resource)` 생성자(엔티티 없음)의 `getOwners()` 가 null 을 돌려주는지 코드 전체를 읽어 확인하지 않았다 (추정).
- 실제 요청에서 쓰는 `ResourceContext` 와 디버거의 것이 같은 소유자 해석(부모 소유자 포함)을 하는지 — 같은 클래스를 쓰므로 같을 것으로 보인다 (추정).
- 리소스 조회가 실패하면 `LOG.warn` 후 `resource = null` 로 진행해 소유자가 없는 것처럼 평가된다 (`PermissionDebugService.java:341-347`). 이슈 범위 밖이지만 같은 종류의 불일치다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/PermissionDebugService.java: 디버거 평가. 소유자를 넘기지 않는 호출이 있다.
- openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/SubjectContext.java: `getPolicies(owners)` 가 소유 팀 거부 규칙만 더한다.
- openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/PolicyEvaluator.java: 실제 접근 검사, 기준 동작.
- openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/ResourceContext.java: `getOwners()` 로 소유자 제공.
- openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/SubjectCache.java: 사용자·소유 팀 정책 캐시.
- openmetadata-service/src/main/java/org/openmetadata/service/security/policyevaluator/CompiledRule.java: 규칙 매칭.
- openmetadata-service/src/main/java/org/openmetadata/service/resources/permissions/PermissionsResource.java: `/debug/evaluate` 엔드포인트.
- openmetadata-service/src/test/java/org/openmetadata/service/security/policyevaluator/PermissionDebugServiceTest.java: 디버거 단위 테스트.
