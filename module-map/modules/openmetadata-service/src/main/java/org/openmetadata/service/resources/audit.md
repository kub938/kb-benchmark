# openmetadata-service/src/main/java/org/openmetadata/service/resources/audit

AuditLogResource 가 감사 로그 목록 조회와 내보내기 작업을 제공한다. 내보내기 작업 상태 확인, 결과 다운로드 스트리밍, 접근 권한 검사를 맡는다.

## AuditLogResource.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (24): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:audit/ AuditLogEntry.java, AuditLogRepository.java; service:csv/ CsvAsyncJob.java, CsvAsyncJobArgs.java, CsvAsyncJobManager.java, CsvExportPayload.java, CsvExportSpool.java; service:exception/ EntityNotFoundException.java; service:glossary/ GlossaryTermPropertyVisibility.java; service:ontology/ OntologyChangeSetReadAccess.java; service:resources/ Collection.java; service:security/ AuthorizationException.java, Authorizer.java, DefaultAuthorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java, SubjectContext.java; service:util/ CSVExportResponse.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:entity/data/ ontologyChangeSet.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, include.json, tagLabel.json
- API (1): ui:rest/ auditLogAPI.ts
