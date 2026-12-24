# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/elements/triggers/impl

트리거 델리게이트 구현. FetchEntitiesImpl 이 배치 대상 엔티티를 가져오고 FilterEntityImpl 이 필터와 변경 필드 조건으로 시작 여부를 판단한다.

## FetchEntitiesImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java
- 이 파일이 씀 (7): service:/ Entity.java; service:governance/workflows/elements/triggers/ PeriodicBatchEntityTrigger.java; service:resources/feeds/ MessageParser.java; service:search/ SearchRepository.java, SearchResultListMapper.java, SearchSortFilter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## FilterEntityImpl.java
- 이 파일을 씀 (1): service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java
- 이 파일이 씀 (11): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java; service:jdbi3/ RecognizerFeedbackRepository.java; service:resources/feeds/ MessageParser.java; service:rules/ RuleEngine.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:type/ entityHistory.json, include.json, recognizerFeedback.json, workflowTriggerFields.json
