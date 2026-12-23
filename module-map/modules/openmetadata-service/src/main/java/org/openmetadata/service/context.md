# openmetadata-service/src/main/java/org/openmetadata/service/context

채팅 요청에 붙은 파일과 페이지에서 프롬프트용 컨텍스트를 만든다. ContextEntityPromptService 가 관련 구간을 고르고 TokenCounter 가 토큰 수에 맞춰 자른다.

## ContextEntityPromptLoader.java
- 이 파일을 씀 (2): service:context/ ContextEntityPromptService.java, DefaultContextEntityPromptLoader.java
- 이 파일이 씀 (1): service:context/ ResolvedContextEntity.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## ContextEntityPromptService.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:context/ ContextEntityPromptLoader.java, ContextPromptInjectionResult.java, DefaultContextEntityPromptLoader.java, ResolvedContextEntity.java, TokenCounter.java; service:security/ Authorizer.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## ContextPromptInjectionResult.java
- 이 파일을 씀 (1): service:context/ ContextEntityPromptService.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## DefaultContextEntityPromptLoader.java
- 이 파일을 씀 (1): service:context/ ContextEntityPromptService.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/ ContextEntityPromptLoader.java, ResolvedContextEntity.java; service:jdbi3/ ContextFileContentRepository.java, ContextFileRepository.java, KnowledgePageRepository.java, EntityRepository.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/data/ contextFile.json, contextFileContent.json, page.json, quickLink.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, include.json

## ResolvedContextEntity.java
- 이 파일을 씀 (3): service:context/ ContextEntityPromptLoader.java, ContextEntityPromptService.java, DefaultContextEntityPromptLoader.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## TokenCounter.java
- 이 파일을 씀 (1): service:context/ ContextEntityPromptService.java
