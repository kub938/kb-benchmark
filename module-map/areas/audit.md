# 영역: audit

Audit logs.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:audit
감사 로그. AuditLogConsumer 가 change_event 를 audit_log 로 옮기고 AuditLogRepository 가 기록과 조회, 내보내기를 맡으며 AuditFieldValues 가 변경 필드 값을 표시한다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AuditLogConsumer.java); 새 이름: isCaughtUp
- 이어진 모듈: schema:type, service:jdbi3, service:, service:security/auth

## service:jdbi3
jdbi3 저장소 계층. EntityRepository 와 테이블·대시보드·용어집·태그·KPI 등 엔티티별 Repository, CollectionDAO, ListFilter 가 DB 저장과 조회, 필드 채우기를 맡는다.
- 이 영역의 파일 1개 (폴더 전체 201개): AuditReportRepository.java
- 이어진 모듈: service:resources/ai, service:, service:util, schema:entity/ai

## service:resources/audit
AuditLogResource 가 감사 로그 목록 조회와 내보내기 작업을 제공한다. 내보내기 작업 상태 확인, 결과 다운로드 스트리밍, 접근 권한 검사를 맡는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AuditLogResource.java); 이름은 그대로
- 이어진 모듈: service:csv, service:security/policyevaluator, service:, service:audit
