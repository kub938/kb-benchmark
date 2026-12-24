# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/metadata

메타데이터 완성도 태스크. MetadataCollectionService 가 자산과 수명주기 단계마다 하나의 Metadata Completion 태스크를 두고 비어 있는 필수 필드를 나열하며 단계가 바뀌면 정리한다.

## MetadataCollectionService.java
- 이 파일을 씀 (4): service:governance/workflows/ LifecycleTransitionRuns.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CollectMetadataImpl.java, SetEntityAttributeImpl.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:governance/workflows/ WorkflowEventConsumer.java; service:governance/workflows/elements/nodes/automatedTask/impl/ CheckEntityAttributesImpl.java; service:jdbi3/ TaskRepository.java, EntityRepository.java; service:rules/ RuleEngine.java; service:util/ RestUtil.java, UserUtil.java, WebsocketNotificationHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:entity/tasks/ task.json; schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ collectMetadataTask.json; schema:type/ changeEventType.json, changeSummaryMap.json, entityReference.json, include.json, metadataCompletionPayload.json, status.json
