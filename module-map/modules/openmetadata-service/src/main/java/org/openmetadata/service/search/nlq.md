# openmetadata-service/src/main/java/org/openmetadata/service/search/nlq

(설명 없음)

## NLQService.java
- 이 파일을 씀 (7): service:search/ SearchRepository.java; service:search/elasticsearch/ ElasticSearchClient.java, ElasticSearchSearchManager.java; service:search/nlq/ NLQServiceFactory.java, NoOpNLQService.java; service:search/opensearch/ OpenSearchClient.java, OpenSearchSearchManager.java
- 쓰는 스키마 (1): schema:search/ searchRequest.json

## NLQServiceFactory.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:search/nlq/ NLQService.java, NoOpNLQService.java; service:util/ ReflectionUtil.java
- 쓰는 스키마 (1): schema:configuration/ elasticSearchConfiguration.json

## NoOpNLQService.java
- 이 파일을 씀 (1): service:search/nlq/ NLQServiceFactory.java
- 이 파일이 씀 (1): service:search/nlq/ NLQService.java
- 쓰는 스키마 (2): schema:configuration/ searchSettings.json; schema:search/ searchRequest.json
