## 문제

수신 대상을 "소유자"(`SubscriptionCategory.OWNERS`)로 정한 알림이 팔로우 추가·삭제, 투표, 일괄 자산 변경(assets 추가·제거) 이벤트에서는 전송되지 않는다. 자산에 소유자와 Slack 주소가 있어도 `Not attempted: no owners with a slack address` 로 기록된다. 일반 필드 수정 이벤트에서는 정상이다.

## 문제 원인

원인은 두 단계로 이어진다. 앞 단계(이벤트에 실리는 엔티티에 소유자가 없음)와 뒤 단계(수신자 결정이 그 값만 읽음)가 모두 있어야 증상이 생긴다.

1. **이벤트 생성 쪽 — 소유자 없이 엔티티를 싣는다.** `ChangeEvent.entity` 에는 `owners` 필드를 읽지 않은 엔티티가 그대로 들어간다.
   - 팔로우: `EntityRepository.addFollower`/`deleteFollower` 는 `find(entityId, NON_DELETED)` 로 필드 없이 읽은 엔티티를 `withEntity(entity)` 에 넣고, `followers` 만 채운다 (`EntityRepository.java:6223`, `6240`, `6255`; 삭제는 `6965`, `6979`, `6994`).
   - 투표: `EntityRepository.updateVote` 는 `setFieldsInternal(originalEntity, new Fields(allowedFields, "votes"))` 로 `votes` 만 채운다 (`EntityRepository.java:6289`, `6298`).
   - 일괄 자산 변경: `recordBulkAssetsChange` 는 `Entity.getEntity(fromEntity, entityId, "id", ALL)` 로 `id` 만 읽은 엔티티로 이벤트를 만든다 (`EntityRepository.java:11729`, `11733`).
2. **수신자 결정 쪽 — 이벤트 내용만 보고 저장소는 다시 읽지 않는다.** `OwnerRecipientResolver.resolve(ChangeEvent, ...)` 의 기본 분기는 `AlertsRuleEvaluator.getEntity(event)` 로 이벤트 안의 엔티티를 JSON 에서 복원하고 `entity.getOwners()` 를 그대로 `Principals.of` 에 넘긴다 (`OwnerRecipientResolver.java:61-63`, `104-106`). `owners` 가 null 이면 `Recipients` 가 비어 있고, 이를 "조회 실패"가 아닌 "아무도 없음"으로 취급한다 (`Lookup.Absent`/빈 `Recipients`).
3. **결과 기록 쪽.** 대상이 0 개이고 실패한 조회도 없으면 `ChannelDispatch.sendToTargets` 가 `nobodyAmong(...)` 문구로 `notAttempted` 를 기록한다 (`ChannelDispatch.java:118-121`, `159-167`). 그래서 소유자가 있어도 "no owners with a slack address" 가 남는다. 이 문구는 소유자가 없는 경우와 주소가 없는 경우를 구분하지 않는다.

같은 저장소 안에 이미 올바른 선례가 있다. 조건 평가 쪽 `AlertsRuleEvaluator.resolveOwners` 는 이벤트 엔티티의 `owners` 가 비어 있으면 `readStoredEntity(id, "owners")` 로 저장된 엔티티를 다시 읽는다 (`AlertsRuleEvaluator.java:168-176`, `560-563`). 즉 알림 **일치 판정**은 소유자 폴백이 있고 **수신자 결정**은 없다. 그래서 `matchAnyOwnerName` 조건에는 통과해도 수신자는 비는 불일치가 생긴다. 또 `OwnerRecipientResolver` 에는 저장된 엔티티를 읽는 `stored(entityType, entityId)` 헬퍼가 이미 있지만 (`OwnerRecipientResolver.java:108-112`), 이벤트 경로의 기본 분기에서는 쓰지 않는다. ID 로 직접 부르는 `resolve(UUID, ...)` 경로(하위 계보 처리용)에서만 쓴다.

기대 동작(이벤트 내용에 소유자가 있으면 그것을, 없으면 저장된 자산의 소유자를, 둘 다 없으면 아무도 안 보냄)은 위 폴백을 `OwnerRecipientResolver.of(entity, directory)` 쪽에 두면 된다. (추정: 수정 위치. 이슈는 이벤트 생성부를 고치는 방법도 가능하지만, 이벤트마다 모든 필드를 읽게 되므로 수신자 결정 쪽이 영향이 작다.)

## 결과

팔로우, 투표, 일괄 자산 변경 이벤트에서 소유자 대상 알림이 아무에게도 전송되지 않고, 알림 상태에는 소유자가 없다는 잘못된 사유가 기록된다. 알림이 조용히 사라지므로 사용자는 설정이 틀렸다고 오해하기 쉽다. 소유자 대상 + 하위(downstream) 알림도 같은 `strategy` 를 써서 영향을 받는다 (`RecipientResolver.java:98-99`, `115-117`).

