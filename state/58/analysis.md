## 문제

v1104 데이터 마이그레이션(`entity_extension` 의 이전 버전 기록에서 `status` 를 `entityStatus` 로 바꿈)이 도중에 DB 오류(예: 잠금 시간 초과)로 실패해도 예외가 밖으로 나가지 않아 성공으로 기록된다. 다음 서버 시작 때 다시 실행되지 않아 용어(glossaryTerm)와 데이터 계약(dataContract)의 이전 버전 조회가 계속 500 오류를 낸다.

## 문제 원인

예외가 세 겹의 `catch (Exception e)` 에서 로그만 남기고 삼켜진다. 두 가지가 겹친다.

1. **용어, 데이터 계약 각각의 처리 메서드가 예외를 삼킨다.** `migrateGlossaryTermEntityExtensionStatus` (`MigrationUtil.java:34-68`) 와 `migrateDataContractEntityExtensionStatus` (`MigrationUtil.java:70-104`) 는 카운트 쿼리와 배치 UPDATE 를 `try` 로 감싸고 `catch` 에서 `LOG.error` 만 한 뒤 그때까지 센 `totalMigrated` 를 반환한다. 용어 쪽이 실패해도 데이터 계약 쪽은 이어서 실행된다. 두 처리는 서로 독립이다.
2. **진입 메서드도 한 번 더 삼킨다.** `migrateEntityExtensionStatus` (`MigrationUtil.java:18-32`) 가 두 메서드를 `try` 로 감싸고 `catch` 에서 `LOG.error` 만 한다. 1번에서 이미 삼켰으니 실제로 여기까지 오는 예외는 거의 없지만, 1번만 고치면 이 `catch` 가 다시 삼킨다. 요약 로그에는 `===== MIGRATION COMPLETE =====` 가 항상 찍힌다.
3. **호출자가 정상 종료를 성공으로 기록한다.** MySQL/Postgres 의 `Migration.runDataMigration` (`mysql/v1104/Migration.java:15-20`, `postgres/v1104/Migration.java:15-20`) 은 `migrateEntityExtensionStatus()` 만 부르고 반환한다. `MigrationWorkflow` 는 `process.runDataMigration()` 직후 `recordDataMigration(process)` 로 `SERVER_MIGRATION_SQL_LOGS` 에 이 버전의 코드 지문(identity)을 기록한다 (`MigrationWorkflow.java:457-465, 536-542`). 예외가 없으니 기록이 남고, `hasPendingDataMigration` (`MigrationWorkflow.java:523-534`) 은 기록이 있으면 대기 작업이 아니라고 판단해 다시 실행하지 않는다.

워크플로 쪽은 예외가 올라오면 이미 올바르게 처리한다. `runStepAndAddStatus` (`MigrationWorkflow.java:601-612`) 는 예외를 받으면 `forceMigrations` 가 아닐 때 다시 던지고, 그러면 `recordDataMigration` 이 실행되지 않아 다음 시작 때 재시도된다. 그래서 문제는 워크플로가 아니라 `MigrationUtil` 이 예외를 올리지 않는 것이다.

## 결과

한 번 실패하면 `status` 필드가 그대로 남은 이전 버전 기록이 영구히 남는다. 그 기록을 읽는 용어와 데이터 계약의 이전 버전 조회가 500 오류를 내고, 서버를 재시작해도 고쳐지지 않는다. 운영자는 오류가 로그에만 있어 알아차리기 어렵다.

## 모듈 관계

- `MigrationWorkflow.runMigrationWorkflow` → `MigrationProcess.runDataMigration`: 버전마다 호출하고 직후 `recordDataMigration` 으로 성공을 기록한다 (`MigrationWorkflow.java:457-465`)
- `MigrationWorkflow.runStepAndAddStatus` → 예외 전파: 예외를 받으면 `forceMigrations` 가 아닐 때 다시 던져 기록을 막는다 (`MigrationWorkflow.java:601-612`)
- `MigrationWorkflow.hasPendingDataMigration` → `MigrationDAO.getSqlQuery`: `SERVER_MIGRATION_SQL_LOGS` 에 identity 가 있으면 재실행하지 않는다 (`MigrationWorkflow.java:523-534`)
- `mysql/v1104/Migration.runDataMigration` → `MigrationUtil.migrateEntityExtensionStatus`: `ConnectionType.MYSQL` 로 호출
- `postgres/v1104/Migration.runDataMigration` → `MigrationUtil.migrateEntityExtensionStatus`: `ConnectionType.POSTGRES` 로 호출
- `MigrationUtil.migrateEntityExtensionStatus` [이슈 지점] → `migrateGlossaryTermEntityExtensionStatus`, `migrateDataContractEntityExtensionStatus`: 순서대로 호출하고 `catch` 에서 삼킴
- `migrateGlossaryTermEntityExtensionStatus` [이슈 지점] → `...PostgresBatch`/`...MySQLBatch`: 카운트 후 배치 UPDATE, `catch` 에서 삼킴
- `migrateDataContractEntityExtensionStatus` [이슈 지점] → `...PostgresBatch`/`...MySQLBatch`: 같은 구조
- `MigrationProcessImpl.getDataMigrationIdentity` → `MigrationCodeFingerprint.of`: `runDataMigration` 을 오버라이드한 클래스만 identity 를 가진다 (`MigrationProcessImpl.java:188-199`)

