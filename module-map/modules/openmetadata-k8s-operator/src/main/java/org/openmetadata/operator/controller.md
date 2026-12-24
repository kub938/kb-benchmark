# openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller

OMJob 과 CronOMJob 커스텀 리소스를 조정하는 OMJobReconciler, CronOMJobReconciler. 단계별(Pending, Running, 종료 핸들러, 종료) 처리와 예약 OMJob 생성을 맡는다.

## CronOMJobReconciler.java
- 이 파일을 씀 (1): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/ OMJobOperatorApplication.java
- 이 파일이 씀 (7): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config/ OperatorConfig.java; openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model/ CronOMJobResource.java, CronOMJobSpec.java, CronOMJobStatus.java, OMJobResource.java, OMJobSpec.java; openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util/ KubernetesNameBuilder.java

## OMJobReconciler.java
- 이 파일을 씀 (1): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/ OMJobOperatorApplication.java
- 이 파일이 씀 (6): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config/ OperatorConfig.java; openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model/ OMJobPhase.java, OMJobResource.java, OMJobStatus.java; openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service/ EventPublisher.java, PodManager.java