## 모듈 관계

- EntityRepository.addFollower/deleteFollower/updateVote/recordBulkAssetsChange → ChangeEvent: `owners` 를 읽지 않은 엔티티를 `withEntity` 로 담아 이벤트 생성 [이슈 지점]
- EntityRepository.recordBulkAssetsChange → CollectionDAO.changeEventDAO: change_event 테이블에 삽입 (팔로우·투표는 PutResponse 의 ChangeEvent 로 ChangeEventHandler 가 저장 — 추정)
- ChangeEvent → AlertConsumers/ChannelDispatch: 알림 소비자가 틱마다 이벤트를 읽어 채널로 전송
- ChannelDispatch.sendToTargets → TargetResolver.resolve: 목적지별 대상 계산
- TargetResolver.addTargetsOf → RecipientResolver.recipientsOf: `BiFunction` 으로 주입된 수신자 결정
- RecipientResolver.recipientsOf → OwnerRecipientResolver.resolve(ChangeEvent, ...): `OWNERS` 카테고리 전략 선택 [이슈 지점]
- OwnerRecipientResolver.resolve → AlertsRuleEvaluator.getEntity: 이벤트 JSON 에서 엔티티 복원
- OwnerRecipientResolver.of → Principals.of → UserRecipientResolver/TeamRecipientResolver: 소유자 참조를 채널 주소(AddressDirectory)가 있는 수신자로 변환
- OwnerRecipientResolver.stored → Entity.getEntity(..., "owners", NON_DELETED): 저장된 자산의 소유자 조회 (현재는 `resolve(UUID, ...)` 에서만 사용)
- RecipientResolver.downstreamRecipients → LineageBasedDownstreamHandler → OwnerRecipientResolver.resolve(UUID, ...): 하위 자산 소유자 조회
- ChannelDispatch.sendToTargets → ChannelResult.Failed.notAttempted: 대상이 없으면 "no owners with a slack address" 기록
- AlertsRuleEvaluator.matchAnyOwnerName → readStoredEntity: 일치 판정에는 이미 있는 소유자 폴백 (참고용 선례)
- FollowerRecipientResolver.resolve → AlertsRuleEvaluator.getEntity: 같은 구조지만 `addFollower` 가 `followers` 를 채워 문제가 없음

## 동작 흐름

1. 소유자(Slack 주소 등록)가 있는 테이블에 대해 "소유자에게 Slack 으로 알림" 알림(`category=owners`, 채널 Slack)을 만든다.
2. 다른 사용자가 `PUT /v1/tables/{id}/followers` 로 팔로우한다. `EntityRepository.addFollower` 가 `find(entityId, NON_DELETED)` 로 테이블을 읽는다. 이때 `owners` 는 채워지지 않는다.
3. `addFollower` 가 `followers` 만 채운 엔티티를 `ChangeEvent.entity` 로 담아 이벤트를 만든다. (투표는 `votes` 만, 일괄 자산 변경은 `id` 만 채운다.)
4. 이벤트가 `change_event` 에 저장되고 알림 소비자가 틱에서 읽는다. 조건(예: `matchAnyOwnerName`)은 `resolveOwners` 의 폴백 덕에 저장소에서 소유자를 읽어 통과한다.
5. `ChannelDispatch.sendToTargets` → `TargetResolver.resolve` → `RecipientResolver.recipientsOf` → `OwnerRecipientResolver.resolve(event, ...)` 가 호출된다.
6. `AlertsRuleEvaluator.getEntity(event)` 가 이벤트 JSON 에서 엔티티를 복원한다. `entity.getOwners()` 가 null 이다. [증상 발생]
7. `Principals.of(null, ...)` 가 빈 `Recipients` 를 돌려주고 대상이 0 개가 된다. 실패한 조회도 없다.
8. `ChannelDispatch` 가 `ChannelResult.Failed.notAttempted(..., "no owners with a slack address")` 를 기록한다. 알림은 전송되지 않는다. [증상 발생]

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/alerting/audience/OwnerRecipientResolver.java

- 종류: 수신자 결정 전략(`RecipientResolutionStrategy` 구현), 카테고리 `OWNERS`
- 역할: 엔티티(대화·태스크는 작성자와 대상 엔티티)의 소유자 사용자·팀을 채널 주소가 있는 수신자로 바꾼다.
- 입력: `ChangeEvent` 경로는 `event`, `destination`, `AddressDirectory`. ID 경로는 `entityId`, `entityType` (하위 계보용).
- 동작: 이벤트 경로의 기본 분기는 이벤트에 실린 엔티티를 복원해 `entity.getOwners()` 로 `Principals.of` 를 호출한다. 저장소 재조회가 없다. ID 경로는 `stored(...)` 로 `owners` 필드를 읽는다.
- 출력: `Recipients` (found, failures)
- 이슈 관계: **고칠 곳.** 이벤트 엔티티의 `owners` 가 비어 있으면 `stored(event.getEntityType(), entity.getId())` 로 폴백해야 한다. 저장된 자산에도 소유자가 없으면 빈 결과를 유지한다.

