# openmetadata-service/src/main/java/org/openmetadata/service/resources/ai

AI 거버넌스 REST 리소스. AIApplication, LLMModel, McpServer, 프롬프트 템플릿, 프레임워크 리소스와 DashboardRollup, FrameworkCoverageComputer, PolicyEvaluator, 감사 팩 생성기를 담는다.

## AIApplicationMapper.java
- 이 파일을 씀 (1): service:resources/ai/ AIApplicationResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:mapper/ EntityMapper.java; service:resources/ai/ RegistryWriteContract.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/ai/ createAIApplication.json; schema:entity/ai/ aiApplication.json

## AIApplicationResource.java
- 이 파일을 씀 (1): service:jdbi3/ AIApplicationRepository.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ AIApplicationRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ai/ AIApplicationMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/ voteRequest.json; schema:api/ai/ createAIApplication.json; schema:api/data/ restoreEntity.json; schema:entity/ai/ aiApplication.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEvent.json, entityHistory.json, include.json, status.json
- API (1): ui:rest/ aiRegistryAPI.ts

## AIContextResource.java
- 이 파일이 씀 (9): service:/ Entity.java; service:aicontext/ AIContextFinder.java, AIContextFinderAccess.java, AttachedKnowledgeBatch.java; service:limits/ Limits.java; service:resources/ Collection.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java

## AIFrameworkControlMapper.java
- 이 파일을 씀 (1): service:resources/ai/ AIFrameworkControlResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/ai/ createAIFrameworkControl.json; schema:entity/ai/ aiFrameworkControl.json

## AIFrameworkControlResource.java
- 이 파일을 씀 (1): service:jdbi3/ AIFrameworkControlRepository.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ AIFrameworkControlRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ai/ AIFrameworkControlMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (3): schema:api/ai/ createAIFrameworkControl.json; schema:entity/ai/ aiFrameworkControl.json; schema:type/ include.json

## AIGovernanceAssetReader.java
- 이 파일을 씀 (8): service:jdbi3/ AIGovernanceFrameworkRepository.java; service:resources/ai/ AIGovernanceFrameworkResource.java, AIGovernanceWorkflowService.java, AuditPackGenerator.java, DashboardRollup.java, FrameworkCoverageComputer.java, GovernanceActivity.java, PolicyEvaluator.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:security/ AuthorizationException.java, Authorizer.java, ViewPermissionFilter.java; service:security/auth/ CatalogSecurityContext.java; service:security/policyevaluator/ ResourceContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:entity/ai/ auditReport.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## AIGovernanceFrameworkMapper.java
- 이 파일을 씀 (1): service:resources/ai/ AIGovernanceFrameworkResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/ai/ createAIGovernanceFramework.json; schema:entity/ai/ aiGovernanceFramework.json

## AIGovernanceFrameworkResource.java
- 이 파일을 씀 (1): service:jdbi3/ AIGovernanceFrameworkRepository.java
- 이 파일이 씀 (17): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ AIGovernanceFrameworkRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ai/ AIGovernanceAssetReader.java, AIGovernanceFrameworkMapper.java, FrameworkSeedLoader.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:seeding/ SeedDataGate.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:api/ai/ createAIGovernanceFramework.json, forkAIGovernanceFrameworkRequest.json; schema:entity/ai/ aiGovernanceFramework.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ include.json

## AIGovernancePolicyMapper.java
- 이 파일을 씀 (1): service:resources/ai/ AIGovernancePolicyResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/ai/ createAIGovernancePolicy.json; schema:entity/ai/ aiGovernancePolicy.json

## AIGovernancePolicyResource.java
- 이 파일을 씀 (1): service:jdbi3/ AIGovernancePolicyRepository.java
- 이 파일이 씀 (12): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ AIGovernancePolicyRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ai/ AIGovernancePolicyMapper.java, PolicySeedLoader.java; service:security/ Authorizer.java; service:seeding/ SeedDataGate.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (6): schema:api/ai/ createAIGovernancePolicy.json; schema:api/data/ restoreEntity.json; schema:entity/ai/ aiGovernancePolicy.json; schema:type/ changeEvent.json, entityHistory.json, include.json

## AIGovernanceResource.java
- 이 파일이 씀 (7): service:limits/ Limits.java; service:resources/ Collection.java; service:resources/ai/ AIGovernanceWorkflowService.java, PolicyEvaluator.java; service:security/ Authorizer.java; service:util/ EntityETag.java, RestUtil.java
- 쓰는 스키마 (3): schema:api/ai/ aiGovernanceBulkTriageRequest.json, aiGovernanceIntakeChecksResponse.json, aiGovernanceTransitionRequest.json
- API (1): ui:rest/ aiRegistryAPI.ts

