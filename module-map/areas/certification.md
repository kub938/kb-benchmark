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
- 이어진 모듈: service:governance/workflows, schema:type, service:, service:governance/workflows/elements/nodes/automatedTask
