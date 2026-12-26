# 영역: k8s

The Kubernetes operator and the k8s pipeline client.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator
OMJob 쿠버네티스 오퍼레이터의 시작점 OMJobOperatorApplication. main 이 오퍼레이터를 띄우고 checkK8sApi 로 쿠버네티스 API 연결을 확인한다.
- 파일 1개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config
OMJob 오퍼레이터 설정 OperatorConfig. 네임스페이스, 로그 수준, 조정 스레드 수, 헬스체크와 메트릭 포트, 폴링 주기를 환경 변수에서 읽는다.
- 파일 1개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller
OMJob 과 CronOMJob 커스텀 리소스를 조정하는 OMJobReconciler, CronOMJobReconciler. 단계별(Pending, Running, 종료 핸들러, 종료) 처리와 예약 OMJob 생성을 맡는다.
- 파일 2개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model
OMJob, CronOMJob 커스텀 리소스의 모델. OMJobSpec 이 파드 스펙과 volumes, volumeMounts 를 담고 OMJobStatus, OMJobPhase 단계 전이와 CronOMJobSpec 의 스케줄, 이력 제한을 정의한다.
- 파일 9개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service
오퍼레이터 서비스. PodManager 가 메인 파드와 종료 핸들러 파드를 만들고, 기록된 파드 이름으로 찾아 지운다. EventPublisher 가 이벤트를 남기고 HealthCheckService 가 헬스와 메트릭 HTTP 를 제공한다.
- 파일 3개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, common/src/main/java/org/openmetadata/common/utils

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util
오퍼레이터 유틸. 환경 변수 정제(EnvVarUtils), 길이 제한 이름 생성(KubernetesNameBuilder), buildPodLabels 등 라벨과 셀렉터 생성(LabelBuilder), 해시(HashUtils)를 맡는다.
- 파일 4개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model, common/src/main/java/org/openmetadata/common/utils, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller

## service:clients/pipeline/k8s
Kubernetes 에서 수집 파이프라인을 Job, CronJob, OMJob 으로 배포하고 실행하는 K8sPipelineClient. 설정 파싱, 로그 조회, 리소스 모델도 있다.
- 파일 7개
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils
