# openmetadata-service/src/main/java/org/openmetadata/service/search/vector/client

임베딩 제공자 클라이언트. EmbeddingClient 기반 위에 Bedrock, OpenAI, Google, Vertex AI, DJL 구현이 있고 서킷 브레이커와 토큰 사용량 보고, EmbeddingUnavailableException 을 둔다.

## BedrockEmbeddingClient.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (2): service:search/vector/client/ EmbeddingClient.java; service:util/ AwsCredentialsUtil.java
- 쓰는 스키마 (2): schema:configuration/ llmConfiguration.json; schema:security/credentials/ awsBaseConfig.json

## DjlEmbeddingClient.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (1): service:search/vector/client/ EmbeddingClient.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## EmbeddingClient.java
- 이 파일을 씀 (16): service:apps/bundles/searchIndex/ EmbeddingEnricher.java, MissedChunks.java; service:jdbi3/ SystemRepository.java; service:search/ SearchRepository.java, OntologyTermBulkWrite.java; service:search/opensearch/ OsUtils.java; service:search/vector/ AbstractVectorIndexService.java, ElasticSearchVectorService.java, OpenSearchVectorService.java, VectorDocBuilder.java, VectorIndexService.java; service:search/vector/client/ BedrockEmbeddingClient.java, DjlEmbeddingClient.java, GoogleEmbeddingClient.java, OpenAIEmbeddingClient.java, VertexAIEmbeddingClient.java
- 이 파일이 씀 (1): service:search/vector/client/ EmbeddingUnavailableException.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## EmbeddingUnavailableException.java
- 이 파일을 씀 (4): service:context/center/ ContextFilePassageService.java; service:search/vector/ AbstractVectorIndexService.java, VectorDocBuilder.java; service:search/vector/client/ EmbeddingClient.java

## GoogleEmbeddingClient.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (1): service:search/vector/client/ EmbeddingClient.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## OpenAIEmbeddingClient.java
- 이 파일을 씀 (2): service:jdbi3/ SystemRepository.java; service:search/ SearchRepository.java
- 이 파일이 씀 (1): service:search/vector/client/ EmbeddingClient.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json

## VertexAIEmbeddingClient.java
- 이 파일을 씀 (3): service:jdbi3/ SystemRepository.java; service:search/ SearchRepository.java; service:search/vector/ VectorDocBuilder.java
- 이 파일이 씀 (1): service:search/vector/client/ EmbeddingClient.java
- 쓰는 스키마 (1): schema:configuration/ llmConfiguration.json
