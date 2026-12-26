## 문제

논리 테스트 스위트를 `PUT /api/v1/dataQuality/testSuites` 로 같은 내용으로 다시 저장해도, 스위트 버전이 올라가고 `changeDescription` 에 `tests` 가 삭제된 것으로 기록된다. 기대 동작은 PUT 본문에 테스트 목록이 없으므로 `tests` 변경을 기록하지 않고, 바뀐 것이 없으면 버전도 유지하는 것이다.

## 문제 원인

원인은 한 곳이다. PUT 갱신 경로가 "저장된 원본"과 "요청 본문에서 만든 엔티티"를 비교하는데, `tests` 필드만 양쪽의 출처가 다르다.

1. `TestSuiteRepository` 생성자가 `putFields` 로 `"tests"` 를 넘긴다 (`TestSuiteRepository.java:151-152`, `UPDATE_FIELDS` 는 `:103`). 그래서 `EntityRepository.updateInternal` 이 원본을 `setFieldsInternal(original, putFields)` 로 채울 때 `setFields` 가 `getTestCases` 로 관계(CONTAINS)에 저장된 테스트 케이스 전체를 `original.tests` 에 넣는다 (`EntityRepository.java:5449`, `TestSuiteRepository.java:244`).
2. 반면 PUT 본문인 `CreateTestSuite` 에는 테스트 목록이 없다. `TestSuiteResource.createOrUpdate` 가 `mapper.createToEntity` 로 만든 엔티티의 `tests` 는 스키마 기본값 `null` 그대로다 (`testSuite.json:62-68`, `TestSuiteResource.java:725-741`).
3. `TestSuiteUpdater.entitySpecificUpdate` 는 이 `tests` 를 무조건 비교한다. `original.getTests()` 는 채워진 목록, `updated.getTests()` 는 `listOrEmpty` 로 빈 목록이 되어 `recordChange("tests", ...)` 가 "변경됨"으로 판단한다 (`TestSuiteRepository.java:1187-1193`). 이때 PUT 인지 PATCH 인지, 요청이 `tests` 를 보냈는지는 확인하지 않는다.
4. `recordChange` 가 `entityChanged` 를 켜고 `changeDescription` 에 항목을 추가하면 `fieldsChanged()` 가 참이 되어 `updateVersion` 이 버전을 올린다 (`EntityRepository.java:13955-13992`, `13898-13926`).

`shouldCompare` 는 `patchedFields == null` 이면 항상 true 를 돌려주므로, PUT 에서는 어떤 필드도 비교 대상에서 빠지지 않는다 (`EntityRepository.java:12309-12312`). 같은 문제를 피하려고 `createOrUpdate(..., patchedFields)` 오버로드가 있지만 `TestSuiteResource` 의 PUT 은 쓰지 않는다 (`EntityRepository.java:4743-4767`).

## 결과

내용이 같은 PUT 을 보낼 때마다 스위트 버전이 올라가고 `tests` 삭제 기록이 남는다. 이 기록에는 테스트 케이스 참조 전체가 들어가므로 큰 스위트는 저장할 때마다 변경 이력이 몇 MB 씩 쌓인다. 실제 테스트 케이스 관계는 지워지지 않는다. 설명만 바꿔도 `tests` 삭제가 함께 기록된다.

## 모듈 관계

- TestSuiteResource.createOrUpdate → TestSuiteMapper.createToEntity: PUT 본문 `CreateTestSuite` 를 `TestSuite` 로 변환. `tests` 는 채우지 않음
- TestSuiteResource.createOrUpdate → EntityRepository.createOrUpdate: `findByNameOrNull` 로 원본을 찾고 있으면 `update` 호출
- EntityRepository.createOrUpdate → EntityRepository.updateInternal: `setFieldsInternal(original, putFields)` 로 원본을 하이드레이트
- EntityRepository.updateInternal → TestSuiteRepository.setFields: `putFields` 에 `tests` 가 있어 `getTestCases` 로 원본 `tests` 채움
- TestSuiteRepository.setFields → TestSuiteRepository.getTestCases: `findTo(id, TEST_SUITE, CONTAINS, TEST_CASE)` 관계 조회
- EntityRepository.EntityUpdater.update → TestSuiteRepository.TestSuiteUpdater.entitySpecificUpdate: PUT 비교 실행 [이슈 지점]
- TestSuiteUpdater.entitySpecificUpdate → EntityUpdater.recordChange: `tests` 를 `fieldUpdated`/`fieldDeleted` 로 기록 [이슈 지점]
- EntityUpdater.recordChange → EntityUpdater.updateVersion: `fieldsChanged()` 가 참이면 버전 증가
- TestSuiteRepository 생성자 → EntityRepository 생성자: `patchFields`, `putFields` 로 `"tests"` 전달

