# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/inheritance

상위 엔터티의 변경이 상속 필드를 통해 하위 엔터티에 미치는 영향 처리. InheritedFields, ParentChange, InheritedChangeFanOut 이 하위 워크플로를 시작한다.

## ChildrenCreatedAfter.java
- 이 파일을 씀 (1): service:governance/workflows/inheritance/ InheritedChangeFanOut.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ CoreRelationshipDAOs.java, EntityDAO.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## InheritedChange.java
- 이 파일을 씀 (6): service:governance/workflows/ TriggeringChange.java, WorkflowRerun.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:governance/workflows/elements/triggers/impl/ FilterEntityImpl.java; service:governance/workflows/inheritance/ InheritedChangeDispatcher.java, InheritedChangeFanOut.java
- 이 파일이 씀 (6): service:/ Entity.java; service:governance/workflows/ EntityStatusWorkflows.java; service:governance/workflows/inheritance/ InheritedFields.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:governance/workflows/ workflowDefinition.json; schema:type/ entityHistory.json, include.json, status.json

## InheritedChangeDispatcher.java
- 이 파일을 씀 (1): service:governance/workflows/inheritance/ InheritedChangeFanOut.java
- 이 파일이 씀 (7): service:governance/workflows/ Workflow.java, WorkflowEventConsumer.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/triggers/ EventBasedEntityTrigger.java; service:governance/workflows/inheritance/ InheritedChange.java; service:resources/feeds/ MessageParser.java
- 쓰는 스키마 (1): schema:type/ changeEventType.json

## InheritedChangeFanOut.java
- 이 파일을 씀 (1): service:governance/workflows/ WorkflowEventConsumer.java
- 이 파일이 씀 (15): service:/ Entity.java; service:governance/approval/ GovernanceApprovalRegistry.java; service:governance/workflows/ WorkflowEventConsumer.java, WorkflowHandler.java; service:governance/workflows/inheritance/ ChildrenCreatedAfter.java, InheritedChange.java, InheritedChangeDispatcher.java, InheritedFields.java, ParentChange.java; service:jdbi3/ EntityDAO.java; service:jobs/ BackgroundJobException.java, BackgroundJobTypes.java, JobHandler.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:jobs/ backgroundJob.json

## InheritedFields.java
- 이 파일을 씀 (4): service:governance/workflows/ WorkflowRerun.java; service:governance/workflows/inheritance/ InheritedChange.java, InheritedChangeFanOut.java, ParentChange.java
- 이 파일이 씀 (1): service:/ Entity.java

## ParentChange.java
- 이 파일을 씀 (5): service:governance/workflows/ WorkflowEventConsumer.java, WorkflowRerun.java; service:governance/workflows/inheritance/ InheritedChangeFanOut.java; service:tasks/ DerivedAssigneeRefresh.java, DerivedAssigneeRefreshJob.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/ TriggeringChange.java; service:governance/workflows/inheritance/ InheritedFields.java; service:jdbi3/ EntityRepository.java; service:util/ FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:type/ changeEvent.json, changeEventType.json, entityHistory.json, include.json
