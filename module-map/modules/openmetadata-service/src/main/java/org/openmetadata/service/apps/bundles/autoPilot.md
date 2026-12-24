# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/autoPilot

AutoPilotApp. 서비스 설치 시 자동 수집용 워크플로를 만들고 삭제하거나 일시중지·재개하는 앱.

## AutoPilotApp.java
- 이 파일이 씀 (22): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/ AbstractNativeApplication.java, AppTrigger.java; service:exception/ EntityNotFoundException.java, UnhandledServerException.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java, WorkflowVariableHandler.java; service:governance/workflows/elements/ TriggerFactory.java; service:jdbi3/ BotRepository.java, CollectionDAO.java, WorkflowDefinitionRepository.java, EntityRepository.java; service:resources/feeds/ MessageParser.java; service:search/ SearchRepository.java; service:security/ AuthRequest.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/ bot.json; schema:entity/applications/ app.json; schema:entity/applications/configuration/internal/ autoPilotAppConfig.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:governance/workflows/ workflowDefinition.json; schema:type/ entityReference.json, include.json
