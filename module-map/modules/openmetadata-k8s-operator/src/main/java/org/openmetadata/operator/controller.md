# openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/controller

OMJob 과 CronOMJob 커스텀 리소스를 reconcile 하는 컨트롤러. OMJobReconciler 는 Pending, Running, 종료 단계를 처리하고 CronOMJobReconciler 는 일정에 따라 OMJob 을 만든다.

## CronOMJobReconciler.java
- 이 파일을 씀 (1): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/ OMJobOperatorApplication.java
- 이 파일이 씀 (7): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config/ OperatorConfig.java; openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model/ CronOMJobResource.java, CronOMJobSpec.java, CronOMJobStatus.java, OMJobResource.java, OMJobSpec.java; openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/util/ KubernetesNameBuilder.java

## OMJobReconciler.java
- 이 파일을 씀 (1): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/ OMJobOperatorApplication.java
- 이 파일이 씀 (6): openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/config/ OperatorConfig.java; openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/model/ OMJobPhase.java, OMJobResource.java, OMJobStatus.java; openmetadata-k8s-operator/src/main/java/org/openmetadata/operator/service/ EventPublisher.java, PodManager.java
