# openmetadata-service/src/main/java/org/openmetadata/service/audit

감사 로그. AuditLogConsumer 가 change_event 를 audit_log 로 옮기고 AuditLogRepository 가 기록과 조회, 내보내기를 맡으며 AuditFieldValues 가 변경 필드 값을 표시한다.

## AuditFieldValues.java
- 이 파일을 씀 (1): service:audit/ AuditLogRepository.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## AuditLogConsumer.java
- 이 파일을 씀 (1): service:events/consumer/schedule/ AuditLogSchedule.java
- 이 파일이 씀 (8): service:/ Entity.java; service:audit/ AuditLogRepository.java; service:events/consumer/schedule/ AuditLogSchedule.java; service:jdbi3/ AccessControlDAOs.java, CollectionDAO.java; service:util/ DIContainer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## AuditLogEntry.java
- 이 파일을 씀 (2): service:audit/ AuditLogRepository.java; service:resources/audit/ AuditLogResource.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## AuditLogRecord.java
- 이 파일을 씀 (3): service:audit/ AuditLogRecordMapper.java, AuditLogRepository.java; service:jdbi3/ ActivityAuditDAOs.java

## AuditLogRecordMapper.java
- 이 파일을 씀 (1): service:jdbi3/ ActivityAuditDAOs.java
- 이 파일이 씀 (1): service:audit/ AuditLogRecord.java

## AuditLogRepository.java
- 이 파일을 씀 (10): service:/ Entity.java, OpenMetadataApplication.java; service:audit/ AuditLogConsumer.java; service:csv/ CsvImportExportJobHandler.java; service:resources/audit/ AuditLogResource.java; service:security/ AuthenticationCodeFlowHandler.java; service:security/auth/ BasicAuthServletHandler.java, BasicAuthenticator.java, LdapAuthServletHandler.java, SamlAuthServletHandler.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:audit/ AuditFieldValues.java, AuditLogEntry.java, AuditLogRecord.java; service:events/ AuditLogger.java; service:jdbi3/ CollectionDAO.java, ActivityAuditDAOs.java; service:resources/databases/ DatasourceConfig.java; service:util/ AsyncService.java, FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (5): schema:type/ changeEvent.json, changeEventType.json, entityHistory.json, entityReference.json, include.json
