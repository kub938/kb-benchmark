# openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service

오퍼레이터 서비스. PodManager 가 메인 파드와 종료 핸들러 파드를 만들고 관리하고, EventPublisher 가 K8s 이벤트를, HealthCheckService 가 헬스와 메트릭 엔드포인트를 맡는다.

## EventPublisher.java
- 이 파일을 씀 (1): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller/ OMJobReconciler.java
- 이 파일이 씀 (1): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model/ OMJobResource.java

## HealthCheckService.java
- 이 파일을 씀 (1): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/ OMJobOperatorApplication.java

## PodManager.java
- 이 파일을 씀 (1): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller/ OMJobReconciler.java
- 이 파일이 씀 (6): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model/ OMJobResource.java, OMJobSpec.java, OMJobStatus.java; openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util/ EnvVarUtils.java, KubernetesNameBuilder.java, LabelBuilder.java
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json