```java
 61      default -> Recipients.from(
 62          Lookup.of(what, () -> AlertsRuleEvaluator.getEntity(event)),
 63          entity -> of(entity, directory));      // 이벤트 안의 엔티티만 사용
 ...
104  private Recipients of(EntityInterface<?> entity, AddressDirectory directory) {
105    return Principals.of(entity.getOwners(), users, teams, directory);   // owners 가 null 이면 비어 있음
106  }
108  private static Lookup<EntityInterface<?>> stored(String entityType, UUID entityId) {
109    return Lookup.of(
110        entityType + " " + entityId,
111        () -> Entity.getEntity(entityType, entityId, "owners", Include.NON_DELETED));
```

### openmetadata-service/src/main/java/org/openmetadata/service/alerting/audience/Principals.java

- 종류: 내부 유틸
- 역할: `EntityReference` 목록에서 user/team ID 를 골라 각 resolver 로 수신자를 만든다.
- 입력/출력: 참조 목록 → `Recipients`. `listOrEmpty` 로 null 을 빈 목록으로 본다 (`Principals.java:38`).
- 이슈 관계: null 소유자를 조용히 빈 결과로 만드는 지점. 수정 대상은 아니고 전제.

### openmetadata-service/src/main/java/org/openmetadata/service/alerting/audience/Lookup.java, Recipients.java

- 종류: 결과 타입
- 역할: `Lookup` 은 값/없음/실패를 구분하고, `Recipients.from` 은 Found 에서만 `reached` 를 적용한다 (`Recipients.java:54-60`).
- 이슈 관계: 폴백을 `Recipients.from(stored(...), ...)` 형태로 쓰면 저장소 조회 실패는 `failures` 로, 소유자 없음은 빈 결과로 구분되어 기대 동작 3번(없으면 아무에게도 안 보냄)과 맞는다.

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/EntityRepository.java

- 종류: 저장소(변경 이벤트 생성)
- 역할: 팔로우, 투표, 일괄 자산 변경 시 `ChangeEvent` 를 만든다.
- 이슈 관계: **이벤트에 싣는 엔티티에 `owners` 가 없는 것의 출처.** 이벤트 생성부를 고치는 대안도 있지만 다른 소비자(검색, 감사)에 영향이 있어 신중해야 한다.

```java
6223    T entity = find(entityId, NON_DELETED);                  // 필드 없이 읽음
6240            .withEntity(entity)
6255    entity.setFollowers(getFollowers(entity));               // followers 만 채움
...
6289    setFieldsInternal(originalEntity, new Fields(allowedFields, "votes"));   // votes 만 채움
...
11729    EntityInterface<?> entityInterface = Entity.getEntity(fromEntity, entityId, "id", ALL);  // id 만
11733    ChangeEvent changeEvent = getChangeEvent(entityInterface, change, fromEntity, entityInterface.getVersion());
```

### openmetadata-service/src/main/java/org/openmetadata/service/alerting/matching/AlertsRuleEvaluator.java

- 종류: SpEL 조건 평가기 + 이벤트 엔티티 복원 유틸
- 역할: `getEntity(event)` 가 이벤트 JSON 을 엔티티로 복원한다 (`590-606`). `matchAnyOwnerName` 은 소유자가 비면 저장소에서 다시 읽는다.
- 이슈 관계: 수정 대상이 아니라 **선례**. 같은 폴백 패턴 (`resolveOwners`, `readStoredEntity`) 을 수신자 결정에도 적용하면 된다. `supports(entityType, EntityRepository::isSupportsOwners)` 로 owners 필드를 지원하는 타입만 재조회하는 점(`#31331` 주석)도 참고해야 한다. `OwnerRecipientResolver.stored` 는 `owners` 가 없는 타입이면 `IllegalArgumentException` → `Lookup.Absent` 로 처리되므로 안전하다.

```java
168  private List<EntityReference> resolveOwners(EntityInterface<?> entity) {
169    List<EntityReference> ownerReferences = entity.getOwners();
170    if (nullOrEmpty(ownerReferences)
171        && supports(changeEvent.getEntityType(), EntityRepository::isSupportsOwners)) {
172      EntityInterface<?> storedEntity = readStoredEntity(entity.getId(), Entity.FIELD_OWNERS);
173      ownerReferences = storedEntity == null ? ownerReferences : storedEntity.getOwners();
```

