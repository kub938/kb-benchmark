# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/triggers/impl

트리거 구현. FetchEntitiesImpl 이 배치 대상 엔티티를 가져오고 FilterEntityImpl 이 변경 필드와 제외 조건을 검사하며 TriggerEntityFilter 가 JsonLogic 필터를 해석한다.

## FetchEntitiesImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java
- 이 파일이 씀 (11): service:/ Entity.java; service:governance/workflows/ WorkflowHandler.java, WorkflowInstanceListener.java, WorkflowStopRequests.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java; service:resources/feeds/ MessageParser.java; service:search/ SearchRepository.java, SearchResultListMapper.java, SearchSortFilter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## FilterEntityImpl.java
- 설명: 트리거 필터 JavaDelegate. 변경 필드 include/exclude(WorkflowTriggerFilters.fieldTriggers)와 TriggerEntityFilter.excludes 를 함께 판정해 passesFilter 변수를 설정한다. 변경 요청 실행과 태그 피드백 생성은 필터를 건너뛴다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (1): service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/approval/ ChangeRequestRun.java, GovernanceApprovalRegistry.java; service:governance/workflows/ TriggeringChange.java, Workflow.java, WorkflowHandler.java, WorkflowInstanceListener.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java, WorkflowTriggerFilters.java; service:governance/workflows/elements/triggers/impl/ TriggerEntityFilter.java; service:governance/workflows/inheritance/ InheritedChange.java; service:jdbi3/ GlossaryTermRepository.java, RecognizerFeedbackRepository.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ glossaryTerm.json; schema:type/ entityHistory.json, include.json, recognizerFeedback.json

## TriggerEntityFilter.java
- 설명: 이벤트 트리거 JsonLogic 필터 해석. forEntityType 이 엔티티 타입 또는 default 필터를 고르고, excludes 가 JsonUtils.getMap(entity) 로 RuleEngine.apply 를 불러 true 면 제외한다. FilterEntityImpl 이 호출한다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (3): service:governance/workflows/ EntityStatusWorkflows.java; service:governance/workflows/elements/triggers/ WorkflowTriggerFilters.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java
- 이 파일이 씀 (3): service:rules/ RuleEngine.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