## AIGovernanceWorkflowService.java
- 이 파일을 씀 (1): service:resources/ai/ AIGovernanceResource.java
- 이 파일이 씀 (31): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:governance/workflows/ AIAssetApprovalWorkflow.java, EntityStatusWorkflows.java, RegistryReviewNotes.java; service:jdbi3/ EntityRepository.java; service:resources/ EntityResource.java; service:resources/ai/ AIGovernanceAssetReader.java, AISkillVisibility.java, DashboardRollup.java, GovernanceActivity.java, IntakeChecks.java, LLMModelResource.java, McpServerResource.java, PolicyEvaluator.java, PromptTemplateResource.java; service:secrets/masker/ McpServerMasker.java; service:security/ AuthRequest.java, AuthorizationLogic.java, Authorizer.java, ChangeActor.java, ViewPermissionFilter.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, ResourceContextInterface.java; service:util/ EntityFieldUtils.java, JsonPatchUtils.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/entity/ai/ AIGovernanceRegistration.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (16): schema:api/ai/ aiGovernanceActivityResponse.json, aiGovernanceBulkTriageRequest.json, aiGovernanceBulkTriageResponse.json, aiGovernanceDashboardResponse.json, aiGovernanceIntakeChecksResponse.json, aiGovernancePolicyStatusResponse.json, aiGovernancePolicyViolationsResponse.json; schema:entity/ai/ aiApplication.json, aiSkill.json, llmModel.json, mcpServer.json, promptTemplate.json; schema:entity/policies/accessControl/ resourceDescriptor.json, resourcePermission.json; schema:type/ entityReference.json, status.json

## AISkillApprovalVisibility.java
- 이 파일을 씀 (1): service:resources/governance/ ChangeRequestResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:resources/ai/ AISkillVisibility.java, LLMModelResource.java, McpServerResource.java, PromptTemplateResource.java; service:security/ ViewPermissionFilter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:governance/changeRequest/ approvalDecision.json, changeRequest.json, changeRequestPreview.json, changeRevision.json, mutationOp.json; schema:type/ entityReference.json

## AISkillMapper.java
- 이 파일을 씀 (1): service:resources/ai/ AISkillResource.java
- 이 파일이 씀 (2): service:mapper/ EntityMapper.java; service:resources/ai/ RegistryWriteContract.java
- 쓰는 스키마 (2): schema:api/ai/ createAISkill.json; schema:entity/ai/ aiSkill.json

## AISkillResource.java
- 이 파일을 씀 (1): service:jdbi3/ AISkillRepository.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ AISkillRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ai/ AISkillMapper.java, AISkillVisibility.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (7): schema:api/ voteRequest.json; schema:api/ai/ createAISkill.json; schema:api/data/ restoreEntity.json; schema:entity/ai/ aiSkill.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityHistory.json, include.json
- API (1): ui:rest/ aiRegistryAPI.ts

## AISkillVisibility.java
- 이 파일을 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java; service:audit/ AuditLogRepository.java; service:governance/workflows/util/ ChangePreviewUtils.java; service:jdbi3/ AISkillRepository.java; service:resources/ai/ AIGovernanceWorkflowService.java, AISkillApprovalVisibility.java, AISkillResource.java; service:util/ JsonPatchUtils.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ BadRequestException.java; service:resources/ EntityResource.java; service:security/ DefaultAuthorizer.java, ViewPermissionFilter.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/ai/ aiSkill.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEvent.json, entityHistory.json, entityReference.json

## AgentExecutionResource.java
- 이 파일을 씀 (1): service:jdbi3/ AgentExecutionRepository.java
- 이 파일이 씀 (12): service:/ Entity.java; service:jdbi3/ AgentExecutionRepository.java, ListFilter.java; service:resources/ Collection.java, EntityTimeSeriesResource.java; service:security/ Authorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ AgentExecutionContext.java, OperationContext.java, ResourceContext.java, ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (3): schema:entity/ai/ agentExecution.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json
- API (1): ui:rest/ aiRegistryExecutionsAPI.ts

## AuditPackAsset.java
- 이 파일을 씀 (2): service:resources/ai/ AuditPackDocument.java, AuditPackGenerator.java
- 쓰는 스키마 (3): schema:entity/ai/ aiApplication.json, mcpServer.json; schema:type/ aiCompliance.json

