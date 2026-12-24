# openmetadata-service/src/main/java/org/openmetadata/service/clients/llm

openmetadata.yaml 에서 읽은 LLM 설정을 보관하는 LlmConfigHolder. 다른 기능이 get 과 isEnabled 로 LLM 사용 여부와 설정을 확인한다.

## LlmConfigHolder.java
- 이 파일을 씀 (6): service:/ OpenMetadataApplication.java; service:context/center/ AiProviderHolder.java; service:jdbi3/ SystemRepository.java; service:search/ SearchRepository.java; service:search/vector/ VectorDocBuilder.java; service:util/ OpenMetadataOperations.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json
