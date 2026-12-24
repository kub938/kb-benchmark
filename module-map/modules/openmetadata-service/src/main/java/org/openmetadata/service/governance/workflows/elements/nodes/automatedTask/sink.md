# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/automatedTask/sink

워크플로 싱크 노드의 프레임워크. SinkTaskDelegate 가 단건과 배치로 실행하고 SinkProvider 와 SinkProviderRegistry 가 대상 시스템 구현체를 등록하고 결과를 SinkResult 로 돌려준다.

## SinkContext.java
- 이 파일을 씀 (3): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkProvider.java, SinkTaskDelegate.java; service:governance/workflows/elements/nodes/automatedTask/sink/providers/ WebhookSinkProvider.java

## SinkProvider.java
- 이 파일을 씀 (3): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkProviderRegistry.java, SinkTaskDelegate.java; service:governance/workflows/elements/nodes/automatedTask/sink/providers/ WebhookSinkProvider.java
- 이 파일이 씀 (3): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkContext.java, SinkResult.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## SinkProviderRegistry.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java
- 이 파일이 씀 (1): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkProvider.java

## SinkResult.java
- 이 파일을 씀 (3): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkProvider.java, SinkTaskDelegate.java; service:governance/workflows/elements/nodes/automatedTask/sink/providers/ WebhookSinkProvider.java

## SinkTaskDelegate.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ SinkTask.java
- 이 파일이 씀 (12): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkContext.java, SinkProvider.java, SinkProviderRegistry.java, SinkResult.java; service:resources/feeds/ MessageParser.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ include.json
