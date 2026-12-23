# 영역: audit

Audit logs.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:audit
변경 이벤트를 audit_log 테이블에 기록하고 조회하는 감사 로그. AuditLogConsumer 가 change_event 를 읽어 저장하고 AuditLogRepository 가 조회와 내보내기를 맡는다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AuditLogConsumer.java, AuditLogRepository.java); 새 이름: lookupIsBot, resolveMissingFqn, isAuthEvent, appendEq
- 이어진 모듈: schema:type, service:jdbi3, service:, service:security/auth

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 1개 (폴더 전체 175개): AuditReportRepository.java
- 이어진 모듈: service:resources/ai, service:, service:util, schema:entity/ai

## service:resources/audit
AuditLogResource 가 감사 로그 목록 조회와 내보내기 작업을 제공한다. 내보내기 작업 상태 확인, 결과 다운로드 스트리밍, 접근 권한 검사를 맡는다.
- 파일 1개
- 이어진 모듈: service:csv, service:security/policyevaluator, service:, service:audit
