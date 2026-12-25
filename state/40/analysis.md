## 문제

`NoopClient` 를 파이프라인 서비스 클라이언트로 쓰는 환경에서 `GET /api/v1/services/ingestionPipelines/status` 가 `MeteredPipelineServiceClient.respondWithMetering` 의 `NullPointerException` 으로 실패한다고 보고됐다. 기대 동작은 예외 없는 정상 응답이다.

**현재 `main`(9f1e9a84) 코드로 이슈의 스택 그대로 재현되는지는 확인되지 않았다.** `getServiceStatus()` 경로에는 이미 null 방어가 있다(아래 문제 원인 참고). 같은 종류의 NPE 는 `NoopClient` 의 다른 메서드 경로에는 남아 있다.

## 문제 원인

원인은 두 부분이 이어진 구조다.

1. **`NoopClient` 가 `null` 을 반환한다.** `NoopClient.java:37-55` 의 `getServiceStatusInternal`, `runAutomationsWorkflow`, `runApplicationFlow`, `validateAppRegistration` 이 `PipelineServiceClientResponse` 대신 `return null` 한다. (`deployPipeline`, `runPipeline` 등은 예외를 던진다.)
2. **`MeteredPipelineServiceClient.respondWithMetering` 이 결과가 null 일 수 있다고 가정하지 않는다.** `MeteredPipelineServiceClient.java:69-75` 에서 `result.getCode()` 를 바로 호출한다. `PipelineServiceClientResponse` 를 반환하는 위임 메서드는 모두 이 헬퍼를 거친다. 이 `NullPointerException` 은 `catch (Exception e)` (87-90행)가 잡아 `status=unknown` 카운터만 올리고 다시 던진다.

**상태 조회 경로 (`getServiceStatus`):**
- `MeteredPipelineServiceClient.getServiceStatus()` (210-212행)는 `decoratedClient.getServiceStatus()` 를 `respondWithMetering` 에 넘긴다.
- `NoopClient` 가 상속하는 `PipelineServiceClient.getServiceStatus()` (`openmetadata-spec/.../PipelineServiceClient.java:240-249`)는 `getServiceStatusInternal()` 이 null 이어도 `buildUnhealthyStatus("Pipeline service returned no response")` 를 반환한다. `isRetryableStatus` (264-266행)도 null 을 재시도하지 않는다.
- 그러므로 이 경로에서는 `respondWithMetering` 에 null 이 들어가지 않는다. 이슈의 스택(`getRESTStatus → getServiceStatus → respondWithMetering`)은 이 방어가 들어가기 전 코드의 스택으로 보인다 (추정).

**아직 남은 null 경로:** `NoopClient.runAutomationsWorkflow`, `runApplicationFlow`, `validateAppRegistration` 은 `PipelineServiceClient` 의 어떤 null 방어도 거치지 않고 `MeteredPipelineServiceClient` 의 `respondWithMetering` 으로 바로 간다 (`MeteredPipelineServiceClient.java:219-235`). 호출하면 같은 `NPE` 가 난다.

**상태 조회 결과가 정상 응답은 아니다:** `NoopClient` 의 `getServiceStatusInternal` 이 null 이라 `getServiceStatus()` 는 code 500, reason "Pipeline service returned no response", platform null(`NoopClient` 는 `setPlatform` 을 하지 않는 것으로 보임, 추정) 인 응답을 준다. 이슈의 기대 결과("정상 응답")와는 다르다.

## 결과

- 이슈 보고 시점에는 화면이 상태를 주기적으로 조회할 때마다 서버 로그에 같은 `NullPointerException` 이 쌓였다.
- 현재 `main` 에서 `NoopClient` 로 `status` 를 조회하면 예외는 없지만 code 500 "no response" 로 비정상 상태가 보고된다. 비관리자에게는 reason 이 일반 문구로 바뀌어 전달된다.
- `NoopClient` 환경에서 자동화 워크플로 실행, 앱 실행, 외부 앱 등록 검증을 호출하면 `NPE` 가 난다.

