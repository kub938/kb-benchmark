## 문제

테이블의 `FOREIGN_KEY` 제약에서 `columns`·`referredColumns`는 그대로 두고 `relationshipType`만 바꿔 `PUT /api/v1/tables` 로 보내면, PUT 응답에는 새 값이 보이지만 DB에는 저장되지 않는다. 다시 읽으면 이전 값(`MANY_TO_ONE`)이고 테이블 버전도 그대로다. 기대 동작은 변경이 저장되고 새 버전이 생기며, 바뀐 것이 없을 때만 버전이 유지되는 것이다.

## 문제 원인

원인은 한 곳이고 이어지는 단계로 나타난다.

1. 제약 비교 기준이 `relationshipType` 을 보지 않는다. `EntityUtil.tableConstraintMatch` 는 `constraintType`, `columns`, `referredColumns` 만 비교한다 (`openmetadata-service/src/main/java/org/openmetadata/service/util/EntityUtil.java:163-167`).
2. `TableRepository.TableUpdater.updateTableConstraints` 가 이 matcher 로 `recordListChange` 를 호출한다 (`TableRepository.java:2795-2801`).
3. `EntityRepository.EntityUpdater.recordListChange` 는 짝이 맞는 항목을 "변화 없음"으로 보고, `!typeMatch.test(stored, U)` 인 경우에만 `updatedItems` 에 넣는다. matcher 가 같다고 하므로 `fieldAdded/fieldUpdated/fieldDeleted` 가 한 번도 호출되지 않는다 (`EntityRepository.java:14009-14039`). 이 메서드는 `entityChanged` 도 바꾸지 않는다. 그 값은 `recordChange` 에서만 true 가 된다 (`EntityRepository.java:13973-13990`).
4. `fieldsChanged()` 가 false 이고 `entityChanged` 도 false 라서 `updateVersion` 이 버전을 올리지 않는다. `storeUpdate` 는 "버전 변경 없음 / entityChanged=false" 분기로 가서 `storeNewVersion()` 을 호출하지 않고 `updated` 의 메타데이터를 `original` 값으로 되돌린다 (`EntityRepository.java:13898-13926`, `14283-14317`). 새 `relationshipType` 은 메모리의 `updated` 객체에만 있어 PUT 응답에 보이고 DB에는 쓰이지 않는다.

같은 matcher 가 `validateReferredColumns` 의 `alreadyStored` 판단 (`TableRepository.java:2577-2579`)과 PATCH 의 신규 제약 판별 (`TableRepository.java:2773-2783`)에도 쓰이므로, matcher 만 바꾸면 이 두 곳의 의미도 함께 바뀐다.

기대 결과의 두 번째 항목(같은 테이블을 가리키면 테이블 관계 유지)은 matcher 를 `relationshipType` 까지 비교하도록 고칠 때 생기는 문제다. 그러면 옛 제약이 `deleted`, 새 제약이 `added` 로 분류된다. `addConstraintRelationship(origTable, added)` 와 `deleteConstraintRelationship(origTable, deleted, referredTables(updatedConstraints))` 가 호출된다 (`TableRepository.java:2804-2805`). `deleteConstraintRelationship` 은 `stillReferredTables` 에 든 테이블은 건너뛰도록 이미 만들어져 있다 (`TableRepository.java:2912-2921`). 그래서 수정 후에도 이 보호가 유지되는지 확인해야 한다.

## 결과

`relationshipType` 수정 요청이 성공(200)으로 응답되지만 저장되지 않아 클라이언트가 속았다고 알 수 없다. 변경 이력(버전)과 변경 이벤트가 남지 않는다. 수집 커넥터나 API 사용자가 FK 카디널리티를 바로잡아도 계속 이전 값이 남는다.

## 모듈 관계