## 동작 흐름

1. 서버 시작 시 `MigrationWorkflow` 가 대기 중인 버전 목록을 만든다. v1104 는 `hasPendingDataMigration` 이 true 라 대상이 된다.
2. `runSchemaChanges` 후 `shouldRunDataMigration` 이 true 이면 `runStepAndAddStatus` 안에서 `process.runDataMigration()` 을 부른다.
3. v1104 `Migration.runDataMigration` 이 `MigrationUtil.migrateEntityExtensionStatus()` 를 부른다.
4. `migrateGlossaryTermEntityExtensionStatus` 가 카운트 쿼리를 보내고 배치 UPDATE(500건씩)를 반복한다.
5. 중간에 DB 오류(잠금 시간 초과 등)가 난다. [증상 발생] `catch` 가 `LOG.error` 만 하고 `totalMigrated` 를 반환한다. 예외는 사라진다.
6. 데이터 계약 처리가 이어서 실행된다. 여기서도 실패하면 같은 방식으로 삼켜진다.
7. `migrateEntityExtensionStatus` 가 `MIGRATION COMPLETE` 를 로그에 남기고 정상 반환한다.
8. `runStepAndAddStatus` 가 성공으로 보고, `recordDataMigration` 이 identity 를 `SERVER_MIGRATION_SQL_LOGS` 에 기록한다. [증상 발생]
9. 다음 시작 때 `hasPendingDataMigration` 이 false 라 v1104 데이터 마이그레이션이 건너뛰어진다. `status` 가 남은 기록은 그대로이고 이전 버전 조회가 500 을 낸다. [증상 발생]

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/migration/utils/v1104/MigrationUtil.java

- 종류: 마이그레이션 유틸 클래스 (`Handle`, `ConnectionType` 을 생성자로 받음)
- 역할: `entity_extension` 의 glossaryTerm, dataContract 이전 버전 JSON 에서 `status` 를 `entityStatus` 로 옮긴다. dataContract 의 `Active` 는 `Approved` 로 바꾼다.
- 입력: `Handle`, `ConnectionType` (MySQL/Postgres)
- 동작: 카운트 쿼리로 대상 수를 구하고, 0이면 건너뛰고, 아니면 DB 종류별 배치 UPDATE 를 `BATCH_SIZE`(500)씩 반복한다. 배치마다 `Thread.sleep(100)`.
- 출력: 옮긴 건수(`int`). 진입 메서드는 `void`.
- 이슈 관계: 수정 대상. 세 곳의 `catch` 가 예외를 삼킨다.

```java
18  public void migrateEntityExtensionStatus() {
22    try {
23      totalMigrated += migrateGlossaryTermEntityExtensionStatus();
24      totalMigrated += migrateDataContractEntityExtensionStatus();
25    } catch (Exception e) {
26      LOG.error("✗ FAILED migrating entity_extension status: {}", e.getMessage(), e);   // 삼킴 (3)
27    }
...
62    } catch (Exception e) {
63      LOG.error(
64          "✗ FAILED migrating entity_extension for glossaryTerm status: {}", e.getMessage(), e);  // 삼킴 (1)
65    }
67    return totalMigrated;
...
98    } catch (Exception e) {
99      LOG.error(
100         "✗ FAILED migrating entity_extension for dataContract status: {}", e.getMessage(), e);  // 삼킴 (2)
101   }
```

### openmetadata-service/src/main/java/org/openmetadata/service/migration/mysql/v1104/Migration.java, postgres/v1104/Migration.java

- 종류: `MigrationProcessImpl` 서브클래스
- 역할: v1104 데이터 마이그레이션의 DB별 진입점.
- 입력: `MigrationFile`, 부모에서 주입된 `handle`
- 동작: `runDataMigration` 이 `new MigrationUtil(handle, ConnectionType.MYSQL|POSTGRES).migrateEntityExtensionStatus()` 만 호출한다. `@SneakyThrows` 가 붙어 있어 `MigrationUtil` 이 던지는 예외는 그대로 올라간다.
- 출력: 없음. 예외 없이 끝나면 성공으로 취급된다.
- 이슈 관계: 직접 고칠 필요는 없다. `MigrationUtil` 이 예외를 올리면 그대로 전파된다.

### openmetadata-service/src/main/java/org/openmetadata/service/migration/api/MigrationWorkflow.java

- 종류: 마이그레이션 실행 서비스
- 역할: 대기 중인 버전을 순서대로 실행하고 성공한 데이터 마이그레이션을 `SERVER_MIGRATION_SQL_LOGS` 에 기록한다.
- 입력: `MigrationProcess` 목록, `forceMigrations` 플래그
- 동작: `runStepAndAddStatus` 가 `runDataMigration()` + `recordDataMigration()` 을 한 단계로 묶어 실행한다. 예외가 나면 `forceMigrations` 가 아닐 때 다시 던져 기록과 이후 단계를 막는다.
- 출력: `SERVER_MIGRATION_SQL_LOGS`, `SERVER_CHANGE_LOG` 기록
- 이슈 관계: 전제가 되는 곳. 예외를 받으면 올바르게 동작하므로 고칠 필요가 없다.

