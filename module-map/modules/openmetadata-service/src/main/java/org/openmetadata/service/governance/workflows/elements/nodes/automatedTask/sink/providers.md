# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/nodes/automatedTask/sink/providers

WebhookSinkProvider 가 엔티티 데이터를 HTTP 웹훅으로 보낸다. 재시도, 인증, 쿼리 파라미터 처리를 한다.

## WebhookSinkProvider.java
- 이 파일이 씀 (6): service:governance/workflows/elements/nodes/automatedTask/sink/ SinkContext.java, SinkProvider.java, SinkResult.java; service:util/http/ OutboundHttpClients.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:governance/workflows/elements/nodes/automatedTask/sinkConfig/ webhookSinkConfig.json
