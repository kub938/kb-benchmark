# 영역: audit

Audit logs.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:audit
감사 로그 기록과 조회. AuditLogConsumer 가 change_event 를 audit_log 로 옮기고, AuditLogRepository 가 로그를 쓰고 검색, 내보내기하며, AppAuditProjection 이 앱 변경을 정리한다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AuditLogRepository.java); 새 이름: addFieldValue, AuditLogFilter, PageRequest, listSkillEvents, searchSkillEvents, searchWords, matchesProjectedText, ProjectedPage, add, isComplete, result, readPage 외 5개
- 이어진 모듈: schema:type, service:jdbi3, service:, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, DataContractRepository 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡고 DataContractInheritedResultsCleanup 이 상속된 계약 결과를 정리한다.
- 이 영역의 파일 1개 (폴더 전체 224개): AuditReportRepository.java
- 이어진 모듈: service:resources/ai, service:, service:util, schema:entity/ai

## service:resources/audit
AuditLogResource 가 감사 로그 목록 조회와 내보내기 작업을 제공한다. 내보내기 작업 상태 확인, 결과 다운로드 스트리밍, 접근 권한 검사를 맡는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AuditLogResource.java); 새 이름: readsUserEmails, authorizeChangeSetOperations, holdsAuditLogPermission
- 이어진 모듈: service:csv, service:security, service:security/policyevaluator, schema:type
