# openmetadata-service/src/main/java/org/openmetadata/service/secrets/masker

(설명 없음)

## EntityMasker.java
- 이 파일을 씀 (2): service:secrets/masker/ EntityMaskerFactory.java, PasswordEntityMasker.java
- 쓰는 스키마 (7): schema:auth/ basicAuth.json, jwtAuth.json; schema:entity/automations/ workflow.json; schema:entity/services/ serviceType.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json; schema:security/client/ openMetadataJWTClientConfig.json

## EntityMaskerFactory.java
- 이 파일을 씀 (6): service:/ OpenMetadataApplication.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java; service:resources/teams/ UserResource.java
- 이 파일이 씀 (2): service:secrets/masker/ EntityMasker.java, PasswordEntityMasker.java

## PasswordEntityMasker.java
- 이 파일을 씀 (3): service:jdbi3/ SystemRepository.java; service:resources/system/ SystemResource.java; service:secrets/masker/ EntityMaskerFactory.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/annotations/ PasswordField.java; service:exception/ EntityMaskException.java; service:fernet/ Fernet.java; service:secrets/ SecretsUtil.java; service:secrets/converter/ ClassConverterFactory.java; service:secrets/masker/ EntityMasker.java; service:util/ AuthenticationMechanismBuilder.java, IngestionPipelineBuilder.java, ReflectionUtil.java
- 쓰는 스키마 (4): schema:entity/automations/ workflow.json; schema:entity/services/ serviceType.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json
