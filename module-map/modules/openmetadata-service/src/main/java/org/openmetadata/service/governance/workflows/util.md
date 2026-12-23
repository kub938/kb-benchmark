# openmetadata-service/src/main/java/org/openmetadata/service/governance/workflows/util

워크플로 보조 유틸. ChangePreviewUtils 가 태스크 payload 의 proposedChanges 변경 미리보기를 만들고 병합하며 FieldChangeValueExtractor 가 필드 값과 FQN 을 뽑는다.

## ChangePreviewUtils.java
- 이 파일을 씀 (4): service:governance/approval/ ApprovalDecisionService.java, ChangeRequestTasks.java; service:governance/workflows/elements/nodes/userTask/ CreateTask.java; service:resources/tasks/ TaskResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:secrets/masker/ McpServerMasker.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/ai/ mcpServer.json; schema:type/ entityHistory.json

## FieldChangeValueExtractor.java
- 이 파일을 씀 (1): service:governance/workflows/elements/nodes/automatedTask/impl/ CheckChangeDescriptionTaskImpl.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ entityHistory.json
