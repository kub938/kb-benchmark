# openmetadata-service/src/main/java/org/openmetadata/service/resources/automations

자동화 워크플로 REST API. WorkflowResource 가 Workflow 엔티티의 목록·생성·수정·삭제와 runAutomationsWorkflow 실행을 처리하고 WorkflowMapper 가 변환한다.

## WorkflowMapper.java
- 이 파일을 씀 (1): service:resources/automations/ WorkflowResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/automations/ createWorkflow.json; schema:entity/automations/ workflow.json

## WorkflowResource.java
- 이 파일을 씀 (1): service:jdbi3/ WorkflowRepository.java
- 이 파일이 씀 (34): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:clients/pipeline/ PipelineServiceClientFactory.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, ListFilter.java, WorkflowRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/automations/ WorkflowMapper.java; service:secrets/ SecretsManager.java, SecretsManagerFactory.java; service:secrets/converter/ ClassConverterFactory.java, ClassConverter.java; service:secrets/masker/ ConnectionSecretsGuard.java, EntityMaskerFactory.java; service:security/ AuthRequest.java, AuthorizationException.java, AuthorizationLogic.java, Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; service:util/ EntityUtil.java, OpenMetadataConnectionBuilder.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, ServiceConnectionEntityInterface.java, ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java
- 쓰는 스키마 (12): schema:api/automations/ createWorkflow.json; schema:api/data/ restoreEntity.json; schema:entity/automations/ queryRunnerRequest.json, testServiceConnection.json, testSparkEngineConnection.json, workflow.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ingestionPipelines/ pipelineServiceClientResponse.json; schema:metadataIngestion/ reverseIngestionPipeline.json; schema:type/ entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ workflowAPI.ts
