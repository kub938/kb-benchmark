# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/automatedTask/sink

워크플로 싱크 노드의 외부 전송. SinkTaskDelegate 가 SinkProvider 로 엔티티를 쓰고 SinkProviderRegistry 가 제공자를 관리하며 SinkResultSummary 가 결과를 요약하고 SubBatchPrefetcher 가 미리 읽는다.

## SinkContext.java
- 이 파일을 씀 (3): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkProvider.java, SinkTaskDelegate.java; service:governance/workflows/elements/nodes/automatedTask/sink/providers/ WebhookSinkProvider.java

## SinkProvider.java
- 이 파일을 씀 (3): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkProviderRegistry.java, SinkTaskDelegate.java; service:governance/workflows/elements/nodes/automatedTask/sink/providers/ WebhookSinkProvider.java
- 이 파일이 씀 (3): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkContext.java, SinkResult.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java

## SinkProviderRegistry.java
- 이 파일을 씀 (2): service:governance/workflows/ SinkEntityTypeRule.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java
- 이 파일이 씀 (1): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkProvider.java

## SinkResult.java
- 이 파일을 씀 (6): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkProvider.java, SinkResultSummary.java, SinkResultTotals.java, SinkTaskDelegate.java, SubBatchPrefetcher.java; service:governance/workflows/elements/nodes/automatedTask/sink/providers/ WebhookSinkProvider.java

## SinkResultSummary.java
- 이 파일을 씀 (2): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkResultTotals.java, SinkTaskDelegate.java
- 이 파일이 씀 (2): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkResult.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## SinkResultTotals.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java
- 이 파일이 씀 (2): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkResult.java, SinkResultSummary.java

## SinkTaskDelegate.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/ SinkTask.java
- 이 파일이 씀 (17): service:/ Entity.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowStopRequests.java, WorkflowVariableHandler.java; service:governance/workflows/elements/nodes/automatedTask/sink/ SinkContext.java, SinkProvider.java, SinkProviderRegistry.java, SinkResult.java, SinkResultSummary.java, SinkResultTotals.java, SubBatchPrefetcher.java; service:resources/feeds/ MessageParser.java; service:secrets/ WorkflowSinkSecrets.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ include.json

## SubBatchPrefetcher.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkTaskDelegate.java
- 이 파일이 씀 (2): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkResult.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
