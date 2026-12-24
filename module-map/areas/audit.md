# 영역: audit

Audit logs.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:audit
변경 이벤트를 audit_log 테이블에 기록하고 조회하는 감사 로그. AuditLogConsumer 가 change_event 를 읽어 저장하고 AuditLogRepository 가 조회와 내보내기를 맡는다.
- 파일 5개
- 이어진 모듈: schema:type, service:, service:jdbi3, service:security/auth

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 1개 (폴더 전체 142개): AuditReportRepository.java
- 이어진 모듈: service:resources/ai, service:, service:util, schema:entity/ai

## service:resources/audit
AuditLogResource 가 감사 로그 목록 조회와 내보내기 작업을 제공한다. 내보내기 작업 상태 확인, 결과 다운로드 스트리밍, 접근 권한 검사를 맡는다.
- 파일 1개
- 이어진 모듈: service:csv, service:security/policyevaluator, service:, service:audit