### openmetadata-service/src/main/java/org/openmetadata/service/alerting/delivery/ChannelDispatch.java

- 종류: 채널 전송 오케스트레이터
- 역할: 대상을 계산해 전송하고, 대상이 없으면 사유를 기록한다.
- 이슈 관계: 증상 문구가 만들어지는 곳. 수정 대상은 아니다. 문구가 "소유자 없음"과 "주소 없음"을 구분하지 않아 원인을 가린다.

```java
118    boolean nobodyToSendTo = resolved.targets().isEmpty() && resolved.failedLookups().isEmpty();
119    return nobodyToSendTo
120        ? ChannelResult.Failed.notAttempted(firstDestination(), nobodyAmong(destinations()))
...
166    return String.format("no %s with %s %s address", who, articleFor(type), type);
```

### openmetadata-service/src/main/java/org/openmetadata/service/alerting/audience/RecipientResolver.java, delivery/TargetResolver.java

- 종류: 수신자 결정 진입점, 목적지→대상 변환
- 역할: `RecipientResolver.recipientsOf` 가 카테고리별 전략(`OWNERS` → `OwnerRecipientResolver`)을 고르고, `TargetResolver` 가 결과를 대상으로 바꾼다.
- 이슈 관계: 호출 경로(전제). `downstreamRecipients` 도 같은 전략을 쓰므로 `OwnerRecipientResolver` 수정은 하위 알림에도 영향을 준다 (`RecipientResolver.java:98-99`, `115-117`).

### openmetadata-service/src/main/java/org/openmetadata/service/alerting/audience/FollowerRecipientResolver.java

- 종류: 수신자 결정 전략 (`FOLLOWERS`)
- 역할: 구조는 `OwnerRecipientResolver` 와 같다. 이벤트 엔티티의 `followers` 를 읽는다.
- 이슈 관계: 팔로우 이벤트는 `followers` 를 채워서(`EntityRepository.java:6255`) 문제가 없다. 다만 투표/일괄 자산 이벤트에서 followers 대상 알림은 같은 문제가 있을 수 있다 (추정, 이슈 범위 밖).

## 추가로 확인할 점

- 팔로우/투표 `PutResponse` 의 `ChangeEvent` 가 `change_event` 테이블에 저장되는 정확한 경로(`ChangeEventHandler`)는 이번에 읽지 않았다 (추정: 쓰기 응답 후 `ChangeEventHandler` 가 저장).
- 일괄 자산 변경 중 `Domain`/`Team`/`Metric` 등 `owners` 를 지원하지 않는 엔티티 타입의 이벤트에서는 폴백이 `Absent` 로 끝나는지 테스트로 확인해야 한다.
- 이슈 본문의 "일괄 자산 변경"이 `recordBulkAssetsChange` 뿐 아니라 `buildChangeEventJsonForBulkOperation` 경로(`EntityRepository.java:17434-17464`, 마스킹된 JSON)도 포함하는지는 확인하지 않았다.
- 소유자가 팀인 경우 팀의 채널 주소 해석(`TeamRecipientResolver`)은 읽지 않았다.
- 실제 알림 서버를 띄워 재현하지는 않았다. 위 분석은 코드 읽기에 근거한다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/alerting/audience/OwnerRecipientResolver.java: 소유자 수신자 결정. 고칠 곳
- openmetadata-service/src/main/java/org/openmetadata/service/alerting/audience/Principals.java: 참조 목록을 수신자로 변환
- openmetadata-service/src/main/java/org/openmetadata/service/alerting/audience/Lookup.java: 값/없음/실패 구분
- openmetadata-service/src/main/java/org/openmetadata/service/alerting/audience/Recipients.java: 수신자 결과 타입
- openmetadata-service/src/main/java/org/openmetadata/service/alerting/audience/RecipientResolver.java: 카테고리별 전략 선택, 하위 알림
- openmetadata-service/src/main/java/org/openmetadata/service/alerting/audience/FollowerRecipientResolver.java: 같은 구조의 팔로워 전략
- openmetadata-service/src/main/java/org/openmetadata/service/alerting/delivery/TargetResolver.java: 목적지별 대상 계산
- openmetadata-service/src/main/java/org/openmetadata/service/alerting/delivery/ChannelDispatch.java: "no owners with a slack address" 문구 생성
- openmetadata-service/src/main/java/org/openmetadata/service/alerting/matching/AlertsRuleEvaluator.java: 이벤트 엔티티 복원과 소유자 폴백 선례
- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/EntityRepository.java: 팔로우·투표·일괄 자산 이벤트 생성
