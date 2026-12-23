# 영역: certification

Certification of assets.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:governance/workflows/elements/nodes/automatedTask
자동 실행 워크플로 노드. 엔티티 속성과 인증, 용어 상태 설정, 롤백, 변경 내용 확인, 완전성 계산, 인식기 피드백 적용, SinkTask 의 서비스 태스크를 만든다.
- 이 영역의 파일 1개 (폴더 전체 10개): SetEntityCertificationTask.java
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows/elements, service:governance/workflows, service:governance/workflows/elements/nodes/automatedTask/impl

## service:governance/workflows/elements/nodes/automatedTask/impl
자동 실행 노드의 Flowable 구현체. SetEntityAttributeImpl, RollbackEntityImpl, DataCompletenessImpl, CheckEntityAttributesImpl 등이 execute 에서 실제 작업을 한다.
- 이 영역의 파일 1개 (폴더 전체 9개): SetEntityCertificationImpl.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CheckEntityAttributesImpl.java, RollbackEntityImpl.java); 새 이름: enrichTransientCounts, createContext, relatedEntityLink, updatedBy, earlierVersions, parsedVersion, isApprovedBaseline, recordsApprovalTransition, setsApprovedStatus, wasUpdatedByReviewer, matchesUser, isTeam 외 10개; 없어진 이름: getPreviousApprovedVersion, getRollbackStatus, restoreToPreviousVersion
- 이어진 모듈: service:governance/workflows, schema:type, service:, service:governance/workflows/elements/nodes/automatedTask