## 동작 흐름

1. 클라이언트가 논리 스위트 이름과 설명이 같은 `CreateTestSuite` 를 `PUT /v1/dataQuality/testSuites` 로 보낸다.
2. `TestSuiteResource.createOrUpdate` 가 `basicEntityReference` 를 null 로 하고 `TestSuite` 로 변환한 뒤 `basic=false` 로 둔다. `tests` 는 null.
3. `EntityRepository.createOrUpdate` 가 FQN 으로 원본을 찾고 `updateInternal` 로 간다.
4. `setFieldsInternal(original, putFields)` 가 `TestSuiteRepository.setFields` 를 불러 `original.tests` 에 저장된 테스트 케이스 참조들을 채운다.
5. `TestSuiteUpdater` 가 `entitySpecificUpdate` 를 실행한다. `patchedFields` 가 null 이라 `compareAndUpdate("tests")` 가 실행된다.
6. `origTests`(N개) 와 `updatedTests`(빈 목록) 가 다르다고 보고 `recordChange("tests")` 가 변경을 기록한다. [증상 발생] (이슈는 `fieldsDeleted` 로 관찰했다. 이 코드로는 `updated` 가 빈 목록이면 `fieldsUpdated`, null 이면 `fieldsDeleted` 가 쓰인다. 아래 "추가로 확인할 점" 참고)
7. `updateVersion` 이 버전을 올리고 변경 기록이 저장된다. [증상 발생]
8. 관계 테이블은 건드리지 않으므로 테스트 케이스는 스위트에 그대로 남는다.

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/TestSuiteRepository.java

- 종류: 리포지토리 (내부 클래스 `TestSuiteUpdater` 포함)
- 역할: 테스트 스위트 저장, 조회, 갱신. 스위트에 속한 테스트 케이스는 `CONTAINS` 관계로 따로 저장한다.
- 입력: 원본과 갱신 `TestSuite`, `Operation`
- 동작: `setFields` 는 요청된 필드에 `tests` 가 있으면 관계에서 읽어 채운다. `TestSuiteUpdater` 는 `tests`, `testCaseResultSummary`, `dataContract` 를 비교한다. `getFieldsStrippedFromStorageJson` 이 `tests` 를 JSON 저장에서 뺀다 (`:836-838`).
- 출력: 변경 기록이 든 `changeDescription` 과 올라간 버전
- 이슈 관계: **고칠 곳.** PUT 에서 `tests` 를 무조건 비교한다.

```java
1183    public void entitySpecificUpdate(boolean consolidatingChanges) {
1184      updated
1185          .withBasic(original.getBasic())
1186          .withBasicEntityReference(original.getBasicEntityReference());
1187      compareAndUpdate(
1188          UPDATE_FIELDS,
1189          () -> {
1190            List<EntityReference> origTests = listOrEmpty(original.getTests());
1191            List<EntityReference> updatedTests = listOrEmpty(updated.getTests());
1192            recordChange(UPDATE_FIELDS, origTests, updatedTests);
1193          });
```

문제가 되는 줄은 1190-1192 이다. 요청이 `tests` 를 싣지 않았는데도(`updated.getTests()` 가 null) 빈 목록으로 바꿔 원본과 비교한다. 같은 메서드가 `basic` 과 `basicEntityReference` 는 원본 값으로 유지하는 패턴(1184-1186)을 이미 쓴다.

```java
 244    entity.setTests(fields.contains("tests") ? getTestCases(entity) : entity.getTests());
```

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/EntityRepository.java

