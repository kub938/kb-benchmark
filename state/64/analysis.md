## 문제

`useOMJobOperator: true` 로 OMJob 을 쓰고 비공개 레지스트리의 `ingestionImage` 와 `imagePullSecrets` 를 설정하면, `-main` Pod 는 이미지를 받아 실행되지만 `-exit` (종료 처리) Pod 는 `ImagePullBackOff` 에 머문다. 기대 동작은 종료 처리 Pod 에도 메인 Pod 와 같은 `imagePullSecrets` 가 들어가는 것이다. 수집 파이프라인(일반·예약)과 애플리케이션 실행 모두 같아야 하고, 설정하지 않았으면 지금처럼 비어 있어야 한다.

## 문제 원인

원인은 서로 독립인 두 곳이며, 둘 다 `K8sPipelineClient` 가 OMJob 의 `exitHandlerSpec` 을 만드는 코드에서 `.imagePullSecrets(...)` 호출이 빠진 것이다.

1. 수집 파이프라인: `buildIngestionOMJobSpec` 이 `mainPodSpec` 에는 `.imagePullSecrets(...)` 를 넣지만(`K8sPipelineClient.java:1586-1587`) `exitHandlerSpec` 빌더(`K8sPipelineClient.java:1606-1624`)에는 없다. 이 메서드는 일반 OMJob(`:1730`)과 CronOMJob(`:1435`) 모두에서 쓰이므로 둘 다 영향을 받는다.
2. 애플리케이션: `buildApplicationOMJob` 도 `mainPodSpec` 에는 넣지만(`:1956-1957`) `exitHandlerSpec`(`:1974-1991`)에는 없다.

그 뒤의 경로는 값이 있으면 그대로 전달한다. 직렬화(`K8sJobUtils.java:148-150`)는 값이 null 이거나 비어 있을 때만 생략하고, 오퍼레이터 `PodManager.buildPod` 는 `podSpec.getImagePullSecrets()` 를 그대로 Pod 에 넣고(`PodManager.java:391`), `CronOMJobReconciler.deepCopyPodSpec` 도 복사한다(`:273-276`). 즉 오퍼레이터는 정상이고, 클라이언트가 값을 안 넣어서 exit Pod 에서 비는 것이다. (`CronOMJobReconciler`, `PodManager` 는 코드를 읽어 확인함)

## 결과

비공개 레지스트리 이미지가 노드에 캐시되어 있지 않으면 exit Pod 가 이미지를 받지 못해 `ImagePullBackOff` 가 된다. 종료 처리가 끝나지 않으므로 OMJob 이 종료 단계로 가지 못하고 계속 쌓이며, 파이프라인 상태 갱신도 이루어지지 않는다(추정).

## 모듈 관계

- K8sPipelineClient.buildIngestionOMJobSpec → K8sPipelineClientConfig.getImagePullSecrets: 설정값(`imagePullSecrets` 쉼표 문자열을 파싱한 목록)을 읽음 [이슈 지점]
- K8sPipelineClient.buildApplicationOMJob → K8sPipelineClientConfig.getImagePullSecrets: 같은 값을 읽음 [이슈 지점]
- K8sPipelineClient.buildOMJob / buildCronOMJob → K8sPipelineClient.buildIngestionOMJobSpec: 일반 OMJob 과 CronOMJob 이 모두 호출
- K8sPipelineClient → OMJob.OMJobPodSpec: `mainPodSpec`, `exitHandlerSpec` 생성 (`imagePullSecrets` 필드 있음)
- K8sPipelineClient → K8sJobUtils: OMJob 을 Kubernetes 사용자 리소스(맵)로 직렬화, `imagePullSecrets` 는 비어 있지 않을 때만 포함
- K8s API → CronOMJobReconciler.deepCopyPodSpec: 예약 실행 때 OMJob 으로 복사하며 `imagePullSecrets` 도 복사
- OMJobReconciler → PodManager: 단계별로 메인 Pod, exit Pod 생성 요청
- PodManager.buildPod → Pod: `podSpec.getImagePullSecrets()` 를 그대로 Pod spec 에 넣음
- omjob-crd.yaml / cronomjob-crd.yaml → OMJob 리소스: 두 pod spec 모두 `imagePullSecrets` 스키마 있음

