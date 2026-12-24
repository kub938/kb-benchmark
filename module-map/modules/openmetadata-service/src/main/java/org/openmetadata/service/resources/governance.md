# openmetadata-service/src/main/java/org/openmetadata/service/resources/governance

거버넌스 REST API. IntakeFormResource 가 입력 양식을, WorkflowDefinitionResource 가 워크플로 정의와 재배포를, WorkflowInstanceResource 가 실행 인스턴스를 다룬다.

## IntakeFormMapper.java
- 이 파일을 씀 (1): service:resources/governance/ IntakeFormResource.java
- 이 파일이 씀 (2): service:mapper/ EntityMapper.java; service:util/ IntakeFormUtil.java
- 쓰는 스키마 (2): schema:api/governance/ createIntakeForm.json; schema:governance/ intakeForm.json

## IntakeFormResource.java
- 이 파일을 씀 (1): service:jdbi3/ IntakeFormRepository.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ IntakeFormRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/governance/ IntakeFormMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (4): schema:api/governance/ createIntakeForm.json; schema:governance/ intakeForm.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ intakeFormsAPI.ts

## WorkflowDefinitionMapper.java
- 이 파일을 씀 (1): service:resources/governance/ WorkflowDefinitionResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/governance/ createWorkflowDefinition.json; schema:governance/workflows/ workflowDefinition.json

## WorkflowDefinitionResource.java
- 이 파일을 씀 (1): service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (16): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:exception/ EntityNotFoundException.java; service:governance/workflows/ Workflow.java, WorkflowHandler.java; service:jdbi3/ ListFilter.java, WorkflowDefinitionRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/governance/ WorkflowDefinitionMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (6): schema:api/data/ restoreEntity.json; schema:api/governance/ createWorkflowDefinition.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:governance/workflows/ workflowDefinition.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ workflowDefinitionsAPI.ts

## WorkflowInstanceResource.java
- 이 파일을 씀 (1): service:jdbi3/ WorkflowInstanceRepository.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ ListFilter.java, WorkflowInstanceRepository.java; service:resources/ Collection.java, EntityTimeSeriesResource.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ReportDataContext.java, ResourceContextInterface.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:governance/workflows/ workflowInstance.json, workflowInstanceState.json
- API (2): ui:rest/ workflowAPI.ts, workflowDefinitionsAPI.ts

## WorkflowInstanceStateResource.java
- 이 파일을 씀 (1): service:jdbi3/ WorkflowInstanceStateRepository.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ ListFilter.java, WorkflowInstanceStateRepository.java; service:resources/ Collection.java, EntityTimeSeriesResource.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ReportDataContext.java, ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:governance/workflows/ workflowInstanceState.json
- API (1): ui:rest/ workflowAPI.ts
