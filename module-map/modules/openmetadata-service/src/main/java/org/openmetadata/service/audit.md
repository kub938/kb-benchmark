# openmetadata-service/src/main/java/org/openmetadata/service/audit

(설명 없음)

## AuditLogConsumer.java
- 이 파일을 씀 (1): service:events/scheduled/ EventSubscriptionScheduler.java
- 이 파일이 씀 (6): service:/ Entity.java; service:audit/ AuditLogRepository.java; service:jdbi3/ CollectionDAO.java; service:util/ DIContainer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## AuditLogEntry.java
- 이 파일을 씀 (2): service:audit/ AuditLogRepository.java; service:resources/audit/ AuditLogResource.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## AuditLogRecord.java
- 이 파일을 씀 (3): service:audit/ AuditLogRecordMapper.java, AuditLogRepository.java; service:jdbi3/ CollectionDAO.java

## AuditLogRecordMapper.java
- 이 파일을 씀 (1): service:jdbi3/ CollectionDAO.java
- 이 파일이 씀 (1): service:audit/ AuditLogRecord.java

## AuditLogRepository.java
- 이 파일을 씀 (10): service:/ Entity.java, OpenMetadataApplication.java; service:audit/ AuditLogConsumer.java; service:csv/ CsvImportExportJobHandler.java; service:resources/audit/ AuditLogResource.java; service:security/ AuthenticationCodeFlowHandler.java; service:security/auth/ BasicAuthServletHandler.java, BasicAuthenticator.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:audit/ AuditLogEntry.java, AuditLogRecord.java; service:events/ AuditLogger.java; service:formatter/field/ DefaultFieldFormatter.java; service:jdbi3/ CollectionDAO.java; service:resources/databases/ DatasourceConfig.java; service:util/ AsyncService.java, FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (5): schema:type/ changeEvent.json, changeEventType.json, entityHistory.json, entityReference.json, include.json