## 모듈 관계

- IngestionPipelineResource.getRESTStatus → MeteredPipelineServiceClient.getServiceStatus: `GET /services/ingestionPipelines/status` 가 `pipelineServiceClient.getServiceStatus()` 호출
- SystemRepository.getPipelineServiceClientValidation → MeteredPipelineServiceClient.getServiceStatus: 시스템 검증에서 `pipelineResponse.getCode()` 를 읽음
- PipelineServiceClientFactory.createPipelineServiceClient → MeteredPipelineServiceClient: 설정된 클래스(`NoopClient` 등)를 리플렉션으로 만들어 `new MeteredPipelineServiceClient(client)` 로 감싸 전역 클라이언트로 보관
- MeteredPipelineServiceClient.respondWithMetering → NoopClient: 위임 호출 결과가 null 이면 `result.getCode()` 에서 NPE [이슈 지점]
- MeteredPipelineServiceClient.getServiceStatus → PipelineServiceClient.getServiceStatus: 위임. 여기서 null 이 `buildUnhealthyStatus` 로 바뀜
- NoopClient → PipelineServiceClient: 상속. `getServiceStatusInternal` 등 추상 메서드를 null 반환으로 구현 [이슈 지점]
- WorkflowResource → MeteredPipelineServiceClient.runAutomationsWorkflow: 결과를 그대로 반환
- AppMarketPlaceMapper → MeteredPipelineServiceClient.validateAppRegistration: `response.getCode()` 를 다시 읽음 (null 이면 여기서도 NPE)

## 동작 흐름

1. `PIPELINE_SERVICE_CLIENT_ENABLED=true`, `PIPELINE_SERVICE_CLIENT_CLASS_NAME=...NoopClient` 로 서버를 시작한다. `PipelineServiceClientFactory` 가 `NoopClient` 를 만들고 `MeteredPipelineServiceClient` 로 감싼다 (`PipelineServiceClientFactory.java:89-96`).
2. 화면이 `GET /api/v1/services/ingestionPipelines/status` 를 호출한다.
3. `IngestionPipelineResource.getRESTStatus` 가 `pipelineServiceClient.getServiceStatus()` 를 호출한다 (`IngestionPipelineResource.java:1008`).
4. `MeteredPipelineServiceClient.getServiceStatus` 가 `respondWithMetering(GET_STATUS, decoratedClient::getServiceStatus)` 를 실행한다.
5. `PipelineServiceClient.getServiceStatus` 가 `getServiceStatusInternal` (`NoopClient`, null 반환) 결과를 받는다.
   - 현재 `main`: null 이면 code 500 "no response" 응답으로 바꿔 반환한다.
   - 이슈 보고 시점(추정): null 을 그대로 반환했다.
6. `respondWithMetering` 이 `result.getCode()` 를 호출한다. [증상 발생 — result 가 null 이면 NPE. 현재 `main` 의 상태 조회 경로에서는 5단계의 방어 때문에 발생하지 않고, `runAutomationsWorkflow` 등 다른 `NoopClient` 호출에서 발생한다]
7. `getRESTStatus` 가 code 500 응답을 받아 비관리자에게는 reason 을 가린 응답을 준다 (`IngestionPipelineResource.java:1009-1020`). [증상 발생 — 기대한 정상 응답이 아님]

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/MeteredPipelineServiceClient.java

- 종류: 데코레이터 클래스 (`PipelineServiceClientInterface` 구현)
- 역할: 실제 파이프라인 서비스 클라이언트를 감싸 호출마다 `pipeline_client_request_status` 메트릭을 올린다.
- 입력: 위임 대상 클라이언트의 메서드 호출
- 동작: `PipelineServiceClientResponse` 를 반환하는 메서드는 `respondWithMetering` 을, `Map`/`String` 반환 메서드는 `executeWithMetering` 을 쓴다. `respondWithMetering` 은 결과의 `getCode()` 를 status 라벨로 쓴다.
- 출력: 위임 결과 그대로 (예외는 메트릭 후 다시 던짐)
- 이슈 관계: **고칠 곳.** 결과 null 을 처리하지 않는다.