## 동작 흐름

1. 사용자가 `useOMJobOperator: true`, `ingestionImage`, `imagePullSecrets: "my-secret"` 을 설정한다. `K8sPipelineClientConfig` 가 `V1LocalObjectReference` 목록으로 파싱한다 (`K8sPipelineClientConfig.java:137-138`, `:266-275`).
2. 수집 파이프라인을 실행하면 `buildIngestionOMJobSpec` 이 호출된다.
3. `mainPodSpec` 에는 `imagePullSecrets` 가 들어간다.
4. `exitHandlerSpec` 에는 `imagePullSecrets` 가 들어가지 않는다. [증상 발생]
5. OMJob 이 클러스터에 생성되고 오퍼레이터가 `PodManager` 로 메인 Pod 를 만든다. 비밀이 있어 이미지를 받고 실행된다.
6. 메인이 끝나면 오퍼레이터가 exit Pod 를 만든다(`PodManager.java:150-165`). spec 의 `imagePullSecrets` 가 null 이라 Pod 에 비밀이 없다.
7. 노드에 이미지가 없으면 비공개 레지스트리 인증 없이 pull → `ImagePullBackOff`. OMJob 이 끝나지 않는다. [증상 발생]
8. 애플리케이션 실행(`buildApplicationOMJob`)도 같은 방식으로 exit Pod 가 비밀 없이 만들어진다.

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/k8s/K8sPipelineClient.java

- 종류: 서비스(파이프라인 클라이언트)
- 역할: 수집 파이프라인과 앱을 Job, CronJob, OMJob, CronOMJob 으로 배포·실행한다.
- 입력: `IngestionPipeline`/`App`, runId, `K8sPipelineClientConfig` 설정.
- 동작: `buildIngestionOMJobSpec`(`:1566`)과 `buildApplicationOMJob`(`:1945`)가 `OMJobPodSpec` 두 개(main, exit handler)를 만들어 `OMJobSpec` 에 넣는다. 일반 Job/CronJob 의 V1PodSpec(`:1485-1488`, `:1676-1679`, `:1875`, `:1922`)은 이미 `imagePullSecrets` 를 넣는다.
- 출력: `OMJob`, `CronOMJob` 객체.
- 이슈 관계: **고칠 곳.** 두 `exitHandlerSpec` 에 `imagePullSecrets` 가 없다.

```java
1606    OMJob.OMJobPodSpec exitHandlerSpec =
1607        OMJob.OMJobPodSpec.builder()
1608            .image(k8sConfig.getIngestionImage())
1609            .imagePullPolicy(k8sConfig.getImagePullPolicy())
1610            .command(List.of(PYTHON_MAIN_PY, EXIT_HANDLER_PY))   // imagePullSecrets 없음 ← 문제
1611            .env(exitEnv)
...
1586            .imagePullSecrets(
1587                k8sConfig.getImagePullSecrets().isEmpty() ? null : k8sConfig.getImagePullSecrets())  // main 에는 있음
```

`buildApplicationOMJob` 의 `exitHandlerSpec`(`:1974-1978`)도 `.imagePullPolicy(...)` 다음 바로 `.command(...)` 로 넘어가 같다.

### openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/k8s/OMJob.java

- 종류: 모델(Lombok `@Builder`)
- 역할: OMJob/CronOMJob 커스텀 리소스의 Java 모델.
- 동작: `OMJobPodSpec` 에 `List<V1LocalObjectReference> imagePullSecrets` 필드가 있다(`OMJob.java:65`). 모델 변경은 필요 없다.
- 이슈 관계: 전제가 되는 곳(이미 지원함).

### openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/k8s/K8sPipelineClientConfig.java

