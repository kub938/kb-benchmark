# openmetadata-service/src/main/java/org/openmetadata/service/search/vector/client

임베딩 모델 호출 클라이언트. EmbeddingClient 를 기반으로 BedrockEmbeddingClient, OpenAIEmbeddingClient, GoogleEmbeddingClient, DjlEmbeddingClient 가 텍스트를 벡터로 바꾸고 회로 차단기를 둔다.

## BedrockEmbeddingClient.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (2): service:search/vector/client/ EmbeddingClient.java; service:util/ AwsCredentialsUtil.java
- 쓰는 스키마 (2): schema:configuration/ llmConfiguration.json; schema:security/credentials/ awsBaseConfig.json

## DjlEmbeddingClient.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (1): service:search/vector/client/ EmbeddingClient.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## EmbeddingClient.java
- 이 파일을 씀 (9): service:jdbi3/ SystemRepository.java; service:search/ SearchRepository.java; service:search/vector/ ElasticSearchVectorService.java, OpenSearchVectorService.java, VectorDocBuilder.java; service:search/vector/client/ BedrockEmbeddingClient.java, DjlEmbeddingClient.java, GoogleEmbeddingClient.java, OpenAIEmbeddingClient.java
- 이 파일이 씀 (1): service:search/vector/client/ EmbeddingUnavailableException.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## EmbeddingUnavailableException.java
- 이 파일을 씀 (3): service:search/vector/ OpenSearchVectorService.java, VectorDocBuilder.java; service:search/vector/client/ EmbeddingClient.java

## GoogleEmbeddingClient.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (1): service:search/vector/client/ EmbeddingClient.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## OpenAIEmbeddingClient.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (1): service:search/vector/client/ EmbeddingClient.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json