```java
66  private PipelineServiceClientResponse respondWithMetering(
67      String name, Supplier<PipelineServiceClientResponse> operation) {
68    try {
69      PipelineServiceClientResponse result = operation.get();
70      Metrics.counter(
71              "pipeline_client_request_status",
72              "operation",
73              name,
74              "status",
75              Integer.toString(result.getCode()))   // result == null 이면 NPE
76          .increment();
77      return result;
```

### openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/noop/NoopClient.java

- 종류: 파이프라인 서비스 클라이언트 구현 (`PipelineServiceClient` 상속)
- 역할: 파이프라인 서비스를 쓰지 않을 때 쓰는 클라이언트. 배포·실행·삭제·토글·중단은 `PipelineServiceClientException` 을 던진다.
- 동작: 상태·워크플로·앱 관련 메서드와 로그, 호스트 IP 는 null 을 반환한다.
- 이슈 관계: **고칠 곳.** null 을 반환하는 `PipelineServiceClientResponse` 메서드가 NPE 의 출발점이다.

```java
37  @Override
38  public PipelineServiceClientResponse getServiceStatusInternal() {
39    return null;
40  }
42  @Override
43  public PipelineServiceClientResponse runAutomationsWorkflow(Workflow workflow) {
44    return null;
45  }
47  @Override
48  public PipelineServiceClientResponse runApplicationFlow(App application) {
49    return null;
50  }
52  @Override
53  public PipelineServiceClientResponse validateAppRegistration(AppMarketPlaceDefinition app) {
54    return null;
55  }
```

### openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline/PipelineServiceClient.java

- 종류: 추상 클래스
- 역할: 클라이언트 공통 로직. 상태 조회 재시도, 상태 응답 생성(`buildHealthyStatus`, `buildUnhealthyStatus`, `buildStatus`).
- 동작: `getServiceStatus()` 는 비활성이면 "disabled" 정상 응답을, 아니면 `getServiceStatusInternal` 을 Resilience4j 로 재시도해 실행하고 null 이면 code 500 응답으로 바꾼다.
- 이슈 관계: **전제.** 상태 조회 경로의 null 은 여기서 막힌다. `runAutomationsWorkflow` 등은 여기서 감싸지 않는다.

```java
240  public PipelineServiceClientResponse getServiceStatus() {
241    if (!pipelineServiceClientEnabled) {
242      return buildHealthyStatus(DISABLED_STATUS).withPlatform(DISABLED_STATUS);
243    }
244    PipelineServiceClientResponse response =
245        retryForServiceStatus().executeSupplier(this::getServiceStatusInternal);
246    return response != null
247        ? response
248        : buildUnhealthyStatus("Pipeline service returned no response");
249  }
```

### openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/PipelineServiceClientFactory.java

- 종류: 팩토리
- 역할: 설정의 `className` 으로 클라이언트를 만들고 `MeteredPipelineServiceClient` 로 감싸 캐시한다. `enabled=false` 이면 null 을 반환한다.
- 이슈 관계: **전제.** 모든 클라이언트가 이 래퍼를 거치므로 래퍼의 null 처리가 전체에 영향을 준다 (`PipelineServiceClientFactory.java:90-96`).

### openmetadata-service/src/main/java/org/openmetadata/service/resources/services/ingestionpipelines/IngestionPipelineResource.java

- 종류: REST 리소스
- 역할: `getRESTStatus` (998-1021행)가 `/status` 를 처리한다. 클라이언트가 null 이면 DISABLED 응답을, 아니면 `getServiceStatus()` 결과를 돌려준다.
- 이슈 관계: **쓰는 쪽.** `status.getCode()` 를 읽으므로 status 가 null 이면 여기서도 NPE 이다. 비관리자는 code != 200 일 때 reason 이 가려진다.

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/SystemRepository.java

