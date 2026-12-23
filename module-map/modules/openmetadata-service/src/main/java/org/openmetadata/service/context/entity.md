# openmetadata-service/src/main/java/org/openmetadata/service/context/entity

AI 채팅 프롬프트에 붙일 컨텍스트 엔티티 처리. ContextEntityPromptService 가 파일과 페이지 본문에서 관련 부분을 골라 토큰 한도에 맞춰 조립한다.

## ContextEntityPromptLoader.java
- 이 파일을 씀 (2): service:context/entity/ ContextEntityPromptService.java, DefaultContextEntityPromptLoader.java
- 이 파일이 씀 (1): service:context/entity/ ResolvedContextEntity.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## ContextEntityPromptService.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:context/entity/ ContextEntityPromptLoader.java, ContextPromptInjectionResult.java, DefaultContextEntityPromptLoader.java, ResolvedContextEntity.java, TokenCounter.java; service:security/ Authorizer.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## ContextPromptInjectionResult.java
- 이 파일을 씀 (1): service:context/entity/ ContextEntityPromptService.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## DefaultContextEntityPromptLoader.java
- 이 파일을 씀 (1): service:context/entity/ ContextEntityPromptService.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:context/entity/ ContextEntityPromptLoader.java, ResolvedContextEntity.java; service:jdbi3/ ContextFileContentRepository.java, ContextFileRepository.java, KnowledgePageRepository.java, EntityRepository.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/data/ contextFile.json, contextFileContent.json, page.json, quickLink.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ entityReference.json, include.json

## ResolvedContextEntity.java
- 이 파일을 씀 (3): service:context/entity/ ContextEntityPromptLoader.java, ContextEntityPromptService.java, DefaultContextEntityPromptLoader.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## TokenCounter.java
- 이 파일을 씀 (1): service:context/entity/ ContextEntityPromptService.java