- 종류: 설정
- 역할: `imagePullSecrets` 쉼표 문자열을 `List<V1LocalObjectReference>` 로 파싱한다. 비어 있으면 빈 리스트(`:266-269`)이므로 `isEmpty() ? null` 패턴이 "설정 안 했으면 비어 있음" 을 보장한다.
- 이슈 관계: 전제가 되는 곳.

### openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/k8s/K8sJobUtils.java

- 종류: 유틸
- 역할: OMJob pod spec 을 맵으로 직렬화한다.
- 동작: `imagePullSecrets` 가 null 이 아니고 비어 있지 않을 때만 포함한다(`:148-150`).

```java
148    if (podSpec.getImagePullSecrets() != null && !podSpec.getImagePullSecrets().isEmpty()) {
149      podSpecMap.put("imagePullSecrets", podSpec.getImagePullSecrets());
150    }
```

- 이슈 관계: 값이 들어오면 그대로 전달하므로 수정 불필요. 설정이 없을 때 출력이 달라지지 않는 이유이기도 하다.

### openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service/PodManager.java

- 종류: 오퍼레이터 서비스
- 역할: 메인 Pod 와 exit Pod 를 만든다.
- 동작: exit Pod 는 `getExitHandlerSpec()`(`:150`)으로 `buildPod`(`:372`)를 호출하고, `.withImagePullSecrets(podSpec.getImagePullSecrets())`(`:391`)로 spec 의 값을 그대로 쓴다.
- 이슈 관계: 쓰는 쪽. 코드는 정상이고 입력이 비어 있어 증상이 생긴다.

### openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller/CronOMJobReconciler.java

- 종류: 컨트롤러
- 역할: CronOMJob 일정이 되면 OMJob 을 만든다.
- 동작: `deepCopyOMJobSpec` 이 main 과 exit spec 을 모두 `deepCopyPodSpec` 으로 복사하고, `imagePullSecrets` 도 복사한다(`:258-259`, `:273-276`).
- 이슈 관계: 쓰는 쪽. 수정 불필요.

### openmetadata-k8s-operator/src/main/resources/crds/omjob-crd.yaml (cronomjob-crd.yaml)

- 종류: CRD 스키마
- 역할: `mainPodSpec` 과 `exitHandlerSpec` 모두에 `imagePullSecrets` 가 정의돼 있다(`omjob-crd.yaml:30`, `:340`).
- 이슈 관계: 전제. 스키마에 이미 있어 필드가 잘리지 않는다.

## 추가로 확인할 점

- 실제 클러스터에서 exit Pod 의 `ImagePullBackOff` 를 재현해 보지는 않았다. 코드상 경로로만 확인했다.
- `omjob-crd.yaml:340` 이 `exitHandlerSpec` 쪽 정의인지는 줄 번호와 파일 구조로 판단한 것이다(추정).
- exit Pod 가 메인과 다른 `imagePullSecrets` 를 원하는 경우는 없는 것으로 보인다(설정 키가 하나뿐).
- 기존 테스트(`K8sPipelineClientTest`, `OMJobSerializationTest`)가 exit handler 의 `imagePullSecrets` 를 검증하는지는 확인하지 않았다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/k8s/K8sPipelineClient.java: OMJob 의 main/exit pod spec 생성
- openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/k8s/OMJob.java: `OMJobPodSpec` 모델
- openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/k8s/K8sPipelineClientConfig.java: `imagePullSecrets` 설정 파싱
- openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/k8s/K8sJobUtils.java: OMJob pod spec 직렬화
- openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service/PodManager.java: exit Pod 생성
- openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller/CronOMJobReconciler.java: 예약 OMJob 복사
- openmetadata-k8s-operator/src/main/resources/crds/omjob-crd.yaml: OMJob CRD 스키마
- openmetadata-service/src/test/java/org/openmetadata/service/clients/pipeline/k8s/K8sPipelineClientTest.java: 클라이언트 테스트
- openmetadata-service/src/test/java/org/openmetadata/service/clients/pipeline/k8s/OMJobSerializationTest.java: OMJob 직렬화 테스트
