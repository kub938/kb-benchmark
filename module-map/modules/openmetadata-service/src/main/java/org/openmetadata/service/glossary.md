# openmetadata-service/src/main/java/org/openmetadata/service/glossary

용어집 용어 속성 정의와 값 관리. GlossaryTermPropertyGuard, GlossaryTermPropertyRules 가 검증하고, Resolver, Visibility, CSV, History 클래스가 상속, 노출, 내보내기를 처리한다.

## GlossaryPropertyContainers.java
- 이 파일을 씀 (2): service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java
- 이 파일이 씀 (1): service:glossary/ GlossaryPropertyPatchOperations.java
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, glossaryTerm.json

## GlossaryPropertyGuard.java
- 이 파일을 씀 (1): service:jdbi3/ GlossaryRepository.java
- 이 파일이 씀 (7): service:glossary/ GlossaryTermPropertyChange.java, GlossaryTermPropertyGuard.java, GlossaryTermPropertyRules.java, GlossaryTermPropertyScopeChecks.java, GlossaryTermPropertyScopes.java, TermPropertyViolations.java; service:jdbi3/ CollectionDAO.java
- 쓰는 스키마 (2): schema:entity/data/ glossary.json; schema:type/ glossaryTermProperty.json

## GlossaryPropertyPatchOperations.java
- 이 파일을 씀 (7): service:glossary/ GlossaryPropertyContainers.java, GlossaryTermPropertyHistory.java, GlossaryTermPropertyRemoval.java, GlossaryTermPropertyViews.java, GlossaryTermPropertyVisibility.java; service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java
- 이 파일이 씀 (3): service:glossary/ GlossaryTermPropertyPermissions.java; service:util/ JsonPatchUtils.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ glossary.json, glossaryTerm.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ glossaryTermProperty.json

## GlossaryPropertyScopeLock.java
- 이 파일을 씀 (2): service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:glossary/ GlossaryTermPropertyGuard.java; service:jdbi3/ EntityDAO.java
- 쓰는 스키마 (4): schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ entityReference.json, glossaryTermProperty.json

## GlossaryTermMoveProblems.java
- 이 파일을 씀 (1): service:glossary/ GlossaryTermPropertyGuard.java
- 이 파일이 씀 (2): service:glossary/ GlossaryTermPropertyRules.java, TermPropertyViolations.java
- 쓰는 스키마 (3): schema:api/data/ glossaryTermMoveCheck.json; schema:entity/data/ glossary.json, glossaryTerm.json

## GlossaryTermPropertyChange.java
- 이 파일을 씀 (4): service:glossary/ GlossaryPropertyGuard.java, GlossaryTermPropertyGuard.java, GlossaryTermPropertyPermissions.java; service:jdbi3/ GlossaryRepository.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:glossary/ GlossaryTermPropertyResolver.java, GlossaryTermPropertyRules.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyCsv.java
- 이 파일을 씀 (2): service:glossary/ GlossaryTermPropertyExport.java; service:jdbi3/ GlossaryRepository.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## GlossaryTermPropertyEvents.java
- 이 파일을 씀 (1): service:glossary/ GlossaryTermPropertyVisibility.java
- 이 파일이 씀 (4): service:/ Entity.java; service:events/ ChangeEventHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/data/ glossaryTerm.json; schema:type/ changeEvent.json, entityHistory.json

## GlossaryTermPropertyExport.java
- 이 파일을 씀 (1): service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:glossary/ GlossaryTermPropertyCsv.java, GlossaryTermPropertyReferences.java; service:security/ ViewPermissionFilter.java; service:security/policyevaluator/ SubjectContext.java
- 쓰는 스키마 (3): schema:entity/data/ glossaryTerm.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json

## GlossaryTermPropertyGuard.java
- 이 파일을 씀 (3): service:glossary/ GlossaryPropertyGuard.java, GlossaryPropertyScopeLock.java; service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (17): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:glossary/ GlossaryTermMoveProblems.java, GlossaryTermPropertyChange.java, GlossaryTermPropertyImportValues.java, GlossaryTermPropertyPermissions.java, GlossaryTermPropertyReferences.java, GlossaryTermPropertyResolver.java, GlossaryTermPropertyRules.java, GlossaryTermPropertyScopeChecks.java, GlossaryTermPropertyScopes.java, GlossaryTermPropertyViews.java, TermPropertyViolations.java; service:governance/workflows/ EntityStatusWorkflows.java; service:jdbi3/ CollectionDAO.java, CustomPropertyReferences.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (4): schema:api/data/ glossaryTermMoveCheck.json; schema:entity/data/ glossaryTerm.json; schema:type/ entityReference.json, glossaryTermProperty.json

## GlossaryTermPropertyHistory.java
- 이 파일을 씀 (3): service:glossary/ GlossaryTermPropertyViews.java, GlossaryTermPropertyVisibility.java; service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:glossary/ GlossaryPropertyPatchOperations.java, GlossaryTermPropertyValues.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:type/ entityHistory.json

