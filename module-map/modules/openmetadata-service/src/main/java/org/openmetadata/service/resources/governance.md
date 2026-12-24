# openmetadata-service/src/main/java/org/openmetadata/service/resources/governance

거버넌스 REST API. ChangeRequestResource 변경 요청, IntakeFormResource 인테이크 양식, WorkflowDefinitionResource 워크플로 정의, 워크플로 인스턴스와 상태 조회를 제공한다.

## ChangeRequestResource.java
- 이 파일이 씀 (10): service:governance/approval/ ChangeRequestService.java, ChangeRequestVisibility.java; service:resources/ Collection.java; service:resources/ai/ AISkillApprovalVisibility.java; service:secrets/masker/ McpServerMasker.java; service:security/ Authorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ ResourceContext.java; service:util/ JsonPatchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (7): schema:api/governance/ overrideChangeRequest.json, withdrawChangeRequest.json; schema:governance/changeRequest/ approvalDecision.json, changeLifecycleEvent.json, changeRequest.json, changeRequestPreview.json, changeRevision.json
- API (1): ui:rest/ changeRequestsAPI.ts

## IntakeFormMapper.java
- 이 파일을 씀 (1): service:resources/governance/ IntakeFormResource.java
- 이 파일이 씀 (2): service:mapper/ EntityMapper.java; service:util/ IntakeFormUtil.java
- 쓰는 스키마 (2): schema:api/governance/ createIntakeForm.json; schema:governance/ intakeForm.json

## IntakeFormResource.java
- 이 파일을 씀 (1): service:jdbi3/ IntakeFormRepository.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ IntakeFormRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/governance/ IntakeFormMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:api/governance/ createIntakeForm.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:governance/ intakeForm.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ intakeFormsAPI.ts

## WorkflowDefinitionMapper.java
- 이 파일을 씀 (1): service:resources/governance/ WorkflowDefinitionResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/governance/ createWorkflowDefinition.json; schema:governance/workflows/ workflowDefinition.json

## WorkflowDefinitionResource.java
- 이 파일을 씀 (1): service:jdbi3/ WorkflowDefinitionRepository.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java, ResourceRegistry.java; service:exception/ EntityNotFoundException.java; service:governance/approval/ ChangeRequestService.java; service:governance/workflows/ WorkflowHandler.java; service:jdbi3/ ListFilter.java, WorkflowDefinitionRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/governance/ WorkflowDefinitionMapper.java; service:secrets/masker/ WorkflowDefinitionMasker.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ EntityUtil.java, JsonPatchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (6): schema:api/data/ restoreEntity.json; schema:api/governance/ createWorkflowDefinition.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:governance/workflows/ workflowDefinition.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ workflowDefinitionsAPI.ts

## WorkflowInstanceResource.java
- 이 파일을 씀 (1): service:jdbi3/ WorkflowInstanceRepository.java
- 이 파일이 씀 (13): service:/ Entity.java; service:governance/workflows/ WorkflowInstanceTerminator.java; service:jdbi3/ ListFilter.java, WorkflowInstanceRepository.java; service:resources/ Collection.java, EntityTimeSeriesResource.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ReportDataContext.java, ResourceContextInterface.java; service:util/ EntityUtil.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (3): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:governance/workflows/ workflowInstance.json, workflowInstanceState.json
- API (2): ui:rest/ workflowAPI.ts, workflowDefinitionsAPI.ts

## WorkflowInstanceStateResource.java
- 이 파일을 씀 (1): service:jdbi3/ WorkflowInstanceStateRepository.java
- 이 파일이 씀 (10): service:/ Entity.java; service:jdbi3/ ListFilter.java, WorkflowInstanceStateRepository.java; service:resources/ Collection.java, EntityTimeSeriesResource.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ReportDataContext.java, ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:governance/workflows/ workflowInstanceState.json
- API (1): ui:rest/ workflowAPI.ts
