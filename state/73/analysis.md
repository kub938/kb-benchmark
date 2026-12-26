## 문제

`adminPrincipals` 에 `admin` 이 없는 SSO 서버에서는 `admin` 사용자가 DB 에 없다(`GET /api/v1/users/name/admin` 이 404). 이 서버에서 LLM 메모리 추출을 켜고 Knowledge Center 문서를 만들면 추출이 항상 실패한다. 문서의 `processingStatus` 는 `Failed`, `processingError` 는 `user instance for admin not found` 가 되고 메모리는 하나도 저장되지 않는다.

## 문제 원인

원인은 한 곳에서 이어지는 하나의 흐름이다.

1. 추출기가 만든 메모리의 작성자(`updatedBy`)를 사용자 존재 여부와 무관하게 하드코딩된 `Entity.ADMIN_USER_NAME`("admin", `openmetadata-service/src/main/java/org/openmetadata/service/Entity.java:332`)으로 정한다 — `ContextMemoryExtractor.toMemory` (`openmetadata-service/src/main/java/org/openmetadata/service/context/center/ContextMemoryExtractor.java:224`). 이 메모리에는 `owners` 가 설정되지 않는다(206-225).
2. `ContextMemoryReconciler.planCreate` 가 이 메모리를 `memoryRepository.create(null, pill)` 로 저장한다 (`.../context/center/ContextMemoryReconciler.java:203-210`).
3. `ContextMemoryRepository.prepare` 가 `setCreatorAsDefaultOwner(entity, update)` 를 부른다 (`openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/ContextMemoryRepository.java:625`). 이 메서드는 owners 가 비어 있으면 `updatedBy` 이름으로 `Entity.getEntityReferenceByName(Entity.USER, entity.getUpdatedBy(), Include.NON_DELETED)` 를 호출해 소유자로 삼는다 (748-756). `admin` 사용자가 없으면 `EntityRepository.getReferenceByName` 이 `EntityNotFoundException`("user instance for admin not found")을 던진다. 이 예외는 잡히지 않는다.
4. 예외는 `runExtraction` → `ContextFileProcessingService.runMemoryExtractionInternal` (`.../ContextFileProcessingService.java:477-497`) 또는 페이지 엔진의 실패 기록으로 올라가 문서를 `Failed` 로 만들고 `processingError` 에 메시지를 남긴다.

참고로 같은 prepare 의 앞부분(`requireWritableByWriter`, 592행)은 `ContextMemoryWriteAccess.isPrivilegedWriter("admin")` 이 `SecurityUtil.sameIdentifier(ADMIN_USER_NAME, writer)` 로 먼저 true 가 되어 사용자 조회 없이 통과한다 (`ContextMemoryWriteAccess.java:74-77`). `isAdminOrBot` 은 `EntityNotFoundException` 을 삼킨다 (99-108). 즉 "존재하지 않는 admin" 을 허용하는 쪽은 이미 방어가 있고, 소유자 지정 단계만 방어가 없다.

작성자가 `admin` 인 곳은 이 외에도 있다(`ContextMemoryReconciler.java:350,365`, `MemoryCopy.java:45`, `MemoryLinkWrites.java:52`, `MemorySourceLifecycle.java:218,304,355,499`). 이들은 update/delete/restore 경로라 `setCreatorAsDefaultOwner` 의 `update` 가드(749)에 걸려 소유자 조회를 하지 않으므로 이 증상과는 별개다(추정: update 경로의 다른 사용자 조회는 확인하지 않음).

## 결과

`admin` 사용자가 없는 서버에서는 Context Center 의 파일·문서 메모리 추출이 항상 실패해 메모리가 만들어지지 않고, 문서가 `Failed` 로 남는다. 재시도해도 같은 이유로 다시 실패한다.

## 모듈 관계