## AuditPackDocument.java
- 이 파일을 씀 (2): service:resources/ai/ AuditPackGenerator.java, AuditPackPdfRenderer.java
- 이 파일이 씀 (1): service:resources/ai/ AuditPackAsset.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## AuditPackGenerator.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:resources/ai/ AuditReportResource.java
- 이 파일이 씀 (14): service:/ Entity.java; service:apps/bundles/searchIndex/distributed/ ServerIdentityResolver.java; service:jdbi3/ AuditReportRepository.java, EntityRepository.java, ListFilter.java; service:resources/ai/ AIGovernanceAssetReader.java, AuditPackAsset.java, AuditPackDocument.java, AuditPackPdfRenderer.java; service:util/ AsyncService.java, EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (5): schema:entity/ai/ aiApplication.json, auditReport.json, mcpServer.json; schema:type/ entityReference.json, include.json

## AuditPackPdfRenderer.java
- 이 파일을 씀 (1): service:resources/ai/ AuditPackGenerator.java
- 이 파일이 씀 (1): service:resources/ai/ AuditPackDocument.java
- 쓰는 스키마 (1): schema:entity/ai/ auditReport.json

## AuditReportMapper.java
- 이 파일을 씀 (1): service:resources/ai/ AuditReportResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (3): schema:api/ai/ createAuditReport.json; schema:entity/ai/ auditReport.json; schema:type/ include.json

## AuditReportResource.java
- 이 파일을 씀 (1): service:jdbi3/ AuditReportRepository.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ AuditReportRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ai/ AuditPackGenerator.java, AuditReportMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (4): schema:api/ai/ createAuditReport.json; schema:entity/ai/ auditReport.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ include.json

## ComplianceFrameworkResolver.java
- 이 파일을 씀 (3): service:jdbi3/ AIGovernanceFrameworkRepository.java; service:resources/ai/ DashboardRollup.java, FrameworkCoverageComputer.java
- 쓰는 스키마 (2): schema:entity/ai/ aiGovernanceFramework.json; schema:type/ aiCompliance.json

## DashboardRollup.java
- 이 파일을 씀 (1): service:resources/ai/ AIGovernanceWorkflowService.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:resources/ai/ AIGovernanceAssetReader.java, ComplianceFrameworkResolver.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (7): schema:api/ai/ aiGovernanceDashboardResponse.json; schema:entity/ai/ aiApplication.json, aiGovernanceFramework.json, llmModel.json, mcpServer.json; schema:type/ aiCompliance.json, entityReference.json

## FrameworkCoverageComputer.java
- 이 파일을 씀 (1): service:jdbi3/ AIGovernanceFrameworkRepository.java
- 이 파일이 씀 (4): service:/ Entity.java; service:resources/ai/ AIGovernanceAssetReader.java, ComplianceFrameworkResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (7): schema:api/ai/ frameworkCoverageResponse.json; schema:entity/ai/ aiApplication.json, aiFrameworkControl.json, aiGovernanceFramework.json, llmModel.json, mcpServer.json; schema:type/ aiCompliance.json

## FrameworkSeedLoader.java
- 이 파일을 씀 (1): service:resources/ai/ AIGovernanceFrameworkResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ AIFrameworkControlRepository.java, AIGovernanceFrameworkRepository.java, EntityRepository.java; service:seeding/ SeedDataGate.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/ai/ aiFrameworkControl.json, aiGovernanceFramework.json; schema:type/ entityReference.json, include.json

## GovernanceActivity.java
- 이 파일을 씀 (1): service:resources/ai/ AIGovernanceWorkflowService.java
- 이 파일이 씀 (5): service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:resources/ai/ AIGovernanceAssetReader.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:api/ai/ aiGovernanceActivityResponse.json; schema:entity/ai/ aiApplication.json, llmModel.json, mcpServer.json; schema:type/ aiCompliance.json

## IntakeChecks.java
- 이 파일을 씀 (1): service:resources/ai/ AIGovernanceWorkflowService.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (5): schema:api/ai/ aiGovernanceIntakeChecksResponse.json; schema:entity/ai/ aiApplication.json, llmModel.json, mcpServer.json; schema:type/ aiCompliance.json

## LLMModelMapper.java
- 이 파일을 씀 (1): service:resources/ai/ LLMModelResource.java
- 이 파일이 씀 (4): service:/ Entity.java; service:mapper/ EntityMapper.java; service:resources/ai/ RegistryWriteContract.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/ai/ createLLMModel.json; schema:entity/ai/ llmModel.json