```java
457  if (shouldRunDataMigration(process)) {
460    runStepAndAddStatus(
461        row,
462        () -> {
463          process.runDataMigration();
464          recordDataMigration(process);
465        });
```

```java
603  try {
604    process.call();
605    row.add(SUCCESS_MSG);
606  } catch (Exception e) {
607    row.add(FAILED_MSG + e.getMessage());
608    if (!forceMigrations) {
609      throw e;
610    }
611  }
```

### openmetadata-service/src/main/java/org/openmetadata/service/migration/api/MigrationProcessImpl.java

- 종류: 마이그레이션 기본 구현
- 역할: `getDataMigrationIdentity` 가 `runDataMigration` 을 오버라이드한 클래스에만 `MigrationCodeFingerprint.of(getClass())` 를 돌려준다 (`:188-199`).
- 이슈 관계: v1104 `Migration` 이 오버라이드하므로 identity 가 있고, 기록되면 재실행이 막힌다. 전제가 되는 곳이다.

### openmetadata-service/src/test/java/org/openmetadata/service/migration/utils/v1104/MigrationUtilTest.java

- 종류: 단위 테스트
- 역할: `migrateEntityExtensionStatus` 의 배치 SQL 과 실패 동작을 검증한다.
- 이슈 관계: 현재 동작을 고정하는 테스트가 있다. `migrateEntityExtensionStatusContinuesAfterGlossaryExtensionFailures` (`:98-111`) 는 용어 쪽 실패 시 `assertDoesNotThrow` 로 예외 없음을 기대한다. 수정하면 이 테스트가 깨지므로 "예외를 던지고 `createUpdate` 는 호출되지 않음"으로 바꿔야 한다.

```java
99   void migrateEntityExtensionStatusContinuesAfterGlossaryExtensionFailures() {
100    when(handle.createQuery(GLOSSARY_EXTENSION_COUNT_POSTGRES).mapTo(Integer.class).one())
101        .thenThrow(new IllegalStateException("glossary extension query failed"));
...
107    assertDoesNotThrow(migrationUtil::migrateEntityExtensionStatus);   // 수정 후에는 실패 기대로 바뀌어야 함
```

### openmetadata-service/src/main/java/org/openmetadata/service/migration/utils/v1100/MigrationUtil.java

- 종류: 마이그레이션 유틸 (같은 패턴의 이전 버전)
- 역할: 용어, 데이터 계약의 `entityStatus` 를 옮긴다.
- 이슈 관계: 같은 방식으로 `catch (Exception e)` 에서 `LOG.error` 만 하는 곳이 있다 (`:65-67`, `:99-101`, `:371-373`). 이슈 범위는 v1104 이지만, 같은 결함이 있을 수 있어 참고용으로 둔다 (추정: 이슈 범위 밖).

## 추가로 확인할 점

- `forceMigrations` 가 켜진 경우 `runStepAndAddStatus` 는 예외를 던지지 않고 기록까지 진행하지는 않는다. 예외가 나면 `recordDataMigration` 이 같은 람다 안에서 건너뛰어지므로 기록되지 않는 것으로 보인다 (추정, 실행으로 확인하지 못함).
- 일부 배치만 적용된 뒤 실패해도 재실행 시 `status` 가 남은 행만 다시 대상이 되므로 중복 변환 위험이 없다. WHERE 절이 `status` 있고 `entityStatus` 없는 행만 고르기 때문이다 (SQL 을 읽어 확인, 실제 DB 로 실행하지는 않음).
- 이슈 본문의 500 오류가 어느 API 경로에서 나는지는 코드로 확인하지 않았다.

## 참고 파일

- `openmetadata-service/src/main/java/org/openmetadata/service/migration/utils/v1104/MigrationUtil.java`: 예외를 삼키는 v1104 마이그레이션 본체
- `openmetadata-service/src/main/java/org/openmetadata/service/migration/mysql/v1104/Migration.java`: MySQL 진입점
- `openmetadata-service/src/main/java/org/openmetadata/service/migration/postgres/v1104/Migration.java`: Postgres 진입점
- `openmetadata-service/src/main/java/org/openmetadata/service/migration/api/MigrationWorkflow.java`: 성공 기록과 재실행 판단
- `openmetadata-service/src/main/java/org/openmetadata/service/migration/api/MigrationProcessImpl.java`: identity 계산
- `openmetadata-service/src/test/java/org/openmetadata/service/migration/utils/v1104/MigrationUtilTest.java`: 현재 동작을 고정한 단위 테스트
- `openmetadata-service/src/main/java/org/openmetadata/service/migration/utils/v1100/MigrationUtil.java`: 같은 패턴의 이전 버전 마이그레이션
