# openmetadata-service/src/main/java/org/openmetadata/service/secrets/masker

서비스 연결과 인증 정보의 비밀번호를 가리고 복원하는 EntityMasker. PasswordEntityMasker 가 연결 설정, 인증 방식, 인제스천 파이프라인, 워크플로의 비밀 필드를 마스킹한다.

## EntityMasker.java
- 이 파일을 씀 (2): service:secrets/masker/ EntityMaskerFactory.java, PasswordEntityMasker.java
- 쓰는 스키마 (7): schema:auth/ basicAuth.json, jwtAuth.json; schema:entity/automations/ workflow.json; schema:entity/services/ serviceType.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json; schema:security/client/ openMetadataJWTClientConfig.json

## EntityMaskerFactory.java
- 이 파일을 씀 (9): service:/ OpenMetadataApplication.java; service:jdbi3/ IngestionPipelineRepository.java, ServiceEntityRepository.java; service:resources/apps/ AppResource.java; service:resources/automations/ WorkflowResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java, IngestionPipelineSecrets.java; service:resources/teams/ UserResource.java
- 이 파일이 씀 (2): service:secrets/masker/ EntityMasker.java, PasswordEntityMasker.java

## PasswordEntityMasker.java
- 이 파일을 씀 (3): service:jdbi3/ SystemRepository.java; service:resources/system/ SystemResource.java; service:secrets/masker/ EntityMaskerFactory.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/annotations/ PasswordField.java; service:exception/ EntityMaskException.java; service:fernet/ Fernet.java; service:secrets/ SecretsUtil.java; service:secrets/converter/ ClassConverterFactory.java, ClassConverter.java; service:secrets/masker/ EntityMasker.java; service:util/ AuthenticationMechanismBuilder.java, IngestionPipelineBuilder.java, ReflectionUtil.java
- 쓰는 스키마 (4): schema:entity/automations/ workflow.json; schema:entity/services/ serviceType.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ user.json