- 종류: 공통 리포지토리 기반 클래스 (`EntityUpdater` 포함)
- 역할: PUT/PATCH 갱신 파이프라인, 변경 기록, 버전 증가
- 입력: `original`, `updated`, `patchedFields`
- 동작: `updateInternal` 이 원본을 `putFields` 로 채우고 (`:5449`), `shouldCompare` 가 `patchedFields == null` 이면 true 를 돌려준다 (`:12309-12312`). `recordChange` 가 `fieldAdded/fieldDeleted/fieldUpdated` 를 호출하고 (`:13955-13992`), `updateVersion` 이 `fieldsChanged()` 로 버전을 정한다 (`:13898-13926`).
- 출력: `PutResponse`
- 이슈 관계: 전제가 되는 곳. 공통 코드라 여기를 바꾸면 모든 엔티티에 영향을 주므로 `TestSuiteUpdater` 쪽에서 고치는 것이 안전하다 (추정).

```java
12309    protected boolean shouldCompare(String fieldName) {
12310      if (patchedFields == null || fieldName == null) {
12311        return true;
12312      }
```

### openmetadata-service/src/main/java/org/openmetadata/service/resources/dqtests/TestSuiteResource.java

- 종류: REST 리소스
- 역할: `PUT /v1/dataQuality/testSuites` (논리), `/executable`, `/basic` 의 진입점
- 입력: `CreateTestSuite`
- 동작: 논리 스위트용 `createOrUpdate` 가 `basicEntityReference` 를 null 로, `basic` 을 false 로 두고 `createOrUpdate` 를 호출한다 (`:725-741`).
- 출력: `Response`
- 이슈 관계: 호출하는 쪽. `/executable`, `/basic` 도 같은 `TestSuiteUpdater` 를 쓰므로 함께 영향을 받는다.

### openmetadata-service/src/main/java/org/openmetadata/service/resources/dqtests/TestSuiteMapper.java

- 종류: 매퍼
- 역할: `CreateTestSuite` 를 `TestSuite` 로 변환
- 이슈 관계: 전제가 되는 곳. `tests` 를 채우지 않아(파일에 `tests` 언급 없음) 갱신 엔티티의 `tests` 는 null 이다.

### openmetadata-spec/src/main/resources/json/schema/tests/testSuite.json

- 종류: 스키마
- 역할: `TestSuite` 의 `tests` 를 `entityReference` 배열, 기본값 null 로 정의 (`:62-68`)
- 이슈 관계: PUT 본문이 `tests` 를 줄 수 없다는 계약의 근거

## 추가로 확인할 점

- 이슈는 `fieldsDeleted` 에 `tests` 가 들어간다고 하는데, 읽은 코드로는 `updated.tests` 가 빈 목록이라 `recordChange` 가 `fieldUpdated`(`fieldsUpdated`)를 쓸 것으로 보인다 (`EntityRepository.java:13985-13989`). 저장 시 `fieldsUpdated` 를 `fieldsDeleted` 로 옮기는 후처리가 있는지 확인하지 못했다. 원인 위치에는 영향이 없다.
- 설명만 바꾼 PUT 에서 `description` 이 `fieldsUpdated` 로 올바르게 기록되는지는 실행으로 확인하지 못했다.
- PATCH 경로(`patchedFields` 지정)에서는 `tests` 를 보낸 경우에만 비교되는지 (`PATCH_FIELDS`, `validatePatch`) 확인하지 못했다.
- `/executable`, `/basic` PUT 이 같은 증상을 보이는지는 확인하지 못했다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/TestSuiteRepository.java: 스위트 리포지토리와 `TestSuiteUpdater`
- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/EntityRepository.java: PUT 파이프라인, `shouldCompare`, `recordChange`, `updateVersion`
- openmetadata-service/src/main/java/org/openmetadata/service/resources/dqtests/TestSuiteResource.java: PUT 엔드포인트
- openmetadata-service/src/main/java/org/openmetadata/service/resources/dqtests/TestSuiteMapper.java: 요청을 엔티티로 변환
- openmetadata-spec/src/main/resources/json/schema/tests/testSuite.json: `tests` 필드 정의
- openmetadata-service/src/test/java/org/openmetadata/service/jdbi3/TestSuiteRepositoryTest.java: 리포지토리 단위 테스트 (내용은 읽지 않음)