- `TableResource` → `TableMapper`: PUT 본문(`CreateTable`)을 `Table` 로 바꾼다. `withTableConstraints(create.getTableConstraints())` 로 제약을 그대로 복사한다.
- `TableResource` → `TableRepository.createOrUpdate`: PUT 이 `TableUpdater` 를 만들어 update 를 실행한다.
- `TableRepository.TableUpdater.entitySpecificUpdate` → `updateTableConstraints`: `compareAndUpdate("tableConstraints", ...)` 로 호출한다.
- `TableRepository.TableUpdater.updateTableConstraints` → `EntityRepository.EntityUpdater.recordListChange`: 목록 비교를 맡긴다. 이때 `EntityUtil.tableConstraintMatch` 를 넘긴다.
- `TableRepository.TableUpdater.updateTableConstraints` → `EntityUtil.tableConstraintMatch` [이슈 지점]: `relationshipType` 을 비교하지 않는다.
- `EntityRepository.EntityUpdater.recordListChange` → `changeDescription`: matcher 가 같다고 하면 변경 기록이 비어 있다.
- `EntityRepository.EntityUpdater.updateVersion` / `storeUpdate` → DB: `fieldsChanged()` 와 `entityChanged` 가 모두 false 이면 새 버전도 현재 행도 저장하지 않는다.
- `TableRepository.updateTableConstraints` → `addConstraintRelationship` / `deleteConstraintRelationship`: `added`/`deleted` 로 `RELATED_TO` 관계를 만들고 지운다. `referredTables` 가 같은 테이블이면 관계를 지키는 보호가 있다.
- `TableRepository.validateTableConstraints` → `EntityUtil.tableConstraintMatch`: `alreadyStored` 판단에 같은 matcher 를 쓴다.
- `TableMapper` → `DatabaseUtil.validateConstraints`: 요청 단계의 제약 검증이다.

## 동작 흐름

1. 클라이언트가 `PUT /api/v1/tables` 에 `relationshipType` 만 `ONE_TO_ONE` 으로 바꿔 보낸다. `TableMapper` 가 `tableConstraints` 를 그대로 `Table` 에 복사한다.
2. `TableRepository.createOrUpdate` 가 기존 테이블을 찾아 `TableUpdater` 로 `update()` 를 실행한다. `original` 의 제약은 `MANY_TO_ONE`, `updated` 의 제약은 `ONE_TO_ONE` 이다.
3. `entitySpecificUpdate` 에서 `compareAndUpdate("tableConstraints", ...)` 가 `updateTableConstraints` 를 호출한다.
4. `validateTableConstraints` 가 컬럼 존재를 확인한다. 통과한다.
5. 두 목록을 정렬한 뒤 `recordListChange(TABLE_CONSTRAINTS_FIELD, orig, updated, added, deleted, tableConstraintMatch)` 를 호출한다.
6. 짝이 되는 항목을 찾을 때 `tableConstraintMatch` 가 두 제약을 "같다"고 판정한다. [증상 발생] `added`·`deleted`·`updatedItems` 가 모두 비어 `changeDescription` 에 아무것도 기록되지 않는다.
7. 다른 필드에도 변경이 없으므로 `updateVersion` 이 버전을 올리지 않는다 (`fieldsChanged()` false, `entityChanged` false).
8. `storeUpdate` 가 "No version change and entityChanged=false" 분기를 타 DB에 새 값을 쓰지 않는다. [증상 발생]
9. PUT 응답은 메모리의 `updated` 를 직렬화하므로 `ONE_TO_ONE` 으로 보인다. `GET ...?fields=tableConstraints` 는 DB 값인 `MANY_TO_ONE` 을 돌려주고 버전도 이전 그대로다. [증상 발생]

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/util/EntityUtil.java
- 종류: 유틸리티(목록 항목 matcher)
- 역할: 엔티티 목록 비교에 쓰는 matcher 와 comparator 를 모아 둔다. `tableConstraintMatch` 는 두 `TableConstraint` 를 같은 제약으로 볼지 정한다.
- 입력: `TableConstraint` 두 개
- 동작: `constraintType`, `columns`, `referredColumns` 만 비교한다. `relationshipType` 은 비교하지 않는다.
- 출력: boolean
- 이슈 관계: 고칠 곳. 동일성 기준과 "내용이 바뀜" 기준이 한 matcher 로 섞여 있다.

