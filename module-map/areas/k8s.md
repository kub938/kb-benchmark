# 영역: k8s

The Kubernetes operator and the k8s pipeline client.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator
OMJob 쿠버네티스 오퍼레이터의 시작점 OMJobOperatorApplication. main 이 오퍼레이터를 띄우고 checkK8sApi 로 쿠버네티스 API 연결을 확인한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(OMJobOperatorApplication.java); 새 이름: parseWatchNamespaces, registerReconcilers
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config
OMJob 오퍼레이터 설정 OperatorConfig. 네임스페이스, 로그 수준, 조정 스레드 수, 헬스체크와 메트릭 포트, 폴링 주기를 환경 변수에서 읽는다.
- 파일 1개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller
OMJob 과 CronOMJob 커스텀 리소스를 조정하는 OMJobReconciler, CronOMJobReconciler. 단계별(Pending, Running, 종료 핸들러, 종료) 처리와 예약 OMJob 생성을 맡는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CronOMJobReconciler.java, OMJobReconciler.java); 이름은 그대로
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model
OMJob, CronOMJob 커스텀 리소스의 모델. OMJobSpec 과 OMJobStatus, OMJobPhase 단계 전이, CronOMJobSpec 의 스케줄과 이력 제한을 정의한다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(CronOMJobResourceList.java, CronOMJobStatus.java, OMJobResourceList.java, OMJobSpec.java, OMJobStatus.java); 새 이름: getVolumes, setVolumes, getVolumeMounts, setVolumeMounts; 없어진 이름: getLastSuccessfulTime, setLastSuccessfulTime, getLastTransitionTime, setLastTransitionTime, getObservedGeneration, setObservedGeneration, isCompleted, getDurationSeconds
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service
오퍼레이터 서비스. PodManager 가 메인 파드와 종료 핸들러 파드를 만들고 지우며, EventPublisher 가 이벤트를 남기고 HealthCheckService 가 헬스와 메트릭 HTTP 를 제공한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PodManager.java); 새 이름: findRecordedPod, deleteRecordedPodsMissedByLabels, recordedPodNames, findPodNames, deletePodsByName, deletePod
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, common/src/main/java/org/openmetadata/common/utils

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util
오퍼레이터 유틸. 환경 변수 정제(EnvVarUtils), 길이 제한 이름 생성(KubernetesNameBuilder), 라벨과 셀렉터 생성(LabelBuilder), 해시(HashUtils)를 맡는다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(EnvVarUtils.java, LabelBuilder.java); 새 이름: buildPodLabels; 없어진 이름: validateEnvVars, validateEnvVar
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model, common/src/main/java/org/openmetadata/common/utils, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller

## service:clients/pipeline/k8s
Kubernetes 에서 수집 파이프라인을 Job, CronJob, OMJob 으로 배포하고 실행하는 K8sPipelineClient. 설정 파싱, 로그 조회, 리소스 모델도 있다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(K8sJobUtils.java, K8sPipelineClient.java, K8sPipelineClientConfig.java, OMJob.java); 새 이름: addressesPipelinesByName, apiFailureStatus, isStandingApiError, readPodLogsWithContainerFallback, fetchPodMetadataRaw, nullIfEmpty, buildAutomationLabels, podAnnotations, deleteOMJobsForPipeline, customObjectNames, deleteOMJobIfExists, parsePodList; 없어진 이름: selectLatestPod, selectContainerName, OMJobStatus, createDefault
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils
