# 영역: openmetadata-service

서버의 엔티티 Repository 와 REST 리소스, 알림 메시지 포매터, 수신자 결정, 템플릿 처리를 담은 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, DataContractRepository 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡고 DataContractInheritedResultsCleanup 이 상속된 계약 결과를 정리한다.
- 이 영역의 파일 3개 (폴더 전체 224개): IntakeFormRepository.java, ReportRepository.java, SessionRepository.java
- 이어진 모듈: service:util, service:, service:security/session, schema:type

## service:resources
REST 리소스의 공통 기반. CollectionRegistry 가 리소스를 등록하고, EntityResource 가 목록·조회·버전·PUT 처리를 맡으며 EntityTimeSeriesResource 와 ChangeSummaryResource 가 시계열과 변경 요약을 다룬다.
- 이 영역의 파일 1개 (폴더 전체 6개): ChangeSummaryResource.java
- 이어진 모듈: service:security/policyevaluator, schema:type, service:, service:jdbi3

## service:resources/reports
ReportResource 가 Report 엔티티 REST API 를 제공한다. 보고서의 목록·조회·생성·수정과 투표(updateVote), 보고서에 항목 추가를 처리한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:resources, schema:type, common/src/main/java/org/openmetadata/common/utils