```java
163  public static final BiPredicate<TableConstraint, TableConstraint> tableConstraintMatch =
164      (constraint1, constraint2) ->
165          constraint1.getConstraintType() == constraint2.getConstraintType()
166              && constraint1.getColumns().equals(constraint2.getColumns())
167              && Objects.equals(constraint1.getReferredColumns(), constraint2.getReferredColumns());
```
164-167줄에 `relationshipType` 비교가 없다. 같은 파일의 `compareTableConstraint` 는 `constraintType` 만으로 정렬한다 (111-112).

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/TableRepository.java
- 종류: 저장소(Repository), 내부 클래스 `TableUpdater`
- 역할: 테이블 저장과 수정. 제약 변경을 비교해 변경 기록과 `RELATED_TO` 관계를 갱신한다.
- 입력: `origTable`, `updatedTable`, `Operation`(PUT/PATCH)
- 동작: 봇 PUT 에 제약이 없으면 기존 제약을 유지하고, 제거된 컬럼을 정리하고, 검증한 뒤 정렬하고 `recordListChange` 로 `added`/`deleted` 를 계산한다. 그 목록으로 테이블 사이 관계를 추가·삭제한다.
- 출력: `changeDescription` 갱신(필드 변경 기록), 관계 추가·삭제
- 이슈 관계: 고칠 곳(비교 호출부). 호출 결과가 비어 변경이 사라지는 곳이다. 관계 유지 로직(`referredTables`)이 이미 있어 기대 결과 2번의 기반이다.

```java
2793      List<TableConstraint> added = new ArrayList<>();
2794      List<TableConstraint> deleted = new ArrayList<>();
2795      recordListChange(
2796          TABLE_CONSTRAINTS_FIELD,
2797          origConstraints,
2798          updatedConstraints,
2799          added,
2800          deleted,
2801          EntityUtil.tableConstraintMatch);
2802
2803      // manage table ER relationship based on table constraints
2804      addConstraintRelationship(origTable, added);
2805      deleteConstraintRelationship(origTable, deleted, referredTables(updatedConstraints));
```
2801줄의 matcher 가 `relationshipType` 을 무시한다. 2577-2579줄(`validateReferredColumns` 의 `alreadyStored`)과 2776줄(PATCH 신규 제약 판별)도 같은 matcher 를 쓴다. `checkDuplicateTableConstraints`(2866-2877)와 `validateTableConstraints` 의 `HashSet`(2553-2558)은 생성된 `equals` 를 쓰므로 `relationshipType` 을 포함해 비교한다.

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/EntityRepository.java
- 종류: 저장소 기반 클래스, 내부 클래스 `EntityUpdater`
- 역할: 엔티티 수정의 공통 흐름(필드 비교, 버전 결정, 저장).
- 입력: 원본 목록, 수정 목록, matcher
- 동작: `recordListChange` 는 matcher 로 짝을 찾아 추가/삭제/갱신을 `changeDescription` 에 기록한다. `updateVersion` 은 `fieldsChanged()` 가 true 일 때만 버전을 올리고, `storeUpdate` 는 버전과 `entityChanged` 가 모두 변하지 않으면 저장하지 않는다.
- 출력: `ChangeDescription`, 새 버전, DB 쓰기
- 이슈 관계: 전제가 되는 곳. 이 코드는 matcher 가 "같다"고 하면 값이 달라도 변경으로 보지 않는 설계다. 여기를 바꾸면 모든 엔티티가 영향을 받으므로 matcher 쪽을 고치는 편이 안전하다 (추정).