## LLMModelResource.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java; service:jdbi3/ LLMModelRepository.java; service:resources/ai/ AIGovernanceWorkflowService.java, AISkillApprovalVisibility.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ LLMModelRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ai/ LLMModelMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/ voteRequest.json; schema:api/ai/ createLLMModel.json; schema:api/data/ restoreEntity.json; schema:entity/ai/ llmModel.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEvent.json, entityHistory.json, include.json, status.json
- API (1): ui:rest/ aiRegistryAPI.ts

## McpExecutionResource.java
- 이 파일을 씀 (1): service:jdbi3/ McpExecutionRepository.java
- 이 파일이 씀 (12): service:/ Entity.java; service:jdbi3/ ListFilter.java, McpExecutionRepository.java; service:resources/ Collection.java, EntityTimeSeriesResource.java; service:security/ Authorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ McpExecutionContext.java, OperationContext.java, ResourceContext.java, ResourceContextInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (3): schema:entity/ai/ mcpExecution.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json
- API (1): ui:rest/ aiRegistryExecutionsAPI.ts

## McpServerMapper.java
- 이 파일을 씀 (1): service:resources/ai/ McpServerResource.java
- 이 파일이 씀 (4): service:/ Entity.java; service:mapper/ EntityMapper.java; service:resources/ai/ RegistryWriteContract.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/ai/ createMcpServer.json; schema:entity/ai/ mcpServer.json

## McpServerResource.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java; service:jdbi3/ McpServerRepository.java; service:resources/ai/ AIGovernanceWorkflowService.java, AISkillApprovalVisibility.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, McpServerRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ai/ McpServerMapper.java; service:secrets/masker/ McpServerMasker.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/ voteRequest.json; schema:api/ai/ createMcpServer.json; schema:api/data/ restoreEntity.json; schema:entity/ai/ mcpServer.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEvent.json, entityHistory.json, include.json, status.json
- API (1): ui:rest/ aiRegistryAPI.ts

## PolicyEvaluator.java
- 이 파일을 씀 (2): service:resources/ai/ AIGovernanceResource.java, AIGovernanceWorkflowService.java
- 이 파일이 씀 (5): service:/ Entity.java; service:jdbi3/ AIGovernancePolicyRepository.java, EntityRepository.java; service:resources/ai/ AIGovernanceAssetReader.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (7): schema:api/ai/ aiGovernancePolicyStatusResponse.json, aiGovernancePolicyViolationsResponse.json; schema:entity/ai/ aiApplication.json, aiGovernancePolicy.json, llmModel.json, mcpServer.json; schema:type/ aiCompliance.json

## PolicySeedLoader.java
- 이 파일을 씀 (1): service:resources/ai/ AIGovernancePolicyResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ AIGovernancePolicyRepository.java, EntityRepository.java; service:seeding/ SeedDataGate.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/ai/ aiGovernancePolicy.json; schema:type/ include.json

## PromptTemplateMapper.java
- 이 파일을 씀 (1): service:resources/ai/ PromptTemplateResource.java
- 이 파일이 씀 (2): service:mapper/ EntityMapper.java; service:resources/ai/ RegistryWriteContract.java
- 쓰는 스키마 (2): schema:api/ai/ createPromptTemplate.json; schema:entity/ai/ promptTemplate.json

## PromptTemplateResource.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java; service:jdbi3/ PromptTemplateRepository.java; service:resources/ai/ AIGovernanceWorkflowService.java, AISkillApprovalVisibility.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ ListFilter.java, PromptTemplateRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/ai/ PromptTemplateMapper.java; service:security/ Authorizer.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (8): schema:api/ voteRequest.json; schema:api/ai/ createPromptTemplate.json; schema:api/data/ restoreEntity.json; schema:entity/ai/ promptTemplate.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEvent.json, entityHistory.json, include.json
- API (1): ui:rest/ aiRegistryAPI.ts

## RegistryWriteContract.java
- 이 파일을 씀 (10): service:jdbi3/ AIApplicationRepository.java, AISkillRepository.java, LLMModelRepository.java, McpServerRepository.java, PromptTemplateRepository.java; service:resources/ai/ AIApplicationMapper.java, AISkillMapper.java, LLMModelMapper.java, McpServerMapper.java, PromptTemplateMapper.java
- 이 파일이 씀 (4): service:exception/ BadRequestException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ CreateEntity.java, EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