## GlossaryTermPropertyImpacts.java
- 이 파일을 씀 (2): service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:glossary/ GlossaryTermPropertyResolver.java, TermPropertyViolations.java; service:jdbi3/ CollectionDAO.java, EntityDataDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:api/data/ glossaryTermPropertyImpact.json; schema:entity/data/ glossaryTerm.json; schema:type/ entityReference.json, glossaryTermProperty.json

## GlossaryTermPropertyImportValues.java
- 이 파일을 씀 (2): service:glossary/ GlossaryTermPropertyGuard.java; service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (1): service:exception/ EntityNotFoundException.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, glossaryTermProperty.json

## GlossaryTermPropertyPass.java
- 이 파일을 씀 (2): service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java

## GlossaryTermPropertyPermissions.java
- 이 파일을 씀 (6): service:glossary/ GlossaryPropertyPatchOperations.java, GlossaryTermPropertyGuard.java; service:jdbi3/ GlossaryRepository.java, GlossaryTermRepository.java; service:resources/glossary/ GlossaryResource.java, GlossaryTermResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:glossary/ GlossaryTermPropertyChange.java
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyReferences.java
- 이 파일을 씀 (3): service:glossary/ GlossaryTermPropertyExport.java, GlossaryTermPropertyGuard.java; service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:glossary/ GlossaryTermPropertyResolver.java, GlossaryTermPropertyRules.java; service:jdbi3/ CollectionDAO.java, CustomPropertyReferences.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ glossaryTerm.json; schema:type/ entityReference.json, glossaryTermProperty.json, include.json

## GlossaryTermPropertyRemoval.java
- 이 파일을 씀 (3): service:jdbi3/ GlossaryRepository.java, GlossaryTermPropertyPurge.java, GlossaryTermRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:glossary/ GlossaryPropertyPatchOperations.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:type/ entityHistory.json

## GlossaryTermPropertyResolver.java
- 이 파일을 씀 (5): service:glossary/ GlossaryTermPropertyChange.java, GlossaryTermPropertyGuard.java, GlossaryTermPropertyImpacts.java, GlossaryTermPropertyReferences.java, GlossaryTermPropertyRules.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (4): schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ entityReference.json, glossaryTermProperty.json

## GlossaryTermPropertyRules.java
- 이 파일을 씀 (7): service:glossary/ GlossaryPropertyGuard.java, GlossaryTermMoveProblems.java, GlossaryTermPropertyChange.java, GlossaryTermPropertyGuard.java, GlossaryTermPropertyReferences.java, TermPropertyViolations.java; service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:glossary/ GlossaryTermPropertyResolver.java, GlossaryTermPropertyValues.java, TermPropertyViolations.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyScopeChecks.java
- 이 파일을 씀 (2): service:glossary/ GlossaryPropertyGuard.java, GlossaryTermPropertyGuard.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:glossary/ TermPropertyViolations.java; service:jdbi3/ CustomPropertyReferences.java, EntityDataDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyScopes.java
- 이 파일을 씀 (2): service:glossary/ GlossaryPropertyGuard.java, GlossaryTermPropertyGuard.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ CollectionDAO.java, EntityDataDAOs.java, EntityDAO.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ entityReference.json, include.json

## GlossaryTermPropertyValues.java
- 이 파일을 씀 (4): service:glossary/ GlossaryTermPropertyHistory.java, GlossaryTermPropertyRules.java, GlossaryTermPropertyViews.java, GlossaryTermPropertyVisibility.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:ontology/ OwlDatatypeSupport.java
- 쓰는 스키마 (1): schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyViews.java
- 이 파일을 씀 (3): service:glossary/ GlossaryTermPropertyGuard.java, GlossaryTermPropertyVisibility.java; service:jdbi3/ GlossaryTermRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:glossary/ GlossaryPropertyPatchOperations.java, GlossaryTermPropertyHistory.java, GlossaryTermPropertyValues.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyVisibility.java
- 이 파일을 씀 (5): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java; service:resources/audit/ AuditLogResource.java; service:resources/events/ EventResource.java; service:resources/events/subscription/ EventSubscriptionResource.java; service:resources/glossary/ GlossaryTermResource.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:glossary/ GlossaryPropertyPatchOperations.java, GlossaryTermPropertyEvents.java, GlossaryTermPropertyHistory.java, GlossaryTermPropertyValues.java, GlossaryTermPropertyViews.java; service:jdbi3/ GlossaryTermRepository.java, EntityRepository.java; service:security/ Authorizer.java, DefaultAuthorizer.java, ViewPermissionFilter.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/data/ glossaryTerm.json; schema:type/ changeEvent.json, entityReference.json, glossaryTermProperty.json, include.json

## TermPropertyViolations.java
- 이 파일을 씀 (6): service:glossary/ GlossaryPropertyGuard.java, GlossaryTermMoveProblems.java, GlossaryTermPropertyGuard.java, GlossaryTermPropertyImpacts.java, GlossaryTermPropertyRules.java, GlossaryTermPropertyScopeChecks.java
- 이 파일이 씀 (2): service:exception/ CustomExceptionMessage.java; service:glossary/ GlossaryTermPropertyRules.java
