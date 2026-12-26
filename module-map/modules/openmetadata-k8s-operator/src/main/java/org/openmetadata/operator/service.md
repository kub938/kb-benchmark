# openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service

오퍼레이터 서비스. PodManager 가 메인 파드와 종료 핸들러 파드를 만들고, 기록된 파드 이름으로 찾아 지운다. EventPublisher 가 이벤트를 남기고 HealthCheckService 가 헬스와 메트릭 HTTP 를 제공한다.

## EventPublisher.java
- 이 파일을 씀 (1): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller/ OMJobReconciler.java
- 이 파일이 씀 (1): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model/ OMJobResource.java

## HealthCheckService.java
- 이 파일을 씀 (1): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/ OMJobOperatorApplication.java

## PodManager.java
- 설명: OMJob 의 메인 Pod 와 exit handler Pod 를 만든다. buildPod 가 podSpec 의 imagePullSecrets, 서비스 계정, 노드 셀렉터를 그대로 Pod 에 옮기므로, 클라이언트가 채운 OMJobPodSpec 값이 그대로 Pod 에 반영된다.
- 이 파일을 씀 (1): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller/ OMJobReconciler.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model/ OMJobResource.java, OMJobSpec.java, OMJobStatus.java; openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util/ EnvVarUtils.java, KubernetesNameBuilder.java, LabelBuilder.java
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json
