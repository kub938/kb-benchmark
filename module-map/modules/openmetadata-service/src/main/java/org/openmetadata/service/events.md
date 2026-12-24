# openmetadata-service/src/main/java/org/openmetadata/service/events

엔티티 변경 요청을 ChangeEvent 로 만들고 감사 로그를 남기는 이벤트 필터. EventFilter, ChangeEventHandler, AuditEventHandler, 감사 제외와 포함 필터가 있다.

## AuditEventHandler.java
- 이 파일이 씀 (2): service:/ OpenMetadataApplicationConfig.java; service:events/ EventHandler.java

## AuditExcludeFilterFactory.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java

## AuditLogger.java
- 이 파일을 씀 (1): service:audit/ AuditLogRepository.java

## AuditOnlyFilterFactory.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java

## ChangeEventHandler.java
- 이 파일을 씀 (3): openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:jdbi3/ ColumnRepository.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (6): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:events/ EventHandler.java; service:formatter/util/ FormatterUtil.java; service:util/ WebsocketNotificationHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, changeEventType.json

## EventFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ OpenMetadataApplicationConfig.java; service:events/ EventHandler.java; service:security/ JwtFilter.java; service:util/ ParallelStreamUtil.java

## EventHandler.java
- 이 파일을 씀 (3): service:events/ AuditEventHandler.java, ChangeEventHandler.java, EventFilter.java
- 이 파일이 씀 (1): service:/ OpenMetadataApplicationConfig.java

## EventPublisherConfiguration.java
