# openmetadata-service/src/main/java/org/openmetadata/service/events

REST 응답 필터와 변경 이벤트 처리. EventFilter 가 ChangeEventHandler, AuditEventHandler 를 등록하고 ChangeEvents 가 응답에서 ChangeEvent 를 만들며 AuditLogger 가 로그를 남긴다.

## AuditEventHandler.java
- 이 파일이 씀 (2): service:/ OpenMetadataApplicationConfig.java; service:events/ EventHandler.java

## AuditExcludeFilterFactory.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java

## AuditLogger.java
- 이 파일을 씀 (1): service:audit/ AuditLogRepository.java

## AuditOnlyFilterFactory.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java

## ChangeEventHandler.java
- 이 파일을 씀 (4): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:jdbi3/ ColumnRepository.java, EntityPatchBatch.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (7): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:events/ ChangeEvents.java, EventHandler.java; service:util/ WebsocketNotificationHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, changeEventType.json

## ChangeEvents.java
- 이 파일을 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpChangeEventUtil.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:alerting/matching/ AlertsRuleEvaluator.java; service:events/ ChangeEventHandler.java; service:jdbi3/ DataContractRepository.java, EntityRepository.java; service:tasks/ TaskWorkflowHandler.java; service:util/ EntityFieldUtils.java
- 이 파일이 씀 (8): service:/ Entity.java; service:jdbi3/ TestCaseRepository.java; service:secrets/masker/ McpServerMasker.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, EntityTimeSeriesInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (14): schema:entity/ai/ mcpServer.json; schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/ dataContractResult.json; schema:entity/feed/ conversation.json, conversationReply.json; schema:tests/ basic.json, testCase.json; schema:type/ changeEvent.json, changeEventType.json, contractExecutionStatus.json, entityHistory.json, entityReference.json, include.json

## EventFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ OpenMetadataApplicationConfig.java; service:events/ EventHandler.java; service:security/ JwtFilter.java; service:util/ ParallelStreamUtil.java

## EventHandler.java
- 이 파일을 씀 (3): service:events/ AuditEventHandler.java, ChangeEventHandler.java, EventFilter.java
- 이 파일이 씀 (1): service:/ OpenMetadataApplicationConfig.java