```java
14017      for (K U : updatedList) {
14019        K stored = origList.stream().filter(c -> typeMatch.test(c, U)).findAny().orElse(null);
14020        if (stored == null) { // New entry added
14021          addedItems.add(U);
14022        } else if (!typeMatch.test(stored, U)) {
14023          updatedItems.add(U);
14024        }
14025      }
```
짝을 찾은 조건과 `updatedItems` 에 넣는 조건이 같은 matcher 라서 14022줄의 분기에는 도달할 수 없다. 이 메서드는 `entityChanged` 도 설정하지 않는다.

### openmetadata-service/src/main/java/org/openmetadata/service/resources/databases/TableMapper.java
- 종류: 매퍼
- 역할: `CreateTable` 요청을 `Table` 엔티티로 바꾼다.
- 동작: `withTableConstraints(create.getTableConstraints())` 로 제약을 그대로 복사한다 (21줄). `DatabaseUtil.validateConstraints` 로 컬럼을 검증한다 (51줄).
- 이슈 관계: `relationshipType` 은 손실 없이 전달되므로 원인이 아니다. 확인용이다.

### openmetadata-spec/src/main/resources/json/schema/entity/data/table.json
- 종류: 스키마
- 역할: `TableConstraint` 타입 정의(`constraintType`, `columns`, `referredColumns`, `relationshipType`). `relationshipType` 은 `ONE_TO_ONE`, `ONE_TO_MANY`, `MANY_TO_ONE`, `MANY_TO_MANY` enum 이다 (236-244).
- 이슈 관계: 전제. 생성된 `TableConstraint.equals` 는 모든 필드를 비교한다. matcher 와 `equals` 가 다른 기준을 쓰는 것이 불일치의 배경이다.

## 추가로 확인할 점

- 실제 서버에서 PUT 을 실행해 보지는 않았다. 위 흐름은 코드 읽기로 확인한 것이다. "응답은 새 값, 재조회는 이전 값"이라는 이슈 설명과 일치한다.
- matcher 에 `relationshipType` 을 넣을 때 `Objects.equals` 로 null 을 안전하게 비교할지 정해야 한다. 기존 데이터나 요청에 `relationshipType` 이 없는 제약이 많다 (`relationshipType` 은 스키마상 선택 값이다).
- 수정 후 옛 제약은 `deleted`, 새 제약은 `added` 로 분류된다. `fieldAdded`/`fieldDeleted` 로 변경 이력에 쌍으로 기록되는 것이 허용되는지, 아니면 `fieldUpdated` 로 기록해야 하는지는 정해야 한다 (추정).
- `deleteConstraintRelationship` 의 `stillReferredTables` 보호가 `added` 후 `deleted` 처리 순서에서 `RELATED_TO` 관계와 검색 색인(`deleteRelationshipFromSearch`)을 유지하는지 테스트로 확인해야 한다.
- 같은 matcher 의 다른 사용처(PATCH 중복 검사, `alreadyStored`)가 바뀐 의미에서 정상인지 확인이 필요하다.
- `EntityUtilTest` (`openmetadata-service/src/test/java/org/openmetadata/service/util/EntityUtilTest.java:93-97, 502-505`)에 matcher 단위 테스트가 있다. 통합 테스트는 이번에 찾지 않았다.

## 참고 파일

- `openmetadata-service/src/main/java/org/openmetadata/service/util/EntityUtil.java`: `tableConstraintMatch`, `compareTableConstraint`, `sortConstraintPairs`
- `openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/TableRepository.java`: `updateTableConstraints`, `validateReferredColumns`, `addConstraintRelationship`, `deleteConstraintRelationship`, `referredTables`
- `openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/EntityRepository.java`: `recordListChange`, `recordChange`, `updateVersion`, `fieldsChanged`, `storeUpdate`
- `openmetadata-service/src/main/java/org/openmetadata/service/resources/databases/TableMapper.java`: 요청을 `Table` 로 복사
- `openmetadata-spec/src/main/resources/json/schema/entity/data/table.json`: `TableConstraint` 스키마
- `openmetadata-service/src/test/java/org/openmetadata/service/util/EntityUtilTest.java`: matcher 단위 테스트
