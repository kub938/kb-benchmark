# 영역: certification

Certification of assets.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:governance/workflows/elements/nodes/automatedTask
워크플로 자동 작업 노드 정의. SetEntityAttributeTask, CheckEntityAttributesTask, RollbackEntityTask, SinkTask 등이 Flowable 서비스 태스크와 예외 경계 이벤트를 워크플로에 추가한다.
- 이 영역의 파일 1개 (폴더 전체 11개): SetEntityCertificationTask.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CollectMetadataTask.java); 이름은 그대로
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows, service:governance/workflows/elements, service:governance/workflows/elements/nodes/automatedTask/impl

## service:governance/workflows/elements/nodes/automatedTask/impl
워크플로 자동 작업 노드 구현. SetEntityAttributeImpl, CheckEntityAttributesImpl, RollbackEntityImpl 등이 엔티티를 수정·검사하고 BatchEntities, BatchParallelism 이 배치를 병렬 처리한다.
- 이 영역의 파일 1개 (폴더 전체 12개): SetEntityCertificationImpl.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(ApplyRecognizerFeedbackImpl.java, CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, CollectMetadataImpl.java, RejectRecognizerFeedbackImpl.java, RollbackEntityImpl.java 외 3개); 새 이름: TriggeringEvent, from, inheritedRunAuthor, meetsRules, Step, revise, rejectionOf, reviewedRange, legacyReviewedRange, isPriorApprovalTask, applyRejection, rejectReviewedChanges 외 3개; 없어진 이름: isApprovedBaseline, recordsApprovalTransition, setsApprovedStatus, wasUpdatedByReviewer, matchesUser, isTeam, belongsToReviewerTeam
- 이어진 모듈: service:governance/workflows, schema:type, service:, service:governance/workflows/elements/nodes/automatedTask
