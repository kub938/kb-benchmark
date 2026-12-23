# 영역: openmetadata-service

서버의 엔티티 Repository 와 REST 리소스, 알림 메시지 포매터, 수신자 결정, 템플릿 처리를 담은 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 3개 (폴더 전체 187개): IntakeFormRepository.java, ReportRepository.java, SessionRepository.java
- 이어진 모듈: service:util, service:, service:security/session, schema:type

## service:resources
REST 리소스의 공통 기반. CollectionRegistry 가 리소스를 등록하고, EntityResource 가 목록·조회·버전 처리를 맡으며 ChangeSummaryResource 가 변경 요약을 조회한다.
- 이 영역의 파일 1개 (폴더 전체 5개): ChangeSummaryResource.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ChangeSummaryResource.java, CollectionRegistry.java, EntityResource.java); 새 이름: addCollectionDescriptor, addFollowerInternal, deleteFollowerInternal, updateVoteInternal, authorizeView, authorizeFollowerMutation, addPermissions, isPermissionsRequested, CursorPage, listCursorPaged, authorizeDomainChange, resolveDomainsById 외 11개
- 이어진 모듈: service:security/policyevaluator, schema:type, service:, service:jdbi3

## service:resources/reports
ReportResource 가 Report 엔티티 REST API 를 제공한다. 보고서의 목록·조회·생성·수정과 투표(updateVote), 보고서에 항목 추가를 처리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ReportResource.java); 새 이름: createReport, createOrUpdateReport; 없어진 이름: create, createOrUpdate
- 이어진 모듈: service:jdbi3, service:resources, schema:type, common/src/main/java/org/openmetadata/common/utils