- 종류: 저장소
- 역할: `getPipelineServiceClientValidation` (2090-2122행)이 `getServiceStatus()` 결과의 `getCode() == 200` 으로 시스템 검증 단계를 통과 처리한다. `NoopClient` 이면 code 500 이라 실패 항목으로 나온다.
- 이슈 관계: **쓰는 쪽.** 예외는 catch 로 잡혀 메시지로 변환된다.

### openmetadata-service/src/main/java/org/openmetadata/service/resources/apps/AppMarketPlaceMapper.java, openmetadata-service/src/main/java/org/openmetadata/service/resources/automations/WorkflowResource.java

- 종류: 매퍼, REST 리소스
- 역할: `AppMarketPlaceMapper.java:85-92` 는 외부 앱 등록 시 `validateAppRegistration` 결과의 `getCode()` 를 읽는다. `WorkflowResource.java:413` 은 `runAutomationsWorkflow` 결과를 그대로 반환한다.
- 이슈 관계: **쓰는 쪽.** `NoopClient` 가 null 을 주면 `MeteredPipelineServiceClient` 에서 먼저 NPE 가 나므로, 래퍼를 고치면 이 두 곳도 null 을 받게 되어 함께 영향을 받는다.

## 추가로 확인할 점

- 현재 `main` 에서 `NoopClient` 상태 조회를 실제로 실행해 NPE 가 없고 code 500 응답이 나오는지는 실행하지 않았다. 코드 읽기로만 판단했다.
- 이슈에 적힌 스택 시점의 `PipelineServiceClient.getServiceStatus()` 에 null 방어가 없었는지(추정)는 git 기록으로 확인하지 않았다.
- `NoopClient` 의 `platform` 값이 어디서 설정되는지 확인하지 않았다 (`setPlatform` 호출 위치).
- 기대 결과를 "code 200 정상 응답" 으로 볼지, "예외만 없으면 됨" 으로 볼지는 이슈에서 명확하지 않다. 기대 결과가 정상 응답이면 `NoopClient.getServiceStatusInternal` 이 200(또는 disabled 계열) 응답을 만들어야 한다.
- 관련 테스트(`MeteredPipelineServiceClientTest`)에는 null 결과 케이스가 없다. `IngestionPipelineResourceStatusTest` 는 client null 케이스를 다룬다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/MeteredPipelineServiceClient.java: 메트릭 데코레이터, `respondWithMetering` 에서 NPE
- openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/noop/NoopClient.java: null 을 반환하는 클라이언트
- openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline/PipelineServiceClient.java: 상태 조회 재시도와 null 방어
- openmetadata-spec/src/main/java/org/openmetadata/sdk/PipelineServiceClientInterface.java: 클라이언트 계약 인터페이스
- openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/PipelineServiceClientFactory.java: 클라이언트 생성과 래핑
- openmetadata-service/src/main/java/org/openmetadata/service/resources/services/ingestionpipelines/IngestionPipelineResource.java: `/status` 엔드포인트
- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/SystemRepository.java: 시스템 검증에서 상태 조회
- openmetadata-service/src/main/java/org/openmetadata/service/resources/apps/AppMarketPlaceMapper.java: 앱 등록 검증 호출
- openmetadata-service/src/main/java/org/openmetadata/service/resources/automations/WorkflowResource.java: 자동화 워크플로 실행 호출
- openmetadata-service/src/test/java/org/openmetadata/service/clients/pipeline/MeteredPipelineServiceClientTest.java: 래퍼 테스트
- openmetadata-service/src/test/java/org/openmetadata/service/resources/services/ingestionpipelines/IngestionPipelineResourceStatusTest.java: `/status` 테스트
