# openmetadata-service/src/main/java/org/openmetadata/service/secrets/masker

API 응답의 비밀값 마스킹. EntityMasker 와 PasswordEntityMasker 가 서비스 연결, 인증 방식, 수집 파이프라인, 워크플로의 비밀을 가리고 복원하며 WorkflowDefinitionMasker, McpServerMasker, ConnectionSecretsGuard 가 보조한다.

## ConnectionSecretsGuard.java
- 이 파일을 씀 (3): service:resources/automations/ WorkflowResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/annotations/ PasswordField.java; common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:fernet/ Fernet.java; service:secrets/ SecretsManager.java, SecretsUtil.java; service:secrets/masker/ EntityMaskerFactory.java, PasswordEntityMasker.java; service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java; service:util/ IngestionPipelineBuilder.java, ReflectionUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/ serviceType.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## EntityMasker.java
- 이 파일을 씀 (3): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java; service:secrets/masker/ EntityMaskerFactory.java, PasswordEntityMasker.java
- 쓰는 스키마 (6): schema:auth/ basicAuth.json, jwtAuth.json; schema:entity/automations/ workflow.json; schema:entity/services/ serviceType.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json

## EntityMaskerFactory.java
- 이 파일을 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java; service:/ OpenMetadataApplication.java; service:jdbi3/ IngestionPipelineRepository.java, ServiceEntityRepository.java, WorkflowRepository.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java, IngestionPipelineSecrets.java; service:resources/teams/ UserResource.java; service:secrets/masker/ ConnectionSecretsGuard.java
- 이 파일이 씀 (2): service:secrets/masker/ EntityMasker.java, PasswordEntityMasker.java

## MaskedFields.java
- 이 파일을 씀 (2): service:events/ ChangeEventMasking.java; service:jdbi3/ EntityRepository.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/annotations/ MaskedField.java

## McpServerMasker.java
- 이 파일을 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java; service:events/ ChangeEvents.java; service:governance/workflows/util/ ChangePreviewUtils.java; service:jdbi3/ McpServerRepository.java; service:resources/ai/ AIGovernanceWorkflowService.java, McpServerResource.java; service:resources/governance/ ChangeRequestResource.java; service:search/indexes/ McpServerIndex.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:secrets/masker/ PasswordEntityMasker.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/ai/ mcpServer.json; schema:governance/changeRequest/ changeRequest.json, changeRequestPreview.json, changeRevision.json, mutationOp.json; schema:type/ entityHistory.json

## PasswordEntityMasker.java
- 이 파일을 씀 (12): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java; service:alerting/channel/ ConfigSecrets.java, DestinationSecretGuards.java; service:config/source/ SettingsSecrets.java; service:jdbi3/ SystemRepository.java; service:secrets/ WorkflowSinkSecrets.java; service:secrets/masker/ ConnectionSecretsGuard.java, EntityMaskerFactory.java, McpServerMasker.java, WorkflowDefinitionMasker.java, WorkflowDefinitionSecretGuards.java; service:security/auth/ TestLoginCandidates.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/annotations/ PasswordField.java; service:exception/ EntityMaskException.java; service:fernet/ Fernet.java; service:secrets/ SecretsUtil.java; service:secrets/converter/ ClassConverterFactory.java, UnmatchedOptions.java, ClassConverter.java; service:secrets/masker/ EntityMasker.java; service:util/ AuthenticationMechanismBuilder.java, IngestionPipelineBuilder.java, ReflectionUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/automations/ workflow.json; schema:entity/services/ serviceType.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json

## WorkflowDefinitionMasker.java
- 이 파일을 씀 (5): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java; service:jdbi3/ WorkflowDefinitionRepository.java; service:resources/governance/ WorkflowDefinitionResource.java; service:secrets/ WorkflowSinkSecrets.java; service:secrets/masker/ WorkflowDefinitionSecretGuards.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/annotations/ PasswordField.java; common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:fernet/ Fernet.java; service:secrets/ SecretsManager.java; service:secrets/masker/ PasswordEntityMasker.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ nodeSubType.json; schema:governance/workflows/elements/nodes/automatedTask/ sinkTask.json; schema:governance/workflows/elements/nodes/automatedTask/sinkConfig/ gitSinkConfig.json, webhookSinkConfig.json; schema:type/ entityHistory.json

## WorkflowDefinitionSecretGuards.java
- 이 파일을 씀 (1): service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (6): service:exception/ BadRequestException.java; service:fernet/ Fernet.java; service:secrets/masker/ PasswordEntityMasker.java, WorkflowDefinitionMasker.java; service:util/ JsonPatchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ sinkTask.json
