# openmetadata-service/src/main/java/org/openmetadata/service/secrets/masker

API 응답에서 비밀번호 필드를 가리고 복원하는 마스커. PasswordEntityMasker가 연결·인증·파이프라인을 마스킹하고 WorkflowDefinitionMasker가 워크플로 싱크 자격 증명을 처리한다.

## EntityMasker.java
- 이 파일을 씀 (2): service:secrets/masker/ EntityMaskerFactory.java, PasswordEntityMasker.java
- 쓰는 스키마 (7): schema:auth/ basicAuth.json, jwtAuth.json; schema:entity/automations/ workflow.json; schema:entity/services/ serviceType.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json; schema:security/client/ openMetadataJWTClientConfig.json

## EntityMaskerFactory.java
- 이 파일을 씀 (9): service:/ OpenMetadataApplication.java; service:jdbi3/ IngestionPipelineRepository.java, ServiceEntityRepository.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java, IngestionPipelineSecrets.java; service:resources/teams/ UserResource.java
- 이 파일이 씀 (2): service:secrets/masker/ EntityMasker.java, PasswordEntityMasker.java

## PasswordEntityMasker.java
- 이 파일을 씀 (7): service:config/source/ SettingsSecrets.java; service:jdbi3/ SystemRepository.java; service:secrets/ WorkflowSinkSecrets.java; service:secrets/masker/ EntityMaskerFactory.java, WorkflowDefinitionMasker.java, WorkflowDefinitionSecretGuards.java; service:security/auth/ TestLoginCandidates.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/annotations/ PasswordField.java; service:exception/ EntityMaskException.java; service:fernet/ Fernet.java; service:secrets/ SecretsUtil.java; service:secrets/converter/ ClassConverterFactory.java, ClassConverter.java; service:secrets/masker/ EntityMasker.java; service:util/ AuthenticationMechanismBuilder.java, IngestionPipelineBuilder.java, ReflectionUtil.java
- 쓰는 스키마 (4): schema:entity/automations/ workflow.json; schema:entity/services/ serviceType.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json

## WorkflowDefinitionMasker.java
- 이 파일을 씀 (5): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpResponseUtils.java; service:jdbi3/ WorkflowDefinitionRepository.java; service:resources/governance/ WorkflowDefinitionResource.java; service:secrets/ WorkflowSinkSecrets.java; service:secrets/masker/ WorkflowDefinitionSecretGuards.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/annotations/ PasswordField.java; common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:fernet/ Fernet.java; service:secrets/ SecretsManager.java; service:secrets/masker/ PasswordEntityMasker.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ nodeSubType.json; schema:governance/workflows/elements/nodes/automatedTask/ sinkTask.json; schema:governance/workflows/elements/nodes/automatedTask/sinkConfig/ gitSinkConfig.json, webhookSinkConfig.json; schema:type/ entityHistory.json

## WorkflowDefinitionSecretGuards.java
- 이 파일을 씀 (1): service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (6): service:exception/ BadRequestException.java; service:fernet/ Fernet.java; service:secrets/masker/ PasswordEntityMasker.java, WorkflowDefinitionMasker.java; service:util/ JsonPatchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/automatedTask/ sinkTask.json
