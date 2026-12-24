# openmetadata-service/src/main/java/org/openmetadata/service/llm

Anthropic, OpenAI, Bedrock, Google Gemini 에 대한 LLM 채팅 완성 클라이언트. LLMCompletionClient 의 동시 호출 제한과 LLMClientHolder 의 공유 인스턴스, 설정별 LLMCompletionClientFactory 를 포함한다.

## AnthropicCompletionClient.java
- 이 파일을 씀 (1): service:llm/ LLMCompletionClientFactory.java
- 이 파일이 씀 (4): service:llm/ CompletionOptions.java, CompletionResult.java, LLMCompletionClient.java, LLMCompletionException.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## BedrockCompletionClient.java
- 이 파일을 씀 (1): service:llm/ LLMCompletionClientFactory.java
- 이 파일이 씀 (5): service:llm/ CompletionOptions.java, CompletionResult.java, LLMCompletionClient.java, LLMCompletionException.java; service:util/ AwsCredentialsUtil.java
- 쓰는 스키마 (2): schema:configuration/ llmConfiguration.json; schema:security/credentials/ awsBaseConfig.json

## CompletionOptions.java
- 이 파일을 씀 (6): service:llm/ AnthropicCompletionClient.java, BedrockCompletionClient.java, GoogleCompletionClient.java, LLMCompletionClient.java, NoopCompletionClient.java, OpenAICompletionClient.java

## CompletionResult.java
- 이 파일을 씀 (6): service:llm/ AnthropicCompletionClient.java, BedrockCompletionClient.java, GoogleCompletionClient.java, LLMCompletionClient.java, NoopCompletionClient.java, OpenAICompletionClient.java

## GoogleCompletionClient.java
- 이 파일을 씀 (1): service:llm/ LLMCompletionClientFactory.java
- 이 파일이 씀 (4): service:llm/ CompletionOptions.java, CompletionResult.java, LLMCompletionClient.java, LLMCompletionException.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## LLMClientHolder.java
- 이 파일을 씀 (8): service:/ OpenMetadataApplication.java; service:context/center/ AiProvider.java, LlmAiProvider.java, MemoryGlossaryDerivationQueue.java; service:jdbi3/ KnowledgePageRepository.java, SystemRepository.java; service:ontology/ OntologyAiAvailability.java; service:resources/ontology/ OntologyAiResource.java
- 이 파일이 씀 (3): service:llm/ LLMCompletionClient.java, LLMCompletionClientFactory.java, NoopCompletionClient.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## LLMCompletionClient.java
- 이 파일을 씀 (12): service:context/center/ AiProvider.java, ContextMemoryExtractor.java, SemanticMemoryDuplicateFinder.java; service:jdbi3/ SystemRepository.java; service:llm/ AnthropicCompletionClient.java, BedrockCompletionClient.java, GoogleCompletionClient.java, LLMClientHolder.java, LLMCompletionClientFactory.java, NoopCompletionClient.java, OpenAICompletionClient.java; service:ontology/ LlmOntologyAiCompletionGateway.java
- 이 파일이 씀 (3): service:llm/ CompletionOptions.java, CompletionResult.java, LLMCompletionException.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## LLMCompletionClientFactory.java
- 이 파일을 씀 (1): service:llm/ LLMClientHolder.java
- 이 파일이 씀 (6): service:llm/ AnthropicCompletionClient.java, BedrockCompletionClient.java, GoogleCompletionClient.java, LLMCompletionClient.java, NoopCompletionClient.java, OpenAICompletionClient.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## LLMCompletionException.java
- 이 파일을 씀 (7): service:context/center/ ContextMemoryExtractor.java, ContextProcessingEngine.java; service:llm/ AnthropicCompletionClient.java, BedrockCompletionClient.java, GoogleCompletionClient.java, LLMCompletionClient.java, OpenAICompletionClient.java

## NoopCompletionClient.java
- 이 파일을 씀 (2): service:llm/ LLMClientHolder.java, LLMCompletionClientFactory.java
- 이 파일이 씀 (3): service:llm/ CompletionOptions.java, CompletionResult.java, LLMCompletionClient.java

## OpenAICompletionClient.java
- 이 파일을 씀 (1): service:llm/ LLMCompletionClientFactory.java
- 이 파일이 씀 (4): service:llm/ CompletionOptions.java, CompletionResult.java, LLMCompletionClient.java, LLMCompletionException.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json
