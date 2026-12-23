# 영역: k8s

The Kubernetes operator and the k8s pipeline client.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator
OMJob 쿠버네티스 오퍼레이터의 시작 클래스 OMJobOperatorApplication. main 에서 K8s API 를 확인하고(checkK8sApi) 오퍼레이터를 띄운다.
- 파일 1개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config
OMJob 오퍼레이터 설정 OperatorConfig. 네임스페이스, 로그 레벨, reconcile 스레드 수, 헬스체크와 메트릭 포트, 폴링 주기를 환경변수에서 읽는다.
- 파일 1개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller
OMJob 과 CronOMJob 커스텀 리소스를 reconcile 하는 컨트롤러. OMJobReconciler 는 Pending, Running, 종료 단계를 처리하고 CronOMJobReconciler 는 일정에 따라 OMJob 을 만든다.
- 파일 2개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model
OMJob, CronOMJob 커스텀 리소스의 모델. OMJobSpec, OMJobStatus, OMJobPhase 로 파드 사양과 실행 단계, 상태를 표현한다.
- 파일 9개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service
오퍼레이터 서비스. PodManager 가 메인 파드와 종료 핸들러 파드를 만들고 관리하고, EventPublisher 가 K8s 이벤트를, HealthCheckService 가 헬스와 메트릭 엔드포인트를 맡는다.
- 파일 3개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator

## openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util
오퍼레이터 유틸리티. EnvVarUtils 의 환경변수 정리, KubernetesNameBuilder 의 이름 길이 맞춤, LabelBuilder 의 라벨과 셀렉터, HashUtils 의 해시를 제공한다.
- 파일 4개
- 이어진 모듈: openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller, openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model

## service:clients/pipeline/k8s
(설명 없음)
- 파일 7개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, schema:entity/services/ingestionPipelines, common/src/main/java/org/openmetadata/common/utils, service:clients/pipeline/config