- ContextFileProcessingService → ContextProcessingEngine(FileContextProcessingEngine): `runMemoryExtraction` 이 `fileEngine().runExtraction(fileId)` 호출
- PageContextProcessingEngine → ContextProcessingEngine: 페이지(문서) 추출도 같은 `runExtraction` 공유
- ContextProcessingEngine → ContextMemoryExtractor: `extractor.derive(...)` 로 ContextMemory 후보 생성
- ContextMemoryExtractor → ContextMemory: `toMemory` 가 `updatedBy = "admin"` 으로 설정, owners 없음 [이슈 지점]
- ContextProcessingEngine → ContextMemoryReconciler: `reconciler.reconcile(...)`
- ContextMemoryReconciler → ContextMemoryRepository: `planCreate` 가 `memoryRepository.create(null, pill)` 호출
- ContextMemoryRepository → Entity/UserRepository: `setCreatorAsDefaultOwner` 가 `getEntityReferenceByName(USER, "admin")` 호출 → 사용자 없음으로 예외 [이슈 지점]
- ContextMemoryRepository → ContextMemoryWriteAccess: `requireWritableByWriter` 가 `isPrivilegedWriter`, `requireOwnedByWriter` 호출
- ContextMemoryResource → ContextMemoryRepository: 사용자가 직접 만드는 메모리도 같은 prepare 를 탐(소유자 유지 요구와 관련)

## 동작 흐름

1. 서버가 `admin` 이 없는 `AUTHORIZER_ADMIN_PRINCIPALS` 로 시작된다. `admin` 사용자 없음.
2. 사용자가 Knowledge Center 문서를 만들면 추출 job 이 큐에 들어간다(`PageContextProcessingEngine.scheduleAt`, job 소유 문자열은 `"admin"`이지만 단순 문자열이라 문제 없음).
3. job 이 `ContextProcessingEngine.runExtraction` → `extractAndReconcile` 를 실행하고 LLM 으로 `ContextMemoryExtractor.derive` 가 `KnowledgePill` 을 메모리로 변환한다. `toMemory` 가 `updatedBy="admin"`, owners 없음으로 만든다.
4. `ContextMemoryReconciler.reconcile` 이 새 메모리마다 `memoryRepository.create(null, pill)` 을 호출한다.
5. `ContextMemoryRepository.prepare` 의 `requireWritableByWriter` 는 `admin` 을 특권 작성자로 보고 통과한다.
6. `setCreatorAsDefaultOwner` 가 owners 가 비어 있으므로 `getEntityReferenceByName(USER, "admin")` 을 호출한다. [증상 발생] `EntityNotFoundException: user instance for admin not found`
7. 예외가 엔진 밖으로 전파되고 문서가 `processingStatus=Failed`, `processingError="user instance for admin not found"` 로 기록된다. 메모리는 저장되지 않는다.

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/context/center/ContextMemoryExtractor.java
- 종류: 서비스. 역할: 문서 텍스트를 LLM 으로 `KnowledgePill` 로 바꿔 `ContextMemory` 후보를 만든다.
- 입력: 원문 텍스트, 출처 참조, 출처 유형. 출력: owners 없는 `ContextMemory` 목록.
- 이슈 관계: 작성자를 항상 `admin` 으로 고정한다. 고칠 곳 후보.

```java
206   private ContextMemory toMemory(
207       KnowledgePill pill, EntityReference sourceRef, ContextMemorySourceType sourceType) {
...
223         .withShareConfig(new MemoryShareConfig().withVisibility(MemoryVisibility.ENTITY))
224         .withUpdatedBy(Entity.ADMIN_USER_NAME)   // 항상 "admin"
225         .withUpdatedAt(System.currentTimeMillis());
```

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/ContextMemoryRepository.java
- 종류: 저장소(EntityRepository). 역할: ContextMemory 저장과 검증, 소유자·상태·도메인 준비.
- 입력: `ContextMemory entity`, `update` 플래그. 동작: `prepare` 에서 작성자 검증 후 `setCreatorAsDefaultOwner` 로 생성자를 소유자로 지정. 출력: 소유자가 채워진 엔티티 또는 예외.
- 이슈 관계: 실제로 예외가 나는 곳. 고칠 곳.

```java
748   private void setCreatorAsDefaultOwner(ContextMemory entity, boolean update) {
749     if (update || !nullOrEmpty(entity.getOwners())) {
750       return;
751     }
752     entity.setOwners(
753         List.of(
754             Entity.getEntityReferenceByName(
755                 Entity.USER, entity.getUpdatedBy(), Include.NON_DELETED)));   // admin 없으면 throw
756   }
```

기대 동작: 존재하는 사용자가 만든 메모리는 그 사용자가 소유자(현 동작 유지), 소유자를 직접 지정한 메모리는 그대로 유지(749행 가드가 이미 처리), 사용자가 없을 때만 소유자 없이 저장하도록 처리해야 한다(고치는 방법 제안이 아니라 현 구조 설명).

### openmetadata-service/src/main/java/org/openmetadata/service/resources/context/ContextMemoryWriteAccess.java
- 종류: 접근 제어 유틸. 역할: 메모리 작성자 권한(특권 작성자, 소유자 일치, 참조 열람) 검사.
- 이슈 관계: `isPrivilegedWriter("admin")` 이 사용자 존재와 무관하게 true 라서 작성 검사는 통과한다. 이후 owners 검사(`requireOwnedByWriter`, 111-115)는 특권 작성자가 아닐 때만 호출된다. 같은 파일의 `isAdminOrBot` 은 사용자 없음 예외를 삼키는 방어 패턴을 이미 쓴다.

```java
74   public static boolean isPrivilegedWriter(String writer) {
75     return writer != null
76         && (SecurityUtil.sameIdentifier(Entity.ADMIN_USER_NAME, writer) || isAdminOrBot(writer));
77   }
```

### openmetadata-service/src/main/java/org/openmetadata/service/context/center/ContextMemoryReconciler.java
- 종류: 서비스. 역할: 추출된 메모리를 기존 메모리와 맞춰 생성·갱신·보관 계획을 세우고 실행.
- 이슈 관계: `planCreate` 가 `memoryRepository.create(null, pill)` 로 위 예외 경로를 호출하는 쪽. 직접 고칠 필요는 낮음.

```java
207     plan.writes.add(
208         () -> memoryRepository.create(null, pill.withUpdatedAt(System.currentTimeMillis())));
```

### openmetadata-service/src/main/java/org/openmetadata/service/context/center/ContextProcessingEngine.java
- 종류: 추상 엔진. 역할: 출처 하나에 대해 해시 확인, LLM 추출, 조정 전체 파이프라인을 실행(`runExtraction`, 76-87).
- 이슈 관계: 예외를 호출자로 전파한다. `lastEditorOf` (138-140)도 `admin` 을 기본값으로 쓰지만 출처 엔티티 갱신용이라 이 이슈의 직접 원인은 아니다.

### openmetadata-service/src/main/java/org/openmetadata/service/context/center/ContextFileProcessingService.java
- 종류: 서비스. 역할: 파일 처리와 메모리 추출 job 큐잉/실행. `runMemoryExtractionInternal` (477-497)이 예외를 `recordMemoryFailure` 로 기록하고 다시 던진다.
- 이슈 관계: 실패 상태와 메시지가 문서에 기록되는 곳(증상 전달 경로). 고칠 곳은 아님.

## 추가로 확인할 점

- 페이지(Knowledge Center 문서) 쪽에서 실패 메시지를 `processingError` 에 저장하는 정확한 위치(`PageContextProcessingEngine` 후반부)는 읽지 않았다 (추정: file 경로와 같은 방식).
- `MemoryCopy`, `MemorySourceLifecycle` 등 `ADMIN_USER_NAME` 을 쓰는 create 경로가 있는지 확인하지 않았다(MemoryCopy 는 `updatedBy=admin` 으로 복사본을 만든다 — 생성 경로면 같은 문제 가능, 추정).
- 소유자가 없는 메모리가 이후 가시성·권한 계산(`ContextMemoryVisibility`)에서 문제를 일으키는지는 확인하지 않았다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/context/center/ContextMemoryExtractor.java: 메모리를 만들며 `updatedBy=admin` 고정
- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/ContextMemoryRepository.java: `setCreatorAsDefaultOwner` 에서 admin 사용자 조회 실패
- openmetadata-service/src/main/java/org/openmetadata/service/resources/context/ContextMemoryWriteAccess.java: 특권 작성자 판단과 소유자 검사
- openmetadata-service/src/main/java/org/openmetadata/service/context/center/ContextMemoryReconciler.java: `create` 호출 지점
- openmetadata-service/src/main/java/org/openmetadata/service/context/center/ContextProcessingEngine.java: 추출 파이프라인
- openmetadata-service/src/main/java/org/openmetadata/service/context/center/ContextFileProcessingService.java: 파일 추출 job 실행과 실패 기록
- openmetadata-service/src/main/java/org/openmetadata/service/context/center/MemoryCopy.java: `updatedBy=admin` 으로 메모리 복사
- openmetadata-service/src/main/java/org/openmetadata/service/Entity.java: `ADMIN_USER_NAME`, `getEntityReferenceByName`
- openmetadata-service/src/test/java/org/openmetadata/service/jdbi3/ContextMemoryRepositoryTest.java: 저장소 단위 테스트
